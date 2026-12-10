#!/usr/bin/env python3
"""AI Radar pipeline.

Fetches new posts from AI labs, engineering blogs and technology news, and asks
Claude to score each one for two sections of the Radar:
  - Top AI News: what everyone should know (launches, specs, problems, fixes, wider impact)
  - For teams:   relevance to deploying and governing AI inside an enterprise
Items scoring 7+ in either section are merged into public/data/feed.json
(capped at the 80 most recent unique articles).

Topic filter: only AI and technology stories are published, never political, regulatory or legal news. Claude
flags each article (about_ai_or_tech, political), and a headline word-list backs it up;
the word-list is also applied to stories already in the feed, so a rule change cleans them out.

Copyright: the feed stores only the headline, link, source, date and our own
AI-written takeaways. Article text is used for scoring only and is never published.

    python scripts/update_feed.py            # normal run (needs ANTHROPIC_API_KEY)
    python scripts/update_feed.py --dry-run  # fetch only: list candidates, no API calls

Environment:
    ANTHROPIC_API_KEY   required for scoring
    RADAR_MODEL         optional model override (default: claude-haiku-5-5)
    RADAR_MAX_ARTICLES  optional cap on articles scored this run (default: 40)
    RADAR_BUDGET_USD    optional hard cap on estimated spend per run in USD (default: 0.50)

Token use is kept low: thinking is off (scoring is a classification task), the system
prompt is cached so each call after the first reads it at a tenth of the price, article
text is trimmed to the opening section, and the run prints its token use and cost.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import ssl
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import List, Literal
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

import feedparser
from pydantic import BaseModel, ValidationError

ROOT = Path(__file__).resolve().parent.parent
FEED_PATH = ROOT / "public" / "data" / "feed.json"
SEEN_PATH = ROOT / "scripts" / "state" / "radar_seen.json"  # scored URLs, so nothing is paid for twice

MODEL = os.environ.get("RADAR_MODEL") or "claude-haiku-5-5"  # empty when the Actions variable is unset
MIN_SCORE = 7
MAX_ITEMS = 80
LOOKBACK_DAYS = 10
MAX_PER_SOURCE = 5         # newest unseen items considered per source per run
MAX_SCORED_PER_RUN = int(os.environ.get("RADAR_MAX_ARTICLES") or 40)  # cap on API calls per run (candidates alternate between sources)
MAX_CONTENT_CHARS = 2500   # opening of the article sent for scoring; enough to judge it, far fewer tokens
MAX_OUTPUT_TOKENS = 600    # the JSON assessment is ~200 tokens
# USD per million tokens (input, output), for the cost estimate and the per-run budget.
# Unknown models are costed at the most expensive rate, so the budget errs on the safe side.
PRICES = {"claude-haiku-5-5": (0.10, 0.50), "claude-sonnet-5-5": (1.50, 7.50), "claude-opus-5-5": (4.00, 20.00)}
PRICE_IN, PRICE_OUT = PRICES.get(MODEL, (4.00, 20.00))
# Hard cap on estimated spend per run (USD). The run stops before the next API call once reached.
RUN_BUDGET_USD = float(os.environ.get("RADAR_BUDGET_USD") or 0.50)
MAX_SEEN = 3000
UA = "Mozilla/5.0 (compatible; DeployReadyRadar/1.0; +https://deployready.ai/radar/)"

TEAM_CATEGORIES = ("Governance & Risk", "Architecture", "Agents in Production", "ROI & Strategy")
NEWS_CATEGORIES = ("Model Launches", "Tools & Features", "Problems & Risks", "Fixes & Breakthroughs", "Society & Impact")

SOURCES = [
    {"name": "AWS Machine Learning Blog", "kind": "rss", "url": "https://aws.amazon.com/blogs/machine-learning/feed/"},
    {"name": "NVIDIA Technical Blog", "kind": "rss", "url": "https://developer.nvidia.com/blog/feed"},
    # Anthropic publishes no RSS feed, so its newsroom page is read directly.
    {"name": "Anthropic", "kind": "anthropic", "url": "https://www.anthropic.com/news"},
    {"name": "LangChain Blog", "kind": "rss", "url": "https://www.langchain.com/blog/rss.xml"},
    {"name": "Hugging Face Blog", "kind": "rss", "url": "https://huggingface.co/blog/feed.xml"},
    {"name": "VentureBeat AI", "kind": "rss", "url": "https://venturebeat.com/category/ai/feed/"},
    # AI labs: model launches and specs
    {"name": "OpenAI", "kind": "rss", "url": "https://openai.com/news/rss.xml"},
    {"name": "Google DeepMind", "kind": "rss", "url": "https://deepmind.google/blog/rss.xml"},
    {"name": "Google AI", "kind": "rss", "url": "https://blog.google/technology/ai/rss/"},
    # Technology news: problems, fixes, policy and wider impact
    {"name": "The Verge", "kind": "rss", "url": "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml"},
    {"name": "TechCrunch", "kind": "rss", "url": "https://techcrunch.com/category/artificial-intelligence/feed/"},
    {"name": "MIT Technology Review", "kind": "rss", "url": "https://www.technologyreview.com/topic/artificial-intelligence/feed"},
    {"name": "Ars Technica", "kind": "rss", "url": "https://arstechnica.com/ai/feed/"},
]

# Headline backstop for the topic filter. Kept narrow so AI stories aren't caught by accident:
# politics, elections, government figures, war and military, geopolitics, criminal cases,
# regulation and legislation, and lawsuits or court cases.
POLITICAL_TITLE = re.compile(r"\b(" + "|".join([
    r"elections?", r"electoral", r"vot(e|es|ers|ing)", r"ballots?", r"campaign trail", r"democrats?", r"republicans?", r"gop",
    r"senat(e|or|ors)", r"congress(ional|man|woman)?", r"parliament(ary)?", r"lawmakers?", r"politic(s|al|ian|ians)",
    r"white house", r"pentagon", r"kremlin", r"prime minister", r"president (trump|biden|putin|xi)", r"trump", r"biden", r"putin",
    r"military", r"army", r"navy", r"troops", r"warfare", r"missiles?", r"drone boats?", r"airstrikes?", r"ceasefire",
    r"sanctions?", r"smuggl(e|ed|ing|er|ers)", r"espionage", r"geopolitic(s|al)", r"tariffs?", r"immigration", r"protests?",
    r"iran(ian)?", r"israel(i)?", r"gaza", r"ukrain(e|ian)", r"russia(n)?", r"north korea(n)?", r"strait of hormuz",
    r"doj", r"department of justice", r"indicted", r"indictment", r"unsealed",
    r"lawsuits?", r"sues", r"sued", r"suing", r"courts?", r"judges?", r"ruling", r"verdict", r"settlement", r"antitrust",
    r"regulat(e|es|ed|ion|ions|or|ors|ory)", r"legislat(ion|ive|ure|ors)", r"laws?", r"ftc", r"european commission",
    r"ai act", r"copyright office",
]) + r")\b", re.I)


def political_title(title: str) -> bool:
    return bool(POLITICAL_TITLE.search(title or ""))


SYSTEM_PROMPT = """You are the editor of DeployReady's AI Radar, a daily curated feed with two sections. Assess each article for both.

FIRST, TOPIC CHECK. The Radar publishes only AI and technology stories, and never political, regulatory or legal news.
- about_ai_or_tech: true only if the article's main subject is artificial intelligence or technology (models, products, research, engineering, infrastructure, chips, security, the tech industry). False if AI or tech is only mentioned in passing.
- political: true if the article's main subject is politics, government, regulation or the law: elections, politicians or parties, government conflicts, war, military or defence, diplomacy or geopolitics, sanctions, export controls or smuggling, laws, regulations, regulators and AI acts, lawsuits, court cases, copyright disputes, criminal investigations or prosecutions, protests, or partisan debate. This applies even when AI or chips are involved.
If about_ai_or_tech is false or political is true, set news_score and team_score to 1.

SECTION 1: TOP AI NEWS, for a broad audience: students, professionals, small business owners and curious readers who want to know the AI developments everyone should be aware of.
news_score from 1 to 10:
- 9-10: major model or product launches from leading AI companies with notable capabilities or specs; significant failures, safety or security incidents affecting many people; breakthroughs with clear real-world impact.
- 7-8: notable launches, features, research results, problems or fixes that an informed, curious person would want to know about.
- 4-6: incremental updates, niche technical posts, minor partnerships.
- 1-3: funding, valuations, deals, events, hiring, rumour, opinion without substance, or promotional content.
news_category, the single best fit:
- Model Launches: new or updated AI models and their capabilities and specs.
- Tools & Features: new products and features people can use.
- Problems & Risks: failures, incidents, safety, security, misuse, legal disputes.
- Fixes & Breakthroughs: solutions, research results, improvements.
- Society & Impact: effects on jobs, education, daily life and safety debates (never politics, regulation or legal cases).
news_takeaways: exactly two plain-English sentences, each at most 30 words. First: what happened, in your own words. Second: why it matters to an everyday reader. Explain any jargon briefly.

SECTION 2: FOR TEAMS, for enterprise AI leaders (CIOs, heads of AI and data, architects, risk and compliance leads) moving AI from pilot to production.
team_score from 1 to 10:
- 9-10: concrete production lessons, reference architectures, governance and risk practices teams can adopt, case studies with measured outcomes.
- 7-8: practical enterprise-relevant guidance, or announcements that change what enterprises can deploy (enterprise capabilities, security and compliance features, evaluation and monitoring methods).
- 4-6: interesting but general; research-heavy; narrow developer tutorials without enterprise implications.
- 1-3: consumer features, funding or valuation news, hype, events, hiring, opinion without substance.
Set consumer_hype to true for consumer-product, marketing or hype pieces.
team_category, the single best fit:
- Governance & Risk: internal AI governance, security, safety, model risk, assurance and evaluation for sign-off.
- Architecture: platforms, infrastructure, retrieval, data, MLOps/LLMOps, inference, cost and performance engineering.
- Agents in Production: agentic systems, tool use, multi-agent workflows, agent reliability and operations.
- ROI & Strategy: business value, adoption, operating models, outcome-backed case studies, market shifts that matter to enterprise buyers.
team_takeaways: exactly two sentences, each at most 30 words, giving a concrete implementation takeaway for an enterprise AI leader: what to do, check or watch.

Rules for all takeaways: use only what the article supports, never invent specs, numbers or names, never copy sentences or distinctive phrases from the article, and avoid hype words."""


class Assessment(BaseModel):
    about_ai_or_tech: bool
    political: bool
    news_score: int
    news_category: Literal["Model Launches", "Tools & Features", "Problems & Risks", "Fixes & Breakthroughs", "Society & Impact"]
    news_takeaways: List[str]
    team_score: int
    consumer_hype: bool
    team_category: Literal["Governance & Risk", "Architecture", "Agents in Production", "ROI & Strategy"]
    team_takeaways: List[str]


# ─────────────────────────────────────────────────────────── helpers ──

def log(*a):
    print(*a, file=sys.stderr, flush=True)


# CA bundle: SSL_CERT_FILE if set (e.g. behind a TLS-inspecting proxy), else certifi (ships with
# the anthropic SDK and fixes missing CA certs on macOS python.org installs), else system default.
if os.environ.get("SSL_CERT_FILE"):
    _SSL = ssl.create_default_context(cafile=os.environ["SSL_CERT_FILE"])
else:
    try:
        import certifi
        _SSL = ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        _SSL = ssl.create_default_context()


def http_get(url: str, timeout: int = 20) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout, context=_SSL) as r:
        return r.read()


def strip_html(s: str) -> str:
    s = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", s or "")
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def normalize_url(u: str) -> str:
    p = urlsplit(u.strip())
    q = [(k, v) for k, v in parse_qsl(p.query) if not k.lower().startswith(("utm_", "mc_", "ref"))]
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), p.path.rstrip("/") or "/", urlencode(q), ""))


def item_id(url: str) -> str:
    return hashlib.sha1(normalize_url(url).encode()).hexdigest()[:12]


def to_utc(struct) -> datetime | None:
    if not struct:
        return None
    return datetime(*struct[:6], tzinfo=timezone.utc)


def parse_iso(s: str) -> datetime | None:
    try:
        d = datetime.fromisoformat(s.replace("Z", "+00:00"))
        return d if d.tzinfo else d.replace(tzinfo=timezone.utc)
    except (ValueError, AttributeError):
        return None


def load_json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return default


# ─────────────────────────────────────────────────────────── sources ──

def fetch_rss(src: dict) -> list[dict]:
    parsed = feedparser.parse(http_get(src["url"]))
    if parsed.bozo and not parsed.entries:
        raise ValueError(f"unparseable feed: {parsed.bozo_exception}")
    out = []
    for e in parsed.entries:
        link = e.get("link")
        title = strip_html(e.get("title", ""))
        if not link or not title:
            continue
        body = ""
        if e.get("content"):
            body = e["content"][0].get("value", "")
        body = strip_html(body or e.get("summary", ""))
        out.append({
            "title": title, "url": link, "source": src["name"],
            "published": to_utc(e.get("published_parsed") or e.get("updated_parsed")),
            "content": body,
        })
    return out


def _meta(page: str, prop: str) -> str:
    m = re.search(rf'<meta[^>]+(?:property|name)="{re.escape(prop)}"[^>]+content="([^"]*)"', page) or \
        re.search(rf'<meta[^>]+content="([^"]*)"[^>]+(?:property|name)="{re.escape(prop)}"', page)
    return html.unescape(m.group(1)).strip() if m else ""


def fetch_anthropic(src: dict, known: set[str]) -> list[dict]:
    page = http_get(src["url"]).decode("utf-8", "replace")
    slugs = list(dict.fromkeys(re.findall(r'href="(/news/[a-z0-9]+(?:-[a-z0-9]+)+)"', page)))
    out = []
    for slug in slugs:
        url = "https://www.anthropic.com" + slug
        if normalize_url(url) in known:
            continue
        if len(out) >= MAX_PER_SOURCE:
            break
        try:
            art = http_get(url).decode("utf-8", "replace")
        except Exception as exc:  # one bad article shouldn't stop the source
            log(f"    skip {url}: {exc}")
            continue
        title = _meta(art, "og:title") or strip_html((re.search(r"<title>(.*?)</title>", art, re.S) or [None, ""])[1])
        date_s = (_meta(art, "article:published_time")
                  or (re.search(r'"datePublished"\s*:\s*"([^"]+)"', art) or [None, ""])[1]
                  or (re.search(r'<time[^>]+datetime="([^"]+)"', art) or [None, ""])[1])
        main = re.search(r"(?is)<(article|main)[^>]*>(.*?)</\1>", art)
        body = strip_html(main.group(2) if main else _meta(art, "og:description"))
        out.append({
            "title": re.sub(r"\s*[|\-\u2013\u2014]\s*Anthropic\s*$", "", title).strip(),
            "url": url, "source": src["name"],
            "published": parse_iso(date_s) if date_s else None,
            "content": body or _meta(art, "og:description"),
        })
    return out


def collect_candidates(known: set[str]) -> list[dict]:
    cutoff = datetime.now(timezone.utc) - timedelta(days=LOOKBACK_DAYS)
    per_source = []
    for src in SOURCES:
        try:
            entries = fetch_anthropic(src, known) if src["kind"] == "anthropic" else fetch_rss(src)
        except Exception as exc:
            log(f"  ✗ {src['name']}: {exc}")
            continue
        fresh = [e for e in entries
                 if normalize_url(e["url"]) not in known
                 and (e["published"] is None or e["published"] >= cutoff)]
        fresh.sort(key=lambda e: e["published"] or datetime.now(timezone.utc), reverse=True)
        fresh = fresh[:MAX_PER_SOURCE]
        log(f"  ✓ {src['name']}: {len(entries)} entries, {len(fresh)} new")
        per_source.append(fresh)
    # Alternate between sources so the per-run cap doesn't starve the later ones.
    candidates = []
    for i in range(MAX_PER_SOURCE):
        candidates.extend(lst[i] for lst in per_source if i < len(lst))
    return candidates


# ─────────────────────────────────────────────────────────── scoring ──

# System prompt as a cached block: identical on every call, so after the first call of a run
# it is read from the cache (0.1x input price) instead of being billed in full each time.
SYSTEM_BLOCKS = [{"type": "text", "text": SYSTEM_PROMPT, "cache_control": {"type": "ephemeral"}}]
# Scoring needs no extended thinking, and thinking tokens are billed as output. Some models
# (e.g. claude-opus-5-5) reject "disabled"; score() then drops the setting for the rest of the run.
_THINKING = {"thinking": {"type": "disabled"}}
USAGE = {"input": 0, "cache_write": 0, "cache_read": 0, "output": 0, "calls": 0}


def _record_usage(u) -> None:
    USAGE["calls"] += 1
    USAGE["input"] += u.input_tokens or 0
    USAGE["output"] += u.output_tokens or 0
    USAGE["cache_write"] += getattr(u, "cache_creation_input_tokens", 0) or 0
    USAGE["cache_read"] += getattr(u, "cache_read_input_tokens", 0) or 0


def run_cost() -> float:
    u = USAGE
    return (u["input"] + 1.25 * u["cache_write"] + 0.1 * u["cache_read"]) * PRICE_IN / 1e6 \
        + u["output"] * PRICE_OUT / 1e6


def usage_summary() -> str:
    u = USAGE
    return (f"Tokens over {u['calls']} calls: input {u['input']:,}, cache write {u['cache_write']:,}, "
            f"cache read {u['cache_read']:,}, output {u['output']:,}. "
            f"Estimated cost ${run_cost():.4f} (run budget ${RUN_BUDGET_USD:.2f}).")


def score(client, cand: dict) -> Assessment | None:
    """Returns the assessment, or None if the model declined or the output was unusable."""
    global _THINKING
    content = cand["content"][:MAX_CONTENT_CHARS] or "(no summary available; judge from the title and source)"
    published = cand["published"].date().isoformat() if cand["published"] else "unknown"
    request = dict(
        model=MODEL,
        max_tokens=MAX_OUTPUT_TOKENS,
        system=SYSTEM_BLOCKS,
        messages=[{
            "role": "user",
            "content": f"Source: {cand['source']}\nTitle: {cand['title']}\nPublished: {published}\n"
                       f"URL: {cand['url']}\n\nArticle content:\n{content}",
        }],
        output_format=Assessment,
    )
    import anthropic
    try:
        resp = client.messages.parse(**request, **_THINKING)
    except anthropic.BadRequestError as exc:
        if not _THINKING or "thinking" not in str(exc.message).lower():
            raise
        log(f"Model {MODEL!r} does not accept thinking disabled; using its default for this run.")
        _THINKING = {}
        resp = client.messages.parse(**request)
    _record_usage(resp.usage)
    if resp.stop_reason in ("refusal", "max_tokens"):
        log(f"    · {resp.stop_reason}: {cand['title'][:70]}")
        return None
    return resp.parsed_output


# ────────────────────────────────────────────────────────────── main ──

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="fetch and list candidates without calling the API")
    args = ap.parse_args()

    feed = load_json(FEED_PATH, {"items": []})
    items: list[dict] = feed.get("items", [])
    seen: list[str] = load_json(SEEN_PATH, [])
    known = {normalize_url(i["url"]) for i in items} | set(seen)

    log("Fetching sources…")
    candidates = collect_candidates(known)
    log(f"{len(candidates)} new candidates")

    if args.dry_run:
        for c in candidates:
            d = c["published"].date().isoformat() if c["published"] else "????-??-??"
            log(f"  {d}  [{c['source']}]  {c['title'][:90]}")
        return 0
    if not candidates:
        return 0

    import anthropic  # imported here so --dry-run works without the SDK configured

    client = anthropic.Anthropic()
    kept, scored = [], 0
    for cand in candidates[:MAX_SCORED_PER_RUN]:
        if run_cost() >= RUN_BUDGET_USD:
            log(f"Run budget of ${RUN_BUDGET_USD:.2f} reached; stopping. The rest will be scored next run.")
            break
        try:
            a = score(client, cand)
        except (anthropic.AuthenticationError, anthropic.PermissionDeniedError) as exc:
            log(f"Authentication failed. Check the ANTHROPIC_API_KEY secret. ({exc.message})")
            return 1
        except anthropic.NotFoundError as exc:
            log(f"Model {MODEL!r} not found. Set RADAR_MODEL to a current model. ({exc.message})")
            return 1
        except anthropic.RateLimitError:
            log("Rate limited after retries; stopping here, the rest will be scored next run.")
            break
        except anthropic.APIStatusError as exc:
            log(f"    API error {exc.status_code} on {cand['url']}; will retry next run")
            continue
        except anthropic.APIConnectionError:
            log(f"    network error on {cand['url']}; will retry next run")
            continue
        except ValidationError as exc:
            # Also covers refusals and truncated replies: messages.parse() validates the text
            # before returning, so an empty or partial reply raises here rather than in score().
            log(f"    unusable output for {cand['url']}: {exc.errors()[0]['msg']}")
            seen.append(normalize_url(cand["url"]))
            continue

        scored += 1
        seen.append(normalize_url(cand["url"]))
        if a is None:
            continue
        def section(score_, takes_, category, ok):
            sc = max(1, min(10, int(score_)))
            tk = [t.strip() for t in takes_ if t and t.strip()][:2]
            return {"score": sc, "category": category, "takeaways": tk} if ok(sc) and len(tk) == 2 else None

        if not a.about_ai_or_tech or a.political or political_title(cand["title"]):
            why = "not AI/tech" if not a.about_ai_or_tech else "political"
            log(f"    filtered ({why}) | {cand['title'][:60]}")
            continue
        news = section(a.news_score, a.news_takeaways, a.news_category, lambda sc: sc >= MIN_SCORE)
        teams = section(a.team_score, a.team_takeaways, a.team_category,
                        lambda sc: sc >= MIN_SCORE and not a.consumer_hype)
        log(f"    news {a.news_score:>2} {'keep' if news else 'drop'} | teams {a.team_score:>2} "
            f"{'keep' if teams else 'drop'} | {cand['title'][:60]}")
        if not news and not teams:
            continue
        kept.append({
            "id": item_id(cand["url"]),
            "title": cand["title"],
            "url": cand["url"],
            "source": cand["source"],
            "published": (cand["published"] or datetime.now(timezone.utc)).isoformat(timespec="seconds"),
            "news": news,
            "teams": teams,
        })

    # Merge: unique by normalized URL, newest first, capped.
    merged: dict[str, dict] = {}
    for it in kept + items:
        if political_title(it["title"]):   # also cleans out stories published before a rule change
            continue
        merged.setdefault(normalize_url(it["url"]), it)
    new_items = sorted(merged.values(), key=lambda i: i["published"], reverse=True)[:MAX_ITEMS]

    SEEN_PATH.parent.mkdir(parents=True, exist_ok=True)
    SEEN_PATH.write_text(json.dumps(list(dict.fromkeys(seen))[-MAX_SEEN:], indent=0) + "\n", encoding="utf-8")

    if [i["id"] for i in new_items] != [i.get("id") for i in items]:
        FEED_PATH.parent.mkdir(parents=True, exist_ok=True)
        FEED_PATH.write_text(json.dumps({
            "updated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "count": len(new_items),
            "items": new_items,
        }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        log(f"Scored {scored}, kept {len(kept)}. feed.json now has {len(new_items)} items.")
    else:
        log(f"Scored {scored}, kept {len(kept)}. No change to feed.json.")
    log(usage_summary())
    return 0


if __name__ == "__main__":
    sys.exit(main())
