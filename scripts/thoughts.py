#!/usr/bin/env python3
"""AI Thoughts: a twice-monthly, in-depth technical blog post, drafted by Claude and published
only after human review.

    python scripts/thoughts.py generate [--topic "Context rot"]   # research + write a draft
    python scripts/thoughts.py publish --slug SLUG                 # make a draft live
    python scripts/thoughts.py discard --slug SLUG                 # delete a draft
    python scripts/thoughts.py build                               # re-render every page

Flow
  1. generate: Claude researches what's being discussed in AI engineering right now (live
     web search), picks one topic not covered before, and writes a long technical post with
     diagrams (described as lanes of steps and drawn in the site style), code where useful, and sources. Saved as content/thoughts/SLUG.json with
     status "draft" and rendered at an unlisted URL (/thoughts/drafts/TOKEN/) that search
     engines are told not to index.
  2. A person reads the draft, then runs "publish" (or "discard"). Only published posts
     appear on /thoughts/, in the sitemap and with comments.

Safety: article text is model-written, never copied; sources must be URLs the research step
actually found; raw HTML in the Markdown is not rendered; diagrams are drawn by our own code.

Environment: ANTHROPIC_API_KEY (generate only), THOUGHTS_MODEL (default claude-opus-5-5).
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import secrets
import shutil
import sys
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import List, Literal

from pydantic import BaseModel

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_pages as BP  # noqa: E402  (shared head, nav, footer, sitemap)
import diagrams as DG  # noqa: E402  (illustrated diagrams for posts that store a lane spec)

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "thoughts"
UPCOMING = ROOT / "content" / "thoughts-upcoming.json"   # editorial queue shown as "Coming up"
OUT = ROOT / "thoughts"
SITE = BP.SITE
MODEL = os.environ.get("THOUGHTS_MODEL") or "claude-opus-5-5"                      # writes the post
RESEARCH_MODEL = os.environ.get("THOUGHTS_RESEARCH_MODEL") or "claude-sonnet-5-5"   # searches + brief
# USD per million tokens (input, output). Unknown models use the highest rate, so estimates err safe.
PRICES = {"claude-haiku-5-5": (0.10, 0.50), "claude-sonnet-5-5": (2.00, 10.00), "claude-opus-5-5": (4.00, 20.00)}
CACHE_READ = {"claude-sonnet-5-5": 0.05, "claude-opus-5-5": 0.05}   # cache reads as a share of input price
WEB_SEARCH_USD = 0.01          # per search ($10 per 1,000)
MAX_SEARCHES = 6               # per research request
MAX_RESEARCH_TURNS = 3
RESEARCH_MAX_TOKENS = 8000
WRITE_MAX_TOKENS = 30000       # a full post is ~12K output tokens plus thinking
# Hard cap on spend per draft (USD). Before every API call the script adds the most that call
# could cost to what has been spent; if that would pass the cap, it stops and publishes nothing.
# Money for the writing step is reserved while researching, so research can't eat it.
RUN_BUDGET_USD = float(os.environ.get("THOUGHTS_BUDGET_USD") or 1.50)
SPEND = {"usd": 0.0, "searches": 0}


def _price(model: str) -> tuple[float, float]:
    return PRICES.get(model, (4.00, 20.00))


def _record(resp, model: str) -> None:
    u = resp.usage
    pin, pout = _price(model)
    stu = getattr(u, "server_tool_use", None)
    searches = (getattr(stu, "web_search_requests", 0) or 0) if stu else 0
    SPEND["searches"] += searches
    SPEND["usd"] += ((u.input_tokens or 0) + 1.25 * (getattr(u, "cache_creation_input_tokens", 0) or 0)
                     + CACHE_READ.get(model, 0.1) * (getattr(u, "cache_read_input_tokens", 0) or 0)) * pin / 1e6 \
        + (u.output_tokens or 0) * pout / 1e6 + searches * WEB_SEARCH_USD
    log(f"  spend so far: ${SPEND['usd']:.2f} of ${RUN_BUDGET_USD:.2f} budget ({SPEND['searches']} searches)")


def write_worst(brief_chars: int = 20000) -> float:
    pin, pout = _price(MODEL)
    return (brief_chars / 3 + 3000) * pin / 1e6 + WRITE_MAX_TOKENS * pout / 1e6


def research_turn_worst(prev_input: int) -> float:
    # The conversation grows each turn: previous input + this turn's search results (~15K tokens each).
    pin, pout = _price(RESEARCH_MODEL)
    return (prev_input + 8000 + MAX_SEARCHES * 15000) * pin / 1e6 + RESEARCH_MAX_TOKENS * pout / 1e6 \
        + MAX_SEARCHES * WEB_SEARCH_USD


BUDGET_VAR = "THOUGHTS_BUDGET_USD"   # the setting each writer tells you to raise


def _check_budget(step: str, worst: float) -> None:
    if SPEND["usd"] + worst > RUN_BUDGET_USD:
        raise SystemExit(f"Stopping before {step}: spent ${SPEND['usd']:.2f}, this step could cost up to ${worst:.2f}, "
                         f"budget ${RUN_BUDGET_USD:.2f}. Nothing was published. Raise {BUDGET_VAR} if needed.")


SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
e = html.escape

SEED_TOPICS = [
    "Data governance for AI systems", "Cost optimization for LLM applications", "Context rot in long-context models",
    "Handling latency in AI products", "Improving context: context engineering", "Evaluating LLM applications",
    "Guardrails that don't kill usefulness", "Agent reliability in production", "Prompt caching strategies",
    "RAG quality and retrieval failures", "Observability and tracing for AI apps", "Prompt injection defence",
    "Model routing and fallbacks", "Fine-tuning vs retrieval vs prompting", "Memory for AI agents",
    "Tool calling and MCP integration at scale", "Small and on-device models", "Synthetic data for evaluation",
    "Human-in-the-loop design", "Structured outputs and schema reliability", "Multimodal pipelines",
    "AI FinOps and token budgeting", "Hallucination detection and grounding", "Testing non-deterministic systems",
]


# ─────────────────────────────────────────────────────────────── model ──

IconName = Literal["doc", "sync", "layers", "alert", "chart", "chat", "check", "chip", "clock", "cross", "database",
                   "eye", "filter", "gear", "lock", "mic", "rank", "route", "search", "send", "shield", "spark",
                   "speaker", "tool", "user"]


class Step(BaseModel):
    title: str
    detail: str
    icon: IconName


class Lane(BaseModel):
    label: str
    tone: Literal["neutral", "good", "bad"]
    arrows: bool
    steps: List[Step]


class Diagram(BaseModel):
    id: str
    title: str
    caption: str
    alt: str
    lanes: List[Lane]


class Section(BaseModel):
    heading: str
    markdown: str


class Source(BaseModel):
    title: str
    url: str


class Post(BaseModel):
    title: str
    subtitle: str
    description: str
    slug: str
    tags: List[str]
    tldr: List[str]
    sections: List[Section]
    diagrams: List[Diagram]
    takeaways: List[str]
    sources: List[Source]


RESEARCH_SYSTEM = """You are the research editor of "AI Thoughts", DeployReady's in-depth technical blog for engineers, architects and AI leaders who build and run AI systems.

Your job: use web search to find what practitioners are discussing in AI engineering right now (roughly the last two to four weeks), choose ONE topic for this week's post, and produce a research brief for the writer.

Topic rules:
- Technical and practical: building, running, scaling, securing, evaluating or paying for AI systems. Good examples: data governance, cost optimization, context rot, latency, context engineering, evals, agents in production, retrieval quality, observability, prompt injection defence.
- Never politics, elections, regulation or legislation, lawsuits or court cases.
- Not a topic already covered (the list of previous posts is given). A fresh angle on a related theme is fine.
- Prefer topics with concrete, recent evidence: new research, engineering write-ups, benchmark results, incident reports or widely discussed releases.

Brief format (plain text, these headings):
TOPIC:
WORKING TITLE:
ANGLE: the specific argument or insight the post should make, in two or three sentences.
WHY NOW: what recently happened that makes this timely, with sources.
KEY CONCEPTS: definitions the reader needs.
HOW IT WORKS: the mechanics in detail.
PATTERNS AND TECHNIQUES: concrete approaches teams use, with trade-offs.
NUMBERS: only figures stated by a source, each with its source URL.
PITFALLS:
SOURCES: one per line as "Title | URL", only pages you actually found with search.

Be accurate. Never invent figures, names, products or URLs."""

WRITER_SYSTEM = """You are the lead writer of "AI Thoughts", DeployReady's in-depth technical blog. Readers are engineers, architects, data and platform teams, and technical leaders who build and operate AI systems. Write one post from the research brief.

Voice: clear, confident and specific, like a senior engineer explaining something to a respected colleague. Write as "DeployReady" or "we". Never name or invent individual authors. No hype words (revolutionary, game-changing, unlock, delve, landscape). Plain British-neutral English. Short paragraphs.

Depth: 2,200 to 3,200 words across 6 to 9 sections. Teach the mechanics, not just the headline. Include:
- why the topic matters now, grounded in the brief's evidence;
- how it works under the hood;
- concrete patterns with trade-offs, ideally one Markdown table comparing approaches;
- at least one short, correct code or configuration example in a fenced block with a language tag (Python preferred), where it genuinely helps;
- metrics to track and how to measure them;
- common pitfalls and how to avoid them;
- a practical checklist or step-by-step rollout plan.

Facts and sources: use only facts from the brief. Cite sources inline as Markdown links to the brief's URLs, e.g. [Anthropic engineering blog](https://...). Never invent numbers, quotes, product features or URLs. If something is uncertain, say so. Never copy sentences from sources. No politics, regulation or legal cases.

Fields:
- title: specific and compelling, at most 60 characters (search engines cut longer titles), no clickbait.
- subtitle: one sentence, at most 160 characters.
- description: for search engines, 140 to 160 characters.
- slug: lowercase words joined by hyphens, at most 60 characters.
- tags: 3 to 5 short topic tags, Title Case.
- tldr: 3 to 5 bullet sentences summarising the post.
- sections: each has a heading (no numbering) and Markdown body. Inside a body use only paragraphs, ### subheadings, lists, tables, **bold**, `code`, fenced code blocks, > quotes and links. No raw HTML, no images, no # or ## headings.
- diagrams: 2 or 3 diagrams that explain something visually (an architecture, a flow, a comparison or a lifecycle). Place each one by writing the line {{diagram:ID}} on its own in the section where it belongs.
- takeaways: 4 to 6 practical, one-sentence actions.
- sources: every URL you linked, as title and URL, only from the brief.

Diagram rules. You do not draw diagrams: you describe each one as lanes of steps, and the site draws it in its house style.
- title: "Topic: what the diagram shows", at most 60 characters. The part before the colon is shown in a darker colour.
- lanes: 2 to 4 lanes, each a row of 2 to 5 steps. A lane is a stage, a layer, a group or one side of a comparison.
- label: the lane's name, at most 45 characters, optionally "Name · short note".
- tone: "good" for the recommended or fixed path, "bad" for the failure or anti-pattern, otherwise "neutral". A before/after comparison is one "bad" lane and one "good" lane.
- arrows: true when the steps happen in order, false when they are a set of parallel items.
- each step: title at most 24 characters, detail at most 40 characters, and the icon that best fits it.
- id: d1, d2, d3. alt: a sentence describing the whole diagram for screen readers. caption: one sentence explaining what it shows."""


# ───────────────────────────────────────────────────────────── storage ──

def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def load_posts() -> list[dict]:
    if not CONTENT.exists():
        return []
    posts = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(CONTENT.glob("*.json"))]
    return sorted(posts, key=lambda p: p.get("published") or p.get("created") or "", reverse=True)


def save_post(p: dict):
    CONTENT.mkdir(parents=True, exist_ok=True)
    (CONTENT / f"{p['slug']}.json").write_text(json.dumps(p, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def load_upcoming() -> dict:
    if not UPCOMING.exists():
        return {"topics": []}
    data = json.loads(UPCOMING.read_text(encoding="utf-8"))
    data["topics"] = [t for t in data.get("topics", []) if isinstance(t, dict) and str(t.get("topic", "")).strip()]
    return data


def save_upcoming(data: dict):
    UPCOMING.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def post_path(p: dict) -> str:
    return f"/thoughts/{p['slug']}/" if p["status"] == "published" else f"/thoughts/drafts/{p['draft_token']}/"


def gh_output(**kv):
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as f:
            for k, v in kv.items():
                f.write(f"{k}={v}\n")


def log(*a):
    print(*a, file=sys.stderr, flush=True)


# ───────────────────────────────────────────────────────── sanitizers ──

SVG_NS = "http://www.w3.org/2000/svg"
ALLOWED_SVG = {"svg", "g", "defs", "rect", "circle", "ellipse", "line", "polyline", "polygon", "path", "text", "tspan",
               "marker", "linearGradient", "radialGradient", "stop", "title", "desc", "clipPath"}
ET.register_namespace("", SVG_NS)


def sanitize_svg(svg: str) -> str | None:
    """Returns a safe, responsive SVG string, or None if it can't be parsed."""
    try:
        root = ET.fromstring(svg.strip())
    except ET.ParseError:
        return None

    def local(tag):
        return tag.split("}", 1)[-1]

    if local(root.tag) != "svg":
        return None

    def clean(el):
        for child in list(el):
            if local(child.tag) not in ALLOWED_SVG:
                el.remove(child)
                continue
            clean(child)
        for attr in list(el.attrib):
            name = local(attr).lower()
            val = el.attrib[attr]
            if name.startswith("on") or (name == "style" and "url(" in val and "url(#" not in val):
                del el.attrib[attr]
            elif name == "href" and not val.startswith("#"):
                del el.attrib[attr]
            elif "javascript:" in val.lower():
                del el.attrib[attr]

    clean(root)
    for a in ("width", "height"):
        root.attrib.pop(a, None)
    root.set("viewBox", root.get("viewBox") or "0 0 800 450")
    root.set("role", "img")
    return ET.tostring(root, encoding="unicode")


def render_markdown(md_text: str) -> str:
    import markdown  # imported here so `build` needs it, not `publish` metadata edits

    # Only ### and smaller inside sections; the section heading is the h2.
    md_text = re.sub(r"(?m)^#{1,2}(?=\s)", "###", md_text)
    md = markdown.Markdown(extensions=["fenced_code", "tables", "sane_lists"])
    md.preprocessors.deregister("html_block")       # no raw HTML blocks
    md.inlinePatterns.deregister("html")            # no inline HTML
    out = md.convert(md_text)
    # External links open in a new tab; no javascript: links.
    out = re.sub(r'<a href="(?!https?://|/|#)[^"]*"', '<a href="#"', out)
    out = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', out)
    out = re.sub(r"<table>", '<div class="th-table"><table>', out).replace("</table>", "</table></div>")
    return out


def slugify(s: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s[:60].rstrip("-") or "post"


# ─────────────────────────────────────────────────────────── generate ──

def research(client, topic_hint: str, previous: list[str]) -> tuple[str, set[str]]:
    today = datetime.now(timezone.utc).strftime("%d %B %Y")
    prompt = (f"Today is {today}.\n\nPrevious posts (do not repeat):\n"
              + ("\n".join(f"- {t}" for t in previous) or "- none yet")
              + "\n\nTopic ideas to consider (not mandatory):\n" + "\n".join(f"- {t}" for t in SEED_TOPICS))
    if topic_hint:
        prompt += f"\n\nThe editor asked for this topic this week: {topic_hint}. Research it and find a timely angle."
    prompt += "\n\nResearch now, then write the brief."
    messages = [{"role": "user", "content": prompt}]
    tools = [{"type": "web_search_20260318", "name": "web_search", "max_uses": MAX_SEARCHES}]
    urls: set[str] = set()
    prev_input = 0
    for _ in range(MAX_RESEARCH_TURNS):
        # Keep the writing money in reserve while researching.
        _check_budget("a research turn", research_turn_worst(prev_input) + write_worst())
        with client.messages.stream(model=RESEARCH_MODEL, max_tokens=RESEARCH_MAX_TOKENS, system=RESEARCH_SYSTEM,
                                    tools=tools, messages=messages,
                                    output_config={"effort": "medium"}) as stream:
            resp = stream.get_final_message()
        log(f"  research turn: stop={resp.stop_reason} in={resp.usage.input_tokens} out={resp.usage.output_tokens}")
        _record(resp, RESEARCH_MODEL)
        prev_input = resp.usage.input_tokens or 0
        for block in resp.content:
            if block.type == "web_search_tool_result" and isinstance(block.content, list):
                urls.update(r.url for r in block.content if getattr(r, "url", None))
        if resp.stop_reason == "pause_turn":
            messages.append({"role": "assistant", "content": resp.content})
            continue
        if resp.stop_reason == "refusal":
            raise SystemExit("The model declined the research request.")
        brief = "\n".join(b.text for b in resp.content if b.type == "text").strip()
        if "SOURCES" not in brief:
            raise SystemExit("Research finished without a usable brief.")
        return brief, urls
    raise SystemExit("Research did not finish after several continuation turns.")


def write_post(client, brief: str) -> Post:
    _check_budget("writing", write_worst(len(brief)))
    with client.messages.stream(
        model=MODEL, max_tokens=WRITE_MAX_TOKENS, system=WRITER_SYSTEM,
        output_config={"effort": "medium"},
        messages=[{"role": "user", "content": f"Research brief:\n\n{brief}\n\nWrite the post now."}],
        output_format=Post,
    ) as stream:
        resp = stream.get_final_message()
    log(f"  writing: stop={resp.stop_reason} in={resp.usage.input_tokens} out={resp.usage.output_tokens}")
    _record(resp, MODEL)
    if resp.stop_reason in ("refusal", "max_tokens") or resp.parsed_output is None:
        raise SystemExit(f"Writing failed (stop_reason={resp.stop_reason}).")
    return resp.parsed_output


def norm_url(u: str) -> str:
    return u.strip().rstrip("/").split("#")[0].lower()


def last_slot(today: date) -> date:
    """The most recent scheduled day: the 1st or the 15th."""
    return today.replace(day=15 if today.day >= 15 else 1)


def is_due() -> bool:
    """Scheduled runs retry for a few days (GitHub sometimes drops them); only the first one writes."""
    slot = last_slot(datetime.now(timezone.utc).date()).isoformat()
    done = [p["slug"] for p in load_posts() if (p.get("created") or "")[:10] >= slot]
    if done:
        log(f"Already drafted since {slot}: {done}. Nothing to do.")
        gh_output(skip="true")
        return False
    return True


def cmd_generate(topic: str):
    import anthropic
    client = anthropic.Anthropic()
    posts = load_posts()
    previous = [p["title"] for p in posts]
    queue = load_upcoming()
    queued = None
    if not topic:
        queued = next((t for t in queue["topics"] if t.get("status", "planned") == "planned"), None)
        if queued:
            topic = queued["topic"].strip() + (f". Angle promised to readers: {queued['teaser'].strip()}" if queued.get("teaser") else "")
            log(f"Using the next planned topic: {queued['topic']}")
    log(f"Researching with {RESEARCH_MODEL}…")
    brief, found = research(client, topic, previous)
    log("Writing…")
    post = write_post(client, brief)

    # Sources: keep only URLs the research step actually found; unlink any other URL in the text.
    found_n = {norm_url(u) for u in found}
    sources = [s.model_dump() for s in post.sources if norm_url(s.url) in found_n]
    dropped = [s.url for s in post.sources if norm_url(s.url) not in found_n]
    if dropped:
        log(f"  dropped {len(dropped)} unverified source(s): {dropped}")
    sections = []
    for s in post.sections:
        md = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
                    lambda m: m.group(0) if norm_url(m.group(2)) in found_n else m.group(1), s.markdown)
        sections.append({"heading": s.heading.strip(), "markdown": md})

    diagrams = []
    for d in post.diagrams:
        spec = diagram_spec(d)
        if spec:
            diagrams.append({"id": d.id.strip(), "title": d.title, "caption": d.caption, "alt": d.alt, "spec": spec})
        else:
            log(f"  dropped diagram {d.id}: no usable lanes")

    slug = slugify(post.slug or post.title)
    taken = {p["slug"] for p in posts}
    base, n = slug, 2
    while slug in taken:
        slug, n = f"{base}-{n}", n + 1

    p = {
        "slug": slug, "status": "draft", "draft_token": secrets.token_hex(6), "created": now_iso(), "published": None,
        "title": post.title.strip(), "subtitle": post.subtitle.strip(), "description": post.description.strip(),
        "tags": [t.strip() for t in post.tags][:5], "tldr": post.tldr, "sections": sections, "diagrams": diagrams,
        "takeaways": post.takeaways, "sources": sources, "model": MODEL, "brief": brief,
    }
    save_post(p)
    if queued:
        queued["status"], queued["slug"] = "drafted", slug
        save_upcoming(queue)
    build()
    url = SITE + post_path(p)
    log(f"Draft ready: {url}")
    gh_output(slug=slug, title=p["title"].replace("\n", " "), url=url)


def find(slug: str) -> dict:
    if not SLUG_RE.match(slug or ""):
        raise SystemExit(f"Invalid slug: {slug!r}")
    f = CONTENT / f"{slug}.json"
    if not f.exists():
        raise SystemExit(f"No post with slug {slug!r}. Drafts: {[p['slug'] for p in load_posts() if p['status'] == 'draft']}")
    return json.loads(f.read_text(encoding="utf-8"))


def cmd_publish(slug: str):
    p = find(slug)
    if p["status"] == "published":
        log(f"{slug} is already published.")
        return
    p["status"] = "published"
    p["published"] = now_iso()
    save_post(p)
    queue = load_upcoming()
    left = [t for t in queue["topics"] if t.get("slug") != slug]
    if len(left) != len(queue["topics"]):
        queue["topics"] = left
        save_upcoming(queue)
    build()
    gh_output(url=SITE + post_path(p), title=p["title"])
    log(f"Published: {SITE}{post_path(p)}")


def cmd_discard(slug: str):
    p = find(slug)
    if p["status"] == "published":
        raise SystemExit(f"{slug} is published; discard only removes drafts.")
    (CONTENT / f"{slug}.json").unlink()
    queue = load_upcoming()
    for t in queue["topics"]:
        if t.get("slug") == slug:
            t["status"] = "planned"
            t.pop("slug", None)
            save_upcoming(queue)
    build()
    gh_output(title=p["title"])
    log(f"Discarded draft {slug}.")


# ──────────────────────────────────────────────────────────── render ──

def fmt_date(iso: str | None) -> str:
    if not iso:
        return "Draft"
    return datetime.fromisoformat(iso).strftime("%-d %B %Y")


def diagram_spec(d: Diagram) -> dict | None:
    """The writer's lanes as a spec for the illustrated diagram code: at most 4 lanes of 6 steps, text trimmed."""
    cut = lambda t, n: (t.strip() if len(t.strip()) <= n else t.strip()[:n - 1].rstrip() + "…")
    lanes = []
    for lane in d.lanes[:4]:
        steps = [[cut(st.title, 28), cut(st.detail, 48), st.icon] for st in lane.steps[:6] if st.title.strip()]
        if steps:
            lanes.append({"label": cut(lane.label, 60), "tone": lane.tone, "arrows": lane.arrows, "steps": steps})
    if not lanes:
        return None
    return {"title": cut(d.title, 70), "lanes": lanes}


def words(p: dict) -> int:
    return sum(len(re.findall(r"\w+", s["markdown"])) for s in p["sections"])


def spec_svgs(d: dict) -> tuple[str, str]:
    """A diagram stored as a lane spec is drawn by the Blueprint diagram code, in the site's current
    illustrated style: (wide SVG, phone SVG). The caption stays under the figure, so it is not drawn inside."""
    spec = {k: v for k, v in d["spec"].items() if k != "caption"}
    strip = lambda svg: re.sub(r' aria-label="[^"]*"', "", svg, count=1)
    return strip(DG._svg(spec, 3, False, tile_top=True)), strip(DG._svg(spec, 1, True))


def figure(d: dict, n: int) -> str:
    if d.get("spec"):
        wide, narrow = spec_svgs(d)
        svg = (wide.replace("<svg ", f'<svg aria-label="{e(d["alt"])}" ', 1)
               + narrow.replace("<svg ", f'<svg aria-label="{e(d["alt"])}" ', 1))
        cls = "th-figure th-figure-ill"
    else:
        svg = d["svg"].replace("<svg ", f'<svg aria-label="{e(d["alt"])}" ', 1)
        cls = "th-figure"
    return (f'<figure class="{cls}" id="fig-{e(d["id"])}">{svg}'
            f'<figcaption><b>Figure {n}.</b> {e(d["caption"])}</figcaption></figure>')


def body_html(p: dict) -> tuple[str, list[tuple[str, str]]]:
    figs = {d["id"]: d for d in p["diagrams"]}
    order = {d["id"]: i + 1 for i, d in enumerate(p["diagrams"])}
    used, toc, out = set(), [], []
    for i, s in enumerate(p["sections"]):
        sid = slugify(s["heading"])[:40] or f"s{i}"
        toc.append((sid, s["heading"]))
        parts = re.split(r"(?m)^\s*\{\{\s*diagram:([\w-]+)\s*\}\}\s*$", s["markdown"])
        chunk = [render_markdown(parts[0])]
        for j in range(1, len(parts), 2):
            did = parts[j]
            if did in figs and did not in used:
                chunk.append(figure(figs[did], order[did]))
                used.add(did)
            chunk.append(render_markdown(parts[j + 1]))
        out.append(f'<section class="th-sec" id="{sid}"><h2>{e(s["heading"])}</h2>{"".join(chunk)}</section>')
    # Diagrams the writer forgot to place go after the first section.
    leftovers = [figure(d, order[d["id"]]) for d in p["diagrams"] if d["id"] not in used]
    if leftovers and out:
        out.insert(1, "".join(leftovers))
    return "".join(out), toc


def thumb(p: dict) -> str:
    if p["diagrams"]:
        return f'/thoughts/{p["slug"]}/{p["diagrams"][0]["id"]}.svg'
    return ""


def page_post(p: dict):
    draft = p["status"] != "published"
    path = post_path(p)
    body, toc = body_html(p)
    minutes = max(1, round(words(p) / 220))
    url = SITE + path
    schema = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"],
              "description": p["description"], "url": url, "datePublished": p.get("published") or p["created"],
              "keywords": ", ".join(p["tags"]), "author": {"@type": "Organization", "name": "DeployReady"},
              "publisher": {"@type": "Organization", "name": "DeployReady"}, "mainEntityOfPage": url}
    page = BP.head(f"{p['title']} | AI Thoughts | DeployReady", p["description"], path, None if draft else schema, "article",
                   extra='<link rel="alternate" type="application/rss+xml" title="AI Thoughts by DeployReady" href="/thoughts/feed.xml"/>\n')
    page = page.replace("</head>", '<link rel="stylesheet" href="/assets/css/thoughts.css"/>\n</head>')
    if draft:
        page = page.replace("<head>\n", '<head>\n<meta name="robots" content="noindex, nofollow"/>\n', 1)
    banner = (f'<div class="th-draft">Draft for review: not published and not indexed. To publish it, run '
              f'Actions → Publish AI Thought with slug <code>{e(p["slug"])}</code>.</div>') if draft else ""
    tags = "".join(f"<span>{e(t)}</span>" for t in p["tags"])
    tldr = "".join(f"<li>{e(t)}</li>" for t in p["tldr"])
    takeaways = "".join(f"<li>{e(t)}</li>" for t in p["takeaways"])
    sources = "".join(f'<li><a href="{e(s["url"])}" target="_blank" rel="noopener">{e(s["title"])}</a></li>'
                      for s in p["sources"])
    toc_html = "".join(f'<li><a href="#{sid}">{e(h)}</a></li>' for sid, h in toc)
    share_text = e(p["title"])
    comments = "" if draft else f"""
    <section class="th-comments" id="comments">
      <h2>Comments</h2>
      <p class="th-comments-note">Join the discussion. Comments are moderated; sign in with GitHub to comment.</p>
      <div id="giscus" data-term="{e(p['slug'])}"></div>
    </section>"""
    page += BP.nav("thoughts") + f"""{banner}
<header class="th-hero">
  <div class="container">
    <p class="th-crumbs"><a href="/thoughts/">Deep Dives</a> › {e(p['tags'][0] if p['tags'] else 'Article')}</p>
    <h1>{e(p['title'])}</h1>
    <p class="th-sub">{e(p['subtitle'])}</p>
    <div class="th-meta">{BP.new_stamp(p.get('published'))}<span>{fmt_date(p.get('published'))}</span><span>{minutes} min read</span><span>By DeployReady</span></div>
    <div class="th-tags">{tags}</div>
  </div>
</header>

<main class="th-main">
  <div class="container th-grid">
    <article class="th-article">
      <div class="th-tldr"><h2>TLDR</h2><ul>{tldr}</ul></div>
      {body}
      <div class="th-takeaways"><h2>Key takeaways</h2><ol>{takeaways}</ol></div>
      {'<div class="th-sources"><h2>Sources</h2><ol>' + sources + '</ol></div>' if sources else ''}
      <p class="th-note">Written with AI assistance from public sources and reviewed by the DeployReady team before publishing. It is general technical information, not professional advice. Spot an error? Email <a href="mailto:info@deployready.ai">info@deployready.ai</a>.</p>
      <div class="th-share" data-url="{e(url)}" data-title="{share_text}">
        <span>Share</span>
        <a href="https://www.linkedin.com/sharing/share-offsite/?url={e(url)}" target="_blank" rel="noopener">LinkedIn</a>
        <a href="https://twitter.com/intent/tweet?url={e(url)}&amp;text={share_text}" target="_blank" rel="noopener">X</a>
        <button type="button" class="th-copy">Copy link</button>
      </div>
      {comments}
    </article>
    <aside class="th-toc" aria-label="On this page">
      <h3>On this page</h3>
      <ol>{toc_html}</ol>
      <a class="th-toc-cta" href="/ask/?source=thought-{e(p['slug'])}">Ask us about this →</a>
    </aside>
  </div>
</main>

<section class="waitlist" id="brief">
  <div class="container waitlist-grid">
    <div>
      <span class="eyebrow" style="color:#fca5a5;">The Weekly Brief</span>
      <h2>Get each AI Thought in your inbox.</h2>
      <p>The AI news worth knowing every week, plus our newest deep technical read. Free.</p>
    </div>
    <form class="nl-bar" data-newsletter data-source="thoughts" novalidate style="margin-top:0;">
      <div class="nl-row">
        <label class="hp" aria-hidden="true">Leave empty<input type="checkbox" class="hp" tabindex="-1" autocomplete="off"/></label>
        <input type="email" name="email" placeholder="you@email.com" required aria-label="Email" autocomplete="email"/>
        <button type="submit">Get the Weekly Brief</button>
      </div>
      <div class="nl-msg" role="status"></div>
      <div class="nl-note">Unsubscribe anytime.</div>
    </form>
  </div>
</section>
""" + BP.footer('<script src="/assets/js/thoughts.js" defer></script>\n')
    rel = path.strip("/") + "/index.html"
    BP.write(rel, page)
    if not draft:
        for d in p["diagrams"]:
            svg = spec_svgs(d)[0] if d.get("spec") else d["svg"]
            BP.write(f"thoughts/{p['slug']}/{d['id']}.svg", svg + "\n")


def card(p: dict) -> str:
    t = thumb(p)
    img = f'<div class="thc-img"><img src="{t}" alt="" loading="lazy"/></div>' if t else ""
    tags = " · ".join(e(x) for x in p["tags"][:3])
    return f"""<a class="thc" href="/thoughts/{p['slug']}/">
  {img}<div class="thc-body"><span class="thc-meta">{BP.new_stamp(p['published'])}{fmt_date(p['published'])} · {max(1, round(words(p) / 220))} min read</span>
  <h3>{e(p['title'])}</h3><p>{e(p['subtitle'])}</p><span class="thc-tags">{tags}</span></div>
</a>"""


def next_slot(today: date) -> date:
    """The next scheduled draft day (1st or 15th, today included)."""
    if today.day in (1, 15):
        return today
    if today.day < 15:
        return today.replace(day=15)
    return (today.replace(day=28) + timedelta(days=4)).replace(day=1)


def coming_up() -> str:
    topics = load_upcoming()["topics"]
    if not topics:
        return ""
    drafted = [t for t in topics if t.get("status") == "drafted"]
    planned = [t for t in topics if t.get("status", "planned") == "planned"]
    nxt = (drafted or planned)[0]
    later = [t for t in planned if t is not nxt][:2]
    if nxt.get("status") == "drafted":
        when = '<span class="th-next-when">In final review · publishing in the next few days</span>'
    else:
        d = next_slot(datetime.now(timezone.utc).date())
        when = (f'<span class="th-next-when">Expected <time data-next-slot datetime="{d.isoformat()}">'
                f'{d.day} {d.strftime("%B %Y")}</time></span>')
    after = ""
    if later:
        after = ('<div class="th-next-after"><span class="th-next-label">After that</span><ul>'
                 + "".join(f"<li>{e(t['topic'])}</li>" for t in later) + "</ul></div>")
    return f"""<section class="th-next" aria-labelledby="th-next-title">
      <div class="th-next-main">
        <span class="th-next-label">Coming up next</span>
        {when}
        <h2 id="th-next-title">{e(nxt['topic'])}</h2>
        <p>{e(nxt.get('teaser', ''))}</p>
        <a class="th-next-cta" href="#brief">Get it in your inbox when it's out →</a>
      </div>
      {after}
    </section>
    <script>
    (function(){{var t=document.querySelector('[data-next-slot]');if(!t)return;
      var n=new Date(),d=n.getDate(),s;
      if(d===1||d===15)s=new Date(n.getFullYear(),n.getMonth(),d);
      else if(d<15)s=new Date(n.getFullYear(),n.getMonth(),15);
      else s=new Date(n.getFullYear(),n.getMonth()+1,1);
      t.textContent=s.toLocaleDateString('en-GB',{{day:'numeric',month:'long',year:'numeric'}});}})();
    </script>"""


def page_hub(published: list[dict]):
    if published:
        lead, rest = published[0], published[1:]
        listing = f'<div class="th-lead">{card(lead)}</div>' + (
            f'<h2 class="th-more">More AI Thoughts</h2><div class="th-cards">{"".join(card(p) for p in rest)}</div>' if rest else "")
    else:
        listing = """<div class="th-empty">
      <h2>The first AI Thought is on its way.</h2>
      <p>Twice a month we publish one in-depth technical read on what teams building with AI are wrestling with right now: data governance, cost, context rot, latency and more. Subscribe below to get it first.</p>
    </div>"""
    schema = {"@context": "https://schema.org", "@type": "Blog", "name": "AI Thoughts by DeployReady",
              "url": f"{SITE}/thoughts/", "publisher": {"@type": "Organization", "name": "DeployReady"}}
    page = BP.head("AI Deep Dives: Technical Reads on Building AI | DeployReady",
                   "An in-depth technical read twice a month on building and running AI: data governance, cost, context, latency, evaluation and more.",
                   "/thoughts/", schema, extra='<link rel="alternate" type="application/rss+xml" title="AI Thoughts by DeployReady" href="/thoughts/feed.xml"/>\n')
    page = page.replace("</head>", '<link rel="stylesheet" href="/assets/css/thoughts.css"/>\n</head>')
    page += BP.nav("thoughts") + f"""<header class="page-hero">
  <div class="container">
    <span class="eyebrow">Deep Dives · AI Thoughts</span>
    <h1>One deep technical read on AI, twice a month.</h1>
    <p>What teams building with AI are wrestling with right now, explained properly: data governance, cost, context rot, latency, evaluation and more. With diagrams, code and sources.</p>
  </div>
</header>
<main class="th-hub">
  <div class="container">
    {coming_up()}
    {listing}
  </div>
</main>
<section class="waitlist" id="brief">
  <div class="container waitlist-grid">
    <div>
      <span class="eyebrow" style="color:#fca5a5;">The Weekly Brief</span>
      <h2>Get each AI Thought in your inbox.</h2>
      <p>The AI news worth knowing every week, plus our newest deep technical read. Free.</p>
    </div>
    <form class="nl-bar" data-newsletter data-source="thoughts-hub" novalidate style="margin-top:0;">
      <div class="nl-row">
        <label class="hp" aria-hidden="true">Leave empty<input type="checkbox" class="hp" tabindex="-1" autocomplete="off"/></label>
        <input type="email" name="email" placeholder="you@email.com" required aria-label="Email" autocomplete="email"/>
        <button type="submit">Get the Weekly Brief</button>
      </div>
      <div class="nl-msg" role="status"></div>
      <div class="nl-note">Unsubscribe anytime.</div>
    </form>
  </div>
</section>
""" + BP.footer()
    BP.write("thoughts/index.html", page)


def build():
    posts = load_posts()
    # Remove generated pages first, so discarded drafts and old draft URLs disappear.
    if OUT.exists():
        for child in OUT.iterdir():
            if child.is_dir():
                shutil.rmtree(child)
    published = [p for p in posts if p["status"] == "published"]
    for p in posts:
        page_post(p)
    page_hub(published)
    index = [{"slug": p["slug"], "title": p["title"], "subtitle": p["subtitle"], "published": p["published"],
              "tags": p["tags"], "minutes": max(1, round(words(p) / 220)), "thumb": thumb(p)} for p in published]
    BP.write("public/data/thoughts-index.json",
             json.dumps({"items": index}, indent=2, ensure_ascii=False) + "\n")
    rss(published)
    home_latest(published[0] if published else None)
    from stamp_assets import stamp  # version tags on CSS/JS links, so browsers fetch fresh copies
    stamp()
    BP.sitemap()


def rss(published: list[dict]):
    from email.utils import format_datetime
    items = "".join(f"""  <item>
    <title>{e(p['title'])}</title>
    <link>{SITE}/thoughts/{p['slug']}/</link>
    <guid isPermaLink="true">{SITE}/thoughts/{p['slug']}/</guid>
    <pubDate>{format_datetime(datetime.fromisoformat(p['published']))}</pubDate>
    <description>{e(p['subtitle'])}</description>
{''.join(f'    <category>{e(t)}</category>' + chr(10) for t in p['tags'])}  </item>
""" for p in published[:20])
    BP.write("thoughts/feed.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>AI Thoughts by DeployReady</title>
  <link>{SITE}/thoughts/</link>
  <atom:link href="{SITE}/thoughts/feed.xml" rel="self" type="application/rss+xml"/>
  <description>One in-depth technical read on building and running AI, twice a month.</description>
  <language>en</language>
{items}</channel>
</rss>
""")


def home_latest(p: dict | None):
    """Writes the latest published post into the homepage between the THOUGHT markers."""
    home = ROOT / "index.html"
    t = home.read_text(encoding="utf-8")
    if "<!-- THOUGHT:START -->" not in t:
        return
    if p:
        # A slim banner above the AI lesson of the day, styled like the Learn by Doing banner.
        # "New ·" shows for the first week (site.js hides it after the date it carries).
        until = (datetime.fromisoformat(p["published"]).date() + timedelta(days=BP.NEW_DAYS)).isoformat()
        minutes = max(1, round(words(p) / 220))
        block = f"""    <a class="labs-band thought-band" href="/thoughts/{p['slug']}/">
      <span class="labs-band-pill"><span data-new-until="{until}" hidden>New · </span>Deep Dive</span>
      <span class="labs-band-text"><strong>{e(p['title'])}</strong> · {minutes} min read</span>
      <span class="labs-band-go">Read it →</span>
    </a>"""
    else:
        block = ""
    t = re.sub(r"(<!-- THOUGHT:START -->)(.*?)(<!-- THOUGHT:END -->)", lambda m: f"{m.group(1)}\n{block}\n{m.group(3)}", t, flags=re.S)
    home.write_text(t, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("generate")
    g.add_argument("--topic", default="")
    g.add_argument("--if-due", action="store_true", help="skip if this slot's draft already exists (scheduled runs)")
    for name in ("publish", "discard"):
        s = sub.add_parser(name)
        s.add_argument("--slug", required=True)
    sub.add_parser("build")
    a = ap.parse_args()
    if a.cmd == "generate":
        if a.if_due and not is_due():
            return
        cmd_generate(a.topic.strip()[:200])
    elif a.cmd == "publish":
        cmd_publish(a.slug.strip())
    elif a.cmd == "discard":
        cmd_discard(a.slug.strip())
    else:
        build()


if __name__ == "__main__":
    main()
