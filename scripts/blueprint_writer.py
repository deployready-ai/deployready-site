#!/usr/bin/env python3
"""AI Blueprints writer: a new architecture Blueprint once a week, drafted by Claude and
published only after human review.

    python scripts/blueprint_writer.py generate [--topic "Voice agent with Pipecat"]
    python scripts/blueprint_writer.py publish --slug SLUG
    python scripts/blueprint_writer.py discard --slug SLUG

Flow
  1. generate: takes the first "planned" topic from content/blueprints-backlog.json (or --topic),
     researches it with live web search (official docs, current framework APIs, real failure
     reports), then writes a Blueprint in the site's template: a real-world story, step-by-step
     and before/after diagrams, the system architecture, a latency and cost budget, problems and
     fixes, "build it with" options, FAQ and sources. Saved as content/blueprints/SLUG.json with
     status "draft" and rendered at an unlisted, noindex URL (/blueprints/drafts/TOKEN/).
  2. A person reads the draft, then runs "publish" (or "discard"). Only published Blueprints
     appear on /blueprints/, on the homepage and in the sitemap.

Safety: text is model-written, never copied; sources must be URLs the research step actually
found; diagrams are drawn by scripts/diagrams.py from plain data (the model writes no SVG).

Environment: ANTHROPIC_API_KEY (generate only), BLUEPRINT_MODEL (default claude-opus-5-5),
BLUEPRINT_RESEARCH_MODEL (default claude-sonnet-5-5), BLUEPRINT_BUDGET_USD (default 3.00).
"""
from __future__ import annotations

import argparse
import json
import re
import secrets
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import List, Literal

from pydantic import BaseModel

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thoughts as TH  # noqa: E402  (spend tracking, budget checks, logging, helpers)
import diagrams as DG  # noqa: E402
import blueprints_data as BD  # noqa: E402

import os  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "blueprints"
BACKLOG = ROOT / "content" / "blueprints-backlog.json"
SITE = TH.SITE

# Reuse the Deep Dives spend tracking with this writer's own models and budget.
TH.MODEL = os.environ.get("BLUEPRINT_MODEL") or "claude-opus-5-5"
TH.RESEARCH_MODEL = os.environ.get("BLUEPRINT_RESEARCH_MODEL") or "claude-sonnet-5-5"
TH.RUN_BUDGET_USD = float(os.environ.get("BLUEPRINT_BUDGET_USD") or 3.00)
TH.BUDGET_VAR = "BLUEPRINT_BUDGET_USD"
TH.MAX_SEARCHES = 8
TH.WRITE_MAX_TOKENS = 32000
log, gh_output, norm_url, now_iso, slugify = TH.log, TH.gh_output, TH.norm_url, TH.now_iso, TH.slugify
SLUG_RE = TH.SLUG_RE

ICON_NAMES = sorted(k for k in DG.ICONS if k != "dot")


# ─────────────────────────────────────────────────────────────── schema ──

class Step(BaseModel):
    title: str
    detail: str
    icon: str


class Lane(BaseModel):
    label: str
    tone: Literal["neutral", "good", "bad"]
    steps: List[Step]


class Flow(BaseModel):
    heading: str
    intro: str
    title: str
    caption: str
    lanes: List[Lane]


class Node(BaseModel):
    name: str
    detail: str


class Architecture(BaseModel):
    ingress: List[Node]
    guardrails: List[Node]
    orchestrator: List[Node]
    memory_tools: List[Node]
    observability: List[str]


class Metric(BaseModel):
    label: str
    value: str
    note: str


class BudgetRow(BaseModel):
    component: str
    latency: str
    cost: str
    note: str


class Problem(BaseModel):
    title: str
    see: str
    why: str
    fixes: List[str]


class BeforeAfter(BaseModel):
    title: str
    caption: str
    before_label: str
    before_steps: List[Step]
    after_label: str
    after_steps: List[Step]


class Part(BaseModel):
    component: str
    how: str


class BuildOption(BaseModel):
    name: str
    fit: str
    text: str
    parts: List[Part]
    code: str


class Faq(BaseModel):
    question: str
    answer: str


class Source(BaseModel):
    title: str
    url: str


class Blueprint(BaseModel):
    title: str
    seo_title: str
    seo_desc: str
    slug: str
    category: Literal["Agentic Systems", "Voice AI", "Search & Recommendations", "Chat & RAG", "Governance & Gateway"]
    complexity: Literal["Intermediate", "Production-Grade"]
    summary: str
    bottleneck: str
    tags: List[str]
    story_title: str
    story_text: str
    metrics: List[Metric]
    use: List[str]
    avoid: List[str]
    flow: Flow
    architecture: Architecture
    budget: List[BudgetRow]
    budget_latency_total: str
    budget_cost_total: str
    problems_intro: str
    problems: List[Problem]
    before_after: BeforeAfter
    build_heading: str
    build_intro: str
    build_note: str
    build_options: List[BuildOption]
    faq: List[Faq]
    sources: List[Source]


# ─────────────────────────────────────────────────────────────── prompts ──

RESEARCH_SYSTEM = """You are the research editor of DeployReady's "AI Blueprints": production reference architectures for teams building AI systems. Each Blueprint explains one architecture with diagrams, the problems teams hit in production, how to fix them, and how to build it with today's frameworks and tools.

Your job: research the topic you are given with web search and write a brief for the writer. Prioritise:
1. Official documentation for every framework, SDK or service that belongs in the "build it with" section: current class, function and option names, current major versions, anything recently renamed or deprecated.
2. Real production problems: engineering blog posts, incident write-ups, GitHub issues and practitioner discussions describing what goes wrong and how teams fixed it.
3. Realistic numbers (latency, cost, quality) that a source actually states.
4. What people search for: the questions in "people also ask" style around the target searches.

Brief format (plain text, these headings):
TOPIC:
ANGLE: who this is for, and the one problem the Blueprint is built around.
STORY IDEAS: one or two realistic, specific production situations that show the problem (made-up but plausible; no real company names).
ARCHITECTURE: the stages and components, how data flows, and why.
PROBLEMS AND FIXES: 4 or 5, each with what teams see, why it happens, and concrete fixes.
FRAMEWORKS AND TOOLS: for 2 to 4 options, the exact current component names for each part of the architecture, with the docs URL and version.
NUMBERS: only figures a source states, each with its URL.
QUESTIONS PEOPLE ASK:
SOURCES: one per line as "Title | URL", only pages you actually found with search.

Be accurate. Never invent API names, figures, products or URLs. If you could not confirm a name in official docs, say so."""

WRITER_SYSTEM = """You are the lead writer of DeployReady's "AI Blueprints": production reference architectures for engineers, architects and technical leaders. Write one Blueprint from the research brief, as JSON in the format requested.

Voice: human and story-led, like a senior engineer who has run this in production explaining it to a colleague over coffee. Open with a short, specific scenario the reader recognises. Plain English, short sentences, jargon explained the first time it appears. Write as "we" or "DeployReady"; never name or invent individual authors. No hype words (revolutionary, game-changing, unlock, delve, landscape, seamless). Use British-neutral spelling (summarise, optimise). No politics, regulation or legal cases.

Accuracy: use only facts from the brief. Framework class, function and option names must come from the brief's official documentation; if the brief could not confirm a name, describe the capability instead of naming it. Never invent numbers, URLs, products or features. Latency and cost figures are planning estimates for a typical deployment using mid-tier hosted models; keep them realistic and consistent with each other.

Field rules:
- title: "<Architecture>, Explained" or a similarly plain title, at most 55 characters.
- seo_title: at most 60 characters, includes the main search phrase, ends with "| DeployReady" if it fits.
- seo_desc: 140 to 160 characters, includes the main search phrase.
- slug: lowercase words joined by hyphens, at most 60 characters, built from the main search phrase.
- summary: 2 or 3 sentences: what it is and what this version adds for production.
- bottleneck: one or two sentences on how this kind of system usually fails.
- tags: 8 to 14 lowercase search phrases and component names.
- story_title: one short, vivid sentence. story_text: 3 short paragraphs separated by a blank line; **bold** allowed for the key fact.
- metrics: exactly 4 headline planning targets (short label, short value, and note: one plain sentence of at most 90 characters saying what the figure means to someone who has not read the page).
- use and avoid: exactly 4 each, one sentence each. "avoid" points to the simpler alternative.
- flow: the step-by-step diagram. heading "How it works, step by step"; intro 2 or 3 sentences with **bold** lane names; 2 or 3 lanes, each with 3 to 6 steps. Step title at most 24 characters, detail at most 45 characters. Tones: neutral for set-up or background pipelines, good for the main path.
- icon (on every step): one of {icons}. Choose the one that best fits the step.
- architecture: 1 to 3 components for each of ingress, guardrails, orchestrator, memory_tools (name at most 28 characters, detail at most 60), and exactly 4 short observability signals.
- budget: 5 or 6 rows (component, latency, cost, note; note may be empty). budget_latency_total and budget_cost_total: the totals, e.g. "p95 < 4 s" and "$5–$15 per 1,000 answers".
- problems: 4 or 5. Each: a short title; "see" = what users and teams notice; "why" = the root cause; 3 or 4 concrete fixes.
- before_after: a diagram from a naive demo version (tone bad) to the production version (tone good), 3 to 6 steps each, same length limits as flow steps.
- build_options: 3 or 4 options (frameworks, SDKs or service combinations from the brief, plus "Plain Python" or "Plain TypeScript" where it helps). Each: name, fit ("Best when…"), one or two sentences, 4 or 5 parts mapping an architecture component to the exact framework feature, and code: either empty or a short, correct sketch (at most 25 lines) of the control flow. Only one or two options should have code.
- build_heading: "Build it with X, Y or Z". build_note: one sentence telling readers that framework APIs change and to check the docs, naming any recent renames from the brief.
- faq: 5 or 6 questions people actually search, each answered in 2 to 4 sentences.
- sources: 4 to 7, title and URL, only from the brief.

Below is one published Blueprint in our internal format, as the quality and style reference. Match its depth, tone and specificity; do not reuse its scenario or wording.

{example}"""


# ───────────────────────────────────────────────────────────── storage ──

def load_all() -> list[dict]:
    return [json.loads(f.read_text(encoding="utf-8")) for f in sorted(CONTENT.glob("*.json"))]


def save(b: dict):
    CONTENT.mkdir(parents=True, exist_ok=True)
    (CONTENT / f"{b['slug']}.json").write_text(json.dumps(b, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def load_backlog() -> dict:
    return json.loads(BACKLOG.read_text(encoding="utf-8"))


def save_backlog(d: dict):
    BACKLOG.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def month_year() -> str:
    return datetime.now(timezone.utc).strftime("%B %Y")


# ─────────────────────────────────────────────────────────── generate ──

def research(client, topic: str, system: str = RESEARCH_SYSTEM) -> tuple[str, set[str]]:
    today = datetime.now(timezone.utc).strftime("%d %B %Y")
    messages = [{"role": "user", "content": f"Today is {today}.\n\n{topic}\n\nResearch now, then write the brief."}]
    tools = [{"type": "web_search_20260318", "name": "web_search", "max_uses": TH.MAX_SEARCHES}]
    urls: set[str] = set()
    prev_input = 0
    for _ in range(TH.MAX_RESEARCH_TURNS):
        TH._check_budget("a research turn", TH.research_turn_worst(prev_input) + TH.write_worst(40000))
        with client.messages.stream(model=TH.RESEARCH_MODEL, max_tokens=TH.RESEARCH_MAX_TOKENS, system=system,
                                    tools=tools, messages=messages, output_config={"effort": "medium"}) as stream:
            resp = stream.get_final_message()
        log(f"  research turn: stop={resp.stop_reason} in={resp.usage.input_tokens} out={resp.usage.output_tokens}")
        TH._record(resp, TH.RESEARCH_MODEL)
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


def example_json() -> str:
    ex = next(b for b in BD.BLUEPRINTS if b["slug"] == "ai-agent-architecture")
    keep = {k: v for k, v in ex.items() if k not in ("sla", "published", "updated", "versions")}
    return json.dumps(keep, ensure_ascii=False, indent=1)


def parse_blueprint(text: str) -> Blueprint:
    """The JSON object in the reply (ignoring any code fence or stray words), checked against the schema."""
    return Blueprint.model_validate_json(text[text.find("{"):text.rfind("}") + 1])


def write(client, brief: str) -> Blueprint:
    # The schema goes in the prompt, not in output_format: it is too large for the API to compile
    # ("compiled grammar is too large"), so the reply is validated here and repaired once if needed.
    schema = json.dumps(Blueprint.model_json_schema(), separators=(",", ":"))
    system = (WRITER_SYSTEM.replace("{icons}", ", ".join(ICON_NAMES)).replace("{example}", example_json())
              + "\n\nReply with one JSON object and nothing else: no code fence, no commentary. "
              + "It must match this JSON Schema, including every required field:\n" + schema)
    messages = [{"role": "user", "content": f"Research brief:\n\n{brief}\n\nWrite the Blueprint now."}]
    sent = len(brief) + len(system)
    for attempt in (1, 2):
        TH._check_budget("writing", TH.write_worst(sent))
        with client.messages.stream(model=TH.MODEL, max_tokens=TH.WRITE_MAX_TOKENS, output_config={"effort": "medium"},
                                    system=system, messages=messages) as stream:
            resp = stream.get_final_message()
        log(f"  writing: stop={resp.stop_reason} in={resp.usage.input_tokens} out={resp.usage.output_tokens}")
        TH._record(resp, TH.MODEL)
        if resp.stop_reason in ("refusal", "max_tokens"):
            raise SystemExit(f"Writing failed (stop_reason={resp.stop_reason}).")
        text = "".join(b.text for b in resp.content if b.type == "text")
        try:
            return parse_blueprint(text)
        except ValueError as err:  # pydantic's ValidationError is a ValueError
            log(f"  attempt {attempt}: the reply did not match the schema:\n{str(err)[:2000]}")
            messages += [{"role": "assistant", "content": resp.content},
                         {"role": "user", "content": "That did not match the schema:\n" + str(err)[:4000]
                                                     + "\n\nSend the whole corrected JSON object."}]
            sent += len(text) + 4000
    raise SystemExit("Writing failed: the reply did not match the Blueprint schema after one retry.")


def steps(ss: list[Step]) -> list:
    return [[s.title.strip(), s.detail.strip()] + ([s.icon] if s.icon in DG.ICONS else []) for s in ss]


def to_site(bp: Blueprint, found: set[str]) -> tuple[dict, list[str]]:
    """The model's output in the site's Blueprint format, plus notes for the reviewer."""
    notes = []
    found_n = {norm_url(u) for u in found}
    sources = [[s.title.strip(), s.url.strip()] for s in bp.sources if norm_url(s.url) in found_n]
    dropped = [s.url for s in bp.sources if norm_url(s.url) not in found_n]
    if dropped:
        notes.append(f"Dropped {len(dropped)} source(s) the research step never found: {', '.join(dropped)}")
    if len(sources) < 3:
        notes.append(f"Only {len(sources)} verified source(s).")
    a = bp.architecture
    b = {
        "title": bp.title.strip(), "seo_title": bp.seo_title.strip(), "seo_desc": bp.seo_desc.strip(),
        "category": bp.category, "complexity": bp.complexity, "summary": bp.summary.strip(),
        "bottleneck": bp.bottleneck.strip(), "tags": [t.strip().lower() for t in bp.tags][:14],
        "story": {"title": bp.story_title.strip(), "text": bp.story_text.strip()},
        "metrics": [[m.label, m.value, m.note] for m in bp.metrics][:4],
        "use": bp.use[:4], "avoid": bp.avoid[:4],
        "flow": {"heading": bp.flow.heading, "intro": bp.flow.intro, "title": bp.flow.title, "caption": bp.flow.caption,
                 "lanes": [{"label": ln.label, "tone": ln.tone, "steps": steps(ln.steps)} for ln in bp.flow.lanes]},
        "diagram": {"Ingress": [[n.name, n.detail] for n in a.ingress],
                    "Guardrails": [[n.name, n.detail] for n in a.guardrails],
                    "Orchestrator": [[n.name, n.detail] for n in a.orchestrator],
                    "Memory / Tools": [[n.name, n.detail] for n in a.memory_tools],
                    "Observability": a.observability[:4]},
        "budget": [[r.component, r.latency, r.cost, r.note] for r in bp.budget],
        "budget_total": [bp.budget_latency_total, bp.budget_cost_total],
        "problems": {
            "heading": "Problems we see in production, and how we fix them", "intro": bp.problems_intro,
            "items": [{"title": p.title, "see": p.see, "why": p.why, "fixes": p.fixes} for p in bp.problems],
            "diagram": {"title": bp.before_after.title, "caption": bp.before_after.caption, "lanes": [
                {"label": bp.before_after.before_label, "tone": "bad", "steps": steps(bp.before_after.before_steps)},
                {"label": bp.before_after.after_label, "tone": "good", "steps": steps(bp.before_after.after_steps)}]},
        },
        "build": {"heading": bp.build_heading, "intro": bp.build_intro, "note": bp.build_note, "options": [
            {"name": o.name, "fit": o.fit, "text": o.text, **({"parts": [[p.component, p.how] for p in o.parts]} if o.parts else {}),
             **({"code": o.code.rstrip()} if o.code.strip() else {})} for o in bp.build_options]},
        "faq": [[f.question, f.answer] for f in bp.faq],
        "sources": sources,
        "versions": "Figures are planning estimates for a typical deployment using mid-tier hosted models, not guarantees. Validate with your own workload.",
    }
    # Light checks for the reviewer; none of them blocks the draft.
    if len(b["use"]) != len(b["avoid"]):
        n = min(len(b["use"]), len(b["avoid"]))
        b["use"], b["avoid"] = b["use"][:n], b["avoid"][:n]
    for stage in BD.STAGES:
        if not b["diagram"][stage]:
            notes.append(f"Architecture stage '{stage}' is empty.")
    for o in bp.build_options:
        if o.code.strip() and "python" in o.name.lower():
            try:
                compile(o.code, o.name, "exec")
            except SyntaxError as err:
                notes.append(f"Code in '{o.name}' is not valid Python: {err}")
    if len(bp.seo_title) > 60:
        notes.append(f"SEO title is {len(bp.seo_title)} characters (over 60).")
    return b, notes


def last_slot(today: date) -> date:
    """The most recent scheduled day: Monday."""
    return today - timedelta(days=today.weekday())


def is_due() -> bool:
    """Scheduled runs retry the next day (GitHub sometimes drops them); only the first one writes."""
    slot = last_slot(datetime.now(timezone.utc).date()).isoformat()
    done = [b["slug"] for b in load_all() if (b.get("created") or "")[:10] >= slot]
    if done:
        log(f"Already drafted since {slot}: {done}. Nothing to do.")
        gh_output(skip="true")
        return False
    return True


def cmd_generate(topic: str):
    import anthropic
    client = anthropic.Anthropic()
    backlog = load_backlog()
    queued = None
    if topic:
        prompt = f"Topic: {topic}"
    else:
        queued = next((t for t in backlog["topics"] if t.get("status", "planned") == "planned"), None)
        if not queued:
            raise SystemExit("The backlog has no planned topics. Add some to content/blueprints-backlog.json.")
        topic = queued["topic"]
        prompt = (f"Topic: {queued['topic']}\nThe problem it solves: {queued['problem']}\n"
                  f"Searches it should rank for: {', '.join(queued['searches'])}")
        log(f"Next topic from the backlog: {topic}")
    existing = [b["title"] for b in BD.BLUEPRINTS + BD.DRAFTS]
    prompt += "\n\nBlueprints already on the site (link-worthy, but do not repeat):\n" + "\n".join(f"- {t}" for t in existing)
    log(f"Researching with {TH.RESEARCH_MODEL}…")
    brief, found = research(client, prompt)
    log(f"Writing with {TH.MODEL}…")
    bp = write(client, brief)
    b, notes = to_site(bp, found)

    slug = slugify(bp.slug or bp.title)
    taken = {x["slug"] for x in BD.BLUEPRINTS + BD.DRAFTS}
    base, n = slug, 2
    while slug in taken:
        slug, n = f"{base}-{n}", n + 1
    b = {"slug": slug, "status": "draft", "draft_token": secrets.token_hex(6), "created": now_iso(), "published": None,
         "updated": month_year(), "topic": topic, **b, "model": TH.MODEL, "review_notes": notes,
         "cost_usd": round(TH.SPEND["usd"], 2), "brief": brief}
    save(b)
    if queued:
        queued["status"], queued["slug"] = "drafted", slug
        save_backlog(backlog)
    rebuild()
    url = f"{SITE}/blueprints/drafts/{b['draft_token']}/"
    log(f"Draft ready: {url} (cost ${TH.SPEND['usd']:.2f})")
    for note in notes:
        log(f"  review note: {note}")
    gh_output(slug=slug, title=b["title"].replace("\n", " "), url=url, cost=f"{TH.SPEND['usd']:.2f}",
              notes=" / ".join(notes).replace("\n", " ") or "none")


# ─────────────────────────────────────────────────── publish / discard ──

def find(slug: str) -> dict:
    if not SLUG_RE.match(slug or ""):
        raise SystemExit(f"Invalid slug: {slug!r}")
    f = CONTENT / f"{slug}.json"
    if not f.exists():
        raise SystemExit(f"No Blueprint with slug {slug!r}. Drafts: {[b['slug'] for b in load_all() if b['status'] == 'draft']}")
    return json.loads(f.read_text(encoding="utf-8"))


def mark_backlog(slug: str, status: str | None):
    backlog = load_backlog()
    for t in backlog["topics"]:
        if t.get("slug") == slug:
            if status:
                t["status"] = status
            else:
                t["status"] = "planned"
                t.pop("slug", None)
    save_backlog(backlog)


def cmd_publish(slug: str):
    b = find(slug)
    if b["status"] == "published":
        log(f"{slug} is already published.")
        return
    b["status"], b["published"], b["updated"] = "published", now_iso(), month_year()
    save(b)
    mark_backlog(slug, "published")
    rebuild()
    gh_output(url=f"{SITE}/blueprints/{slug}/", title=b["title"])
    log(f"Published: {SITE}/blueprints/{slug}/")


def cmd_discard(slug: str):
    b = find(slug)
    if b["status"] == "published":
        raise SystemExit(f"{slug} is published; discard only removes drafts.")
    (CONTENT / f"{slug}.json").unlink()
    mark_backlog(slug, None)
    rebuild()
    gh_output(title=b["title"])
    log(f"Discarded draft {slug}.")


def rebuild():
    """Re-render the site in a fresh process, so the newly saved Blueprint is loaded."""
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build_pages.py")], check=True)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("generate")
    g.add_argument("--topic", default="")
    g.add_argument("--if-due", action="store_true", help="skip if this slot's draft already exists (scheduled runs)")
    for name in ("publish", "discard"):
        s = sub.add_parser(name)
        s.add_argument("--slug", required=True)
    a = ap.parse_args()
    if a.cmd == "generate":
        if a.if_due and not is_due():
            return
        cmd_generate(a.topic.strip()[:200])
    elif a.cmd == "publish":
        cmd_publish(a.slug.strip())
    else:
        cmd_discard(a.slug.strip())


if __name__ == "__main__":
    main()
