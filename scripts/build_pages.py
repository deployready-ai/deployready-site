#!/usr/bin/env python3
"""Generates the Answers library and answer pages, the Blueprints hub and
blueprint pages, the /ask page, the homepage previews and sitemap.xml.

    python3 scripts/build_pages.py

Content lives in scripts/answers_data.py and scripts/blueprints_data.py. Toolkit details and endpoints
live in assets/js/config.js (bound at runtime via data-cfg),
so changing a price never requires a rebuild.
"""
import html
import json
import random
import re
import shutil
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from blueprints_data import BLUEPRINTS, CATEGORIES, DRAFTS, STAGES, UPDATED  # noqa: E402
import answers_data as A  # noqa: E402
import labs_data as L  # noqa: E402
import starter_kit_data as K  # noqa: E402
import diagrams as DG  # noqa: E402
import refarch_data as RA  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://deployready.ai"
e = html.escape
BY_SLUG = {b["slug"]: b for b in BLUEPRINTS}
NEW_DAYS = 7  # a blueprint shows a "New" badge, and always makes the homepage, for its first week

ROLES = ["Student or learner", "Job seeker or working professional", "Small business owner", "Something else"]

ASK_DELIVERABLES = [
    "Plain-English answers, no jargon",
    "Anonymised: we never publish your name",
    "Free, with no sign-up needed",
    "A personal reply, sent to your email",
]
DISCLAIMER = ("Answers are general information for educational purposes only. They are not professional, "
              "legal, financial, medical or career advice.")


# ─────────────────────────────────────────────────────────────── layout ──

ICONS = """<link rel="icon" href="/favicon.svg" type="image/svg+xml"/>
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png"/>
<link rel="apple-touch-icon" href="/apple-touch-icon.png"/>
<meta name="theme-color" content="#0f1c2e"/>
"""


# Hand-written titles where automatic shortening would lose the meaning (path -> title, max 60 chars).
SEO_TITLES = {
    "/answers/use-ai-for-resume-and-job-search/": "How to Use AI to Find a Job and Tailor Your Resume (2027)",
    "/answers/will-ai-take-my-job/": "Will AI Take My Job? What the 2026 Evidence Shows",
    "/answers/learn-ai-with-no-coding/": "Learn AI With No Coding: Free Courses and a 30-Day Plan",
    "/answers/students-use-ai-without-cheating/": "How Students Can Use AI Without Cheating (2026 Guide)",
    "/answers/is-ai-a-good-career/": "Is AI a Good Career? Roles, Pay and How to Get In (2027)",
    "/answers/ai-for-small-business/": "AI for Small Business: Best Uses, Costs and a 90-Day Plan",
    "/answers/what-to-automate-first-small-business/": "What Should a Small Business Automate With AI First?",
    "/answers/can-i-trust-ai-answers/": "Can You Trust AI Answers? Error Rates and How to Check",
    "/answers/which-ai-assistant-should-i-use/": "ChatGPT vs Claude vs Gemini vs Copilot: 2027 Buyer's Guide",
    "/blueprints/agentic-rag-self-correcting/": "Agentic RAG with Self-Correcting Retrieval | DeployReady",
    "/answers/ai-chatbot-for-small-business/": "AI Chatbot for Small Business: Costs, Risks and Setup",
    "/answers/use-ai-at-work-safely/": "Is It Safe to Use ChatGPT at Work? Rules for Company Data",
    "/ask/": "Ask an AI Expert a Question, Free | DeployReady",
    "/blueprints/": "AI Architecture Blueprints for Production | DeployReady",
    "/thoughts/ai-data-security-protect-company-data/": "AI Data Security: How to Stop Company Data Leaking Into LLMs",
    "/answers/ai-skills-employers-want/": "AI Skills Employers Want in 2027 (and How to Prove Them)",
}


# Search-result descriptions written for Google, where the page's own summary would be cut off.
SEO_DESCS = {
    "/answers/will-ai-take-my-job/": "2026 research finds no clear rise in unemployment among AI-exposed workers, but slower hiring for young people. Check your own risk and what to do now.",
    "/answers/ai-skills-employers-want/": "Employers want people who prompt clearly, check AI output, protect data and redesign workflows. The 8 AI skills by role, and how to prove each.",
    "/answers/use-ai-for-resume-and-job-search/": "Use AI to find the right roles, tailor your resume, align LinkedIn, get past screening and prepare for AI interviews, with prompts and 2026 hiring data.",
    "/answers/use-ai-at-work-safely/": "Personal vs work AI accounts, what you can and can't paste, the real risks with IBM breach data, and a 10-point checklist before using AI at work.",
    "/answers/learn-ai-with-no-coding/": "Free and low-cost AI courses compared, a 30-day beginner plan, five starter projects and the skills to learn first, with no coding needed.",
    "/answers/students-use-ai-without-cheating/": "What's allowed and what's cheating, seven ways to study with AI, how to disclose AI use, and how to protect yourself from AI detector mistakes.",
    "/answers/is-ai-a-good-career/": "Yes, if you like problem-solving and keep learning, though entry level is competitive. AI roles, pay from BLS data, skills and routes in.",
    "/answers/ai-for-small-business/": "Where small businesses use AI, what it costs by function, a 90-day plan, and lessons from Klarna and Air Canada. Based on 2026 survey data.",
    "/answers/what-to-automate-first-small-business/": "Score your tasks to pick your first AI automation, the usual winners, a worked ROI example, a rollout plan, and what never to automate first.",
    "/answers/ai-chatbot-for-small-business/": "When an AI chatbot is worth it, real pricing from Intercom, Zendesk and Tidio, lessons from Klarna and Air Canada, and a safe setup plan.",
    "/answers/which-ai-assistant-should-i-use/": "Prices, models, context windows, blind-test rankings and privacy defaults for ChatGPT, Claude, Gemini and Copilot, checked December 2026, with picks by need.",
    "/answers/can-i-trust-ai-answers/": "How often AI gets things wrong, by task, with 2025–26 research, warning signs, a 2-minute verification routine and prompts that reduce mistakes.",
    "/ask/": "Ask anything about AI and a real expert replies by email in plain English. Careers, studying, tools or your business. Free, no sign-up.",
}


def seo_title(title, limit=60):
    """Keeps titles within what Google shows (~60 chars): drops the suffix, then any subtitle."""
    if len(title) <= limit:
        return title
    main = title.split(" | ")[0]
    short = main.split(": ")[0] if ": " in main else main
    for cand in (f"{main} | DeployReady", f"{short} | DeployReady", main, short):
        if len(cand) <= limit:
            return cand
    return short[:limit - 1].rsplit(" ", 1)[0] + "…"


def clip_desc(text, limit=155):
    """Meta descriptions: whole sentences up to the limit, otherwise cut at a word."""
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    out = ""
    for sent in re.split(r"(?<=[.!?])\s+", text):
        if len(out) + len(sent) + 1 > limit:
            break
        out = f"{out} {sent}".strip()
    return out if len(out) >= 90 else text[:limit - 1].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def head(title, desc, path, schema=None, og_type="website", extra=""):
    title, desc = SEO_TITLES.get(path) or seo_title(title), SEO_DESCS.get(path) or clip_desc(desc)
    ld = f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>\n' if schema else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}"/>
<link rel="canonical" href="{SITE}{path}"/>
<meta property="og:type" content="{og_type}"/>
<meta property="og:url" content="{SITE}{path}"/>
<meta property="og:title" content="{e(title)}"/>
<meta property="og:description" content="{e(desc)}"/>
<meta property="og:image" content="{SITE}/og-image.png"/>
<meta property="og:site_name" content="DeployReady"/>
<meta name="twitter:card" content="summary_large_image"/>
{ICONS}{extra}{ld}<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;500;600;700&family=DM+Sans:wght@300;400;500;600&display=swap" rel="stylesheet"/>
<link rel="stylesheet" href="/assets/css/brand.css"/>
<link rel="stylesheet" href="/assets/css/components.css"/>
<link rel="stylesheet" href="/assets/css/light.css"/>
</head>
<body>
"""


def nav(active=""):
    def li(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<li><a href="{href}"{cur}>{label}</a></li>'
    return f"""<nav>
  <a href="/" class="nav-logo-link" aria-label="DeployReady home">
    <span class="nav-logo"><span style="color:#1c2530;">Deploy</span><span style="color:#b91c1c;">Ready</span></span>
  </a>
  <button class="nav-burger" type="button" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
  <ul class="nav-links">
    {li('/ask/', 'Ask an Expert', 'ask')}
    {li('/answers/', 'Answers', 'answers')}
    {li('/blueprints/', 'AI Blueprints', 'blueprints')}
    {li('/radar/', 'Daily AI News', 'radar')}
    {li('/thoughts/', 'Deep Dives', 'thoughts')}
    {li('/ship-it/', 'AI Strategy Lab', 'shipit')}
    {li('/labs/', 'Learn by Doing', 'labs')}
    {li('/toolkits/', 'Toolkit', 'toolkits')}
    {li('/about/', 'About Us', 'about')}
  </ul>
  <a class="nav-cta" href="/answers/will-ai-take-my-job/#check-your-own-risk-in-5-minutes">Check My Job Risk</a>
</nav>
"""


def footer(scripts=""):
    return f"""<footer>
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <a href="/" class="nav-logo-link"><span class="nav-logo"><span style="color:#1c2530;">Deploy</span><span style="color:#b91c1c;">Ready</span></span></a>
        <p>Plain-English answers about AI, plus production playbooks for teams.</p>
      </div>
      <div><h4>Explore</h4><ul>
        <li><a href="/ask/">Ask an Expert</a></li>
        <li><a href="/labs/">Learn by Doing</a></li>
        <li><a href="/answers/">Answers</a></li>
        <li><a href="/radar/">Daily AI News</a></li>
        <li><a href="/thoughts/">Deep Dives</a></li>
        <li><a href="/blueprints/">AI Blueprints</a></li>
        <li><a href="/ship-it/">AI Strategy Lab</a></li>
        <li><a href="/toolkits/">Toolkit</a></li>
      </ul></div>
      <div><h4>Company</h4><ul>
        <li><a href="/about/">About</a></li>
        <li><a href="mailto:info@deployready.ai">info@deployready.ai</a></li>
      </ul></div>
      <div><h4>Legal</h4><ul>
        <li><a href="/privacy-policy.html">Privacy Policy</a></li>
        <li><a href="/terms-of-service.html">Terms of Service</a></li>
        <li><a href="/cookie-policy.html">Cookie Policy</a></li>
      </ul></div>
    </div>
    <div class="footer-bottom">© 2026 DeployReady. All rights reserved.</div>
  </div>
</footer>
<script src="/assets/js/config.js"></script>
<script src="/assets/js/site.js" defer></script>
{scripts}</body>
</html>
"""


def write(rel, content):
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content, encoding="utf-8")
    print("  wrote", rel)


def cat_slug(cat):
    return re.sub(r"[^a-z]+", "-", cat.lower()).strip("-")


# ─────────────────────────────────────────────────────────── components ──

def badges(b, dark=False):
    cls = " dark" if dark else ""
    cx = "prod" if b["complexity"] == "Production-Grade" else "mid"
    return f'<span class="bp-badge cx-{cx}{cls}">{e(b["complexity"])}</span>'


def hub_card(b):
    search = " ".join([b["title"], b["summary"], b["bottleneck"], b["category"]] + b["tags"]).lower()
    return f"""<article class="bph-card" data-category="{e(b['category'])}" data-search="{e(search)}">
  <div class="bph-top"><span class="bph-cat cat-{cat_slug(b['category'])}">{e(b['category'])}</span>{new_stamp(b.get('published'))}</div>
  <div class="bph-badges">{badges(b)}</div>
  <h2><a href="/blueprints/{b['slug']}/">{e(b['title'])}</a></h2>
  <p>{e(b['summary'])}</p>
  <a class="bph-link" href="/blueprints/{b['slug']}/">View Reference Architecture →</a>
</article>"""


def ask_card(params="", heading="Got a question about AI? Ask our experts."):
    items = "".join(f"<li>{d}</li>" for d in ASK_DELIVERABLES)
    href = "/ask/" + (f"?{params}" if params else "")
    return f"""<div class="ask-card">
  <div class="ask-card-main">
    <span class="ask-badge">Free · Ask DeployReady</span>
    <h2 class="display">{heading}</h2>
    <p>Careers, studying, tools or your business: ask anything about AI. A real person reads your question and replies to you by email, in plain English.</p>
    <ul class="ask-checks">{items}</ul>
  </div>
  <div class="ask-card-price">
    <span class="ask-price-label">Cost</span>
    <strong class="ask-price">Free</strong>
    <a class="ask-btn" href="{href}">Ask your question →</a>
    <span class="ask-fine">No sign-up needed</span>
  </div>
</div>"""


STAGE_ICONS = {"Ingress": "chat", "Guardrails": "shield", "Orchestrator": "route", "Memory / Tools": "database", "Observability": "eye"}


def stage_head(i, stage):
    return f'<div class="arch-stage"><i class="arch-ic">{DG.icon_svg(STAGE_ICONS.get(stage, "dot"), 15)}</i><span>{i:02d}</span>{e(stage)}</div>'


def diagram_image(b):
    """An image in place of the generated architecture diagram, when a blueprint provides one."""
    return image_figure(b["diagram_image"]) if b.get("diagram_image") else ""


def image_figure(im):
    """A diagram supplied as an image. It links to the full-size file so readers on small screens can zoom in."""
    return f"""<figure class="bp-arch-img">
        <a href="{e(im['src'])}" target="_blank" rel="noopener"><img src="{e(im['src'])}" alt="{e(im['alt'])}" width="{im['width']}" height="{im['height']}" loading="lazy" decoding="async"/></a>
        <figcaption>{e(im.get('caption', 'Tap or click the diagram to open it full size.'))}</figcaption>
      </figure>"""


def node_icon(title, sub, stage):
    """An icon for an architecture node: from its title, then its description, then its stage."""
    for text in (title, sub):
        name = DG._icon_for(text)
        if name != "dot":
            return name
    return STAGE_ICONS.get(stage, "dot")


def diagram(b):
    """System architecture in the illustrated style: a request-flow strip, four coloured stage cards whose
    nodes carry icons, and an observability band underneath. All of it is real HTML text."""
    d = b["diagram"]
    cols = ""
    for i, stage in enumerate(STAGES, 1):
        nodes = "".join(
            f'<div class="arch-node"><i class="arch-nic">{DG.icon_svg(node_icon(n, sub, stage), 18)}</i>'
            f'<div><strong>{e(n)}</strong><span>{e(sub)}</span></div></div>' for n, sub in d[stage])
        cols += (f'<div class="arch-col arch-c{i}" role="listitem"><div class="arch-head"><span class="arch-num">{i:02d}</span>'
                 f'{DG.icon_svg(STAGE_ICONS.get(stage, "dot"), 20)}<span>{e(stage)}</span></div>'
                 f'<div class="arch-body">{nodes}</div></div>')
    obs = "".join(f'<span><i>{DG.icon_svg(DG._icon_for(x) if DG._icon_for(x) != "dot" else "chart", 16)}</i>{e(x)}</span>'
                  for x in d["Observability"])
    flow = " → ".join(STAGES + ["Observability"])
    return f"""<figure class="arch arch-ill" aria-label="System architecture: {e(flow)}">
  <div class="arch-flowline"><span class="arch-pill">{DG.icon_svg("gear", 18)}Request flow</span><span class="arch-path">{e(flow)}</span></div>
  <div class="arch-flow" role="list">{cols}</div>
  <div class="arch-obs"><div class="arch-obs-tile">{DG.icon_svg("eye", 22)}<span><b>05</b> Observability<small>Cross-cutting: every stage</small></span></div><div class="arch-obs-items">{obs}</div></div>
</figure>"""


# ──────────────────────────────────────────────────────────────── pages ──

def page_hub():
    pills = '<button class="pill" type="button" aria-pressed="true" data-cat="All">All<span class="count">' + str(len(BLUEPRINTS)) + "</span></button>"
    for c in CATEGORIES:
        n = sum(1 for b in BLUEPRINTS if b["category"] == c)
        pills += f'<button class="pill" type="button" aria-pressed="false" data-cat="{e(c)}">{e(c)}<span class="count">{n}</span></button>'
    cards = "\n".join(hub_card(b) for b in BLUEPRINTS)
    schema = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "AI Architecture Blueprints",
              "url": f"{SITE}/blueprints/",
              "hasPart": [{"@type": "TechArticle", "headline": b["title"], "url": f"{SITE}/blueprints/{b['slug']}/"} for b in BLUEPRINTS]}
    body = f"""<header class="page-hero">
  <div class="container">
    <span class="eyebrow">AI Architecture Blueprints</span>
    <h1>Reference architectures for AI that <em>survives production.</em></h1>
    <p class="lede">Each blueprint covers when to use the pattern (and when something simpler is better), a system diagram, a realistic latency and cost budget, and the failure modes that take it down in production.</p>
  </div>
</header>
{bp_tabs("arch")}
<div class="radar-controls">
  <div class="container">
    <div class="pills" id="bpPills" role="group" aria-label="Filter by category">{pills}</div>
    <label class="search">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#999" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
      <input type="search" id="bpSearch" placeholder="Search titles, tags, bottlenecks…" aria-label="Search blueprints"/>
    </label>
  </div>
</div>

<main class="radar-body">
  <div class="container">
    <div class="bph-grid" id="bpGrid" aria-live="polite">
{cards}
      <div class="empty" id="bpEmpty" hidden><h3>No blueprints match.</h3><p>Try another category or a broader search.</p></div>
    </div>
  </div>
</main>

<section class="ask-section">
  <div class="container">{ask_card("source=blueprints-hub", "Stuck on an architecture decision? Ask us.")}</div>
</section>
"""
    title = "AI Architecture Blueprints: Production Reference Architectures | DeployReady"
    desc = "Production reference architectures for agentic systems, voice AI, recommendations, RAG and AI gateways, with latency and cost budgets and failure modes."
    write("blueprints/index.html", head(title, desc, "/blueprints/", schema) + nav("blueprints") + body
          + footer('<script src="/assets/js/blueprints.js" defer></script>\n'))


def para(text):
    """Blueprint prose: plain text with **bold**, `code` and [links](/on/this/site), paragraphs split on blank lines."""
    out = []
    for p in str(text).strip().split("\n\n"):
        t = e(" ".join(p.split()))
        t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
        t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
        t = re.sub(r"\[([^\]]+)\]\((/[^)\s]*)\)", r'<a href="\2">\1</a>', t)  # [text](/site/path) only
        out.append(f"<p>{t}</p>")
    return "".join(out)


def bp_story(b):
    if not b.get("story"):
        return ""
    st = b["story"]
    return f"""<section class="bp-story" id="story">
      <span class="bp-kicker">{e(st.get("kicker", "A real scenario"))}</span>
      <h2>{e(st["title"])}</h2>
      {para(st["text"])}
    </section>"""


def bp_flow(b):
    if not b.get("flow"):
        return ""
    f = b["flow"]
    return f"""<section class="bp-sec" id="how-it-works">
      <h2>{e(f.get("heading", "How it works, step by step"))}</h2>
      {para(f["intro"]) if f.get("intro") else ""}
      {image_figure(f["image"]) if f.get("image") else DG.figure(f)}
    </section>"""


def guide_blocks(blocks):
    """Blocks for a blueprint's step-by-step guide. Prose goes through para(), so **bold** and `code` work."""
    out = []
    for kind, val in blocks:
        if kind == "p":
            out.append(para(val))
        elif kind == "h3":
            out.append(f"<h4>{e(val)}</h4>")
        elif kind in ("ul", "ol"):
            items = "".join(f"<li>{para(i)[3:-4]}</li>" for i in val)
            out.append(f'<{kind} class="bg-list">{items}</{kind}>')
        elif kind == "table":  # {"head": [...], "rows": [[...]]}
            head = "".join(f'<th scope="col">{e(h)}</th>' for h in val["head"])
            rows = "".join("<tr>" + "".join(
                (f'<th scope="row">{para(c)[3:-4]}</th>' if i == 0 else f"<td>{para(c)[3:-4]}</td>")
                for i, c in enumerate(r)) + "</tr>" for r in val["rows"])
            out.append(f'<div class="table-wrap"><table class="bg-table"><thead><tr>{head}</tr></thead>'
                       f"<tbody>{rows}</tbody></table></div>")
        elif kind == "code":  # (label, source)
            label, src = val
            out.append(f'<figure class="bg-code"><figcaption>{e(label)}</figcaption>'
                       f'<pre class="bp-code"><code>{e(src.strip(chr(10)))}</code></pre></figure>')
        elif kind == "note":
            out.append(f'<div class="bg-note">{para(val)}</div>')
    return "\n".join(out)


def bp_guide(b):
    """A long, numbered build guide with its own contents list (for blueprints that teach a build end to end)."""
    if not b.get("guide"):
        return ""
    g = b["guide"]
    toc, chapters = "", ""
    for i, ch in enumerate(g["chapters"], 1):
        cid = f"step-{i}"
        toc += f'<li><a href="#{cid}">{e(ch["title"])}</a></li>'
        chapters += f"""<section class="bg-ch" id="{cid}">
  <h3><span class="bg-num">{i}</span>{e(ch["title"])}</h3>
  {guide_blocks(ch["blocks"])}
</section>"""
    return f"""<section class="bp-sec bp-guide" id="guide">
      <h2>{e(g.get("heading", "The build, end to end"))}</h2>
      {para(g["intro"]) if g.get("intro") else ""}
      <div class="bg-toc" role="navigation" aria-label="Guide contents"><span>In this guide</span><ol>{toc}</ol></div>
      {chapters}
      <a class="bg-ask" href="/ask/?blueprint={b['slug']}">{g.get("ask", "<strong>Building your own version of this?</strong> Send us your question and one of our experts will reply by email.")} <span>Ask a question →</span></a>
    </section>"""


def bp_problems(b):
    if not b.get("problems"):
        return ""
    pr = b["problems"]
    cards = ""
    for i, item in enumerate(pr["items"], 1):
        fx = "".join(f"<li>{para(x)[3:-4]}</li>" for x in item["fixes"])
        cards += f"""<article class="pf">
  <div class="pf-num">{i}</div>
  <div class="pf-body"><h3>{e(item["title"])}</h3>
    <div class="pf-row pf-see"><span>What you see</span>{para(item["see"])}</div>
    <div class="pf-row pf-why"><span>Why it happens</span>{para(item["why"])}</div>
    <div class="pf-row pf-fix"><span>How we fix it</span><ul>{fx}</ul></div></div>
</article>"""
    dg = pr.get("diagram")
    fig = (image_figure(dg["image"]) if dg.get("image") else DG.figure(dg)) if dg else ""
    return f"""<section class="bp-sec" id="problems">
      <h2>{e(pr.get("heading", "Problems we see in production, and how we fix them"))}</h2>
      {para(pr["intro"]) if pr.get("intro") else ""}
      <div class="pf-list">{cards}</div>
      {fig}
    </section>"""


def bp_build(b):
    if not b.get("build"):
        return ""
    bd = b["build"]
    blocks = ""
    for i, fw in enumerate(bd["options"]):
        code = f'<pre class="bp-code"><code>{e(fw["code"])}</code></pre>' if fw.get("code") else ""
        parts = "".join(f"<li><strong>{e(k)}</strong>: {e(v)}</li>" for k, v in fw.get("parts", []))
        parts = f'<ul class="bb-parts">{parts}</ul>' if parts else ""
        blocks += f"""<details class="bb"{" open" if i == 0 else ""}>
  <summary><span class="bb-name">{e(fw["name"])}</span><span class="bb-fit">{e(fw.get("fit", ""))}</span></summary>
  <div class="bb-body">{para(fw["text"])}{parts}{code}</div>
</details>"""
    note = f'<p class="bp-assume">{e(bd["note"])}</p>' if bd.get("note") else ""
    return f"""<section class="bp-sec" id="build">
      <h2>{e(bd.get("heading", "Build it with…"))}</h2>
      {para(bd["intro"]) if bd.get("intro") else ""}
      <div class="bb-list">{blocks}</div>
      {note}
    </section>"""


def bp_faq(b):
    if not b.get("faq"):
        return ""
    qs = "".join(f'<details class="bp-faq-item"><summary>{e(q)}</summary>{para(a)}</details>' for q, a in b["faq"])
    return f"""<section class="bp-sec" id="faq">
      <h2>Questions people ask</h2>
      <div class="bp-faq">{qs}</div>
    </section>"""


BP_NOTE = ('<p class="bp-versions">Written with AI assistance from public sources and reviewed by the DeployReady team '
           'before publishing. General technical information, not professional advice. Spot an error? Email '
           '<a href="mailto:info@deployready.ai">info@deployready.ai</a>.</p>')


def bp_sources(b):
    if not b.get("sources"):
        return f'<section class="bp-sources" id="sources">{BP_NOTE}</section>'
    li = "".join(f'<li><a href="{e(u)}" rel="noopener" target="_blank">{e(t)}</a></li>' for t, u in b["sources"])
    ver = f'<p class="bp-versions">{e(b["versions"])}</p>' if b.get("versions") else ""
    return f"""<section class="bp-sources" id="sources">
      <h2>Sources and further reading</h2>
      <ul>{li}</ul>
      {ver}
      {BP_NOTE}
    </section>"""


# ──────────────────────────────────────────────────── New in AI, explained ──
# Written by scripts/explainer_writer.py into content/explainers/SLUG.json.

EXPLAINER_DIR = ROOT / "content" / "explainers"
def new_note(x):
    by = ("reviewed before publishing" if x.get("reviewed") else "published automatically")
    return ("Written with AI from the official documentation and other public sources, and " + by + ". We have not "
            "tested this release ourselves. Check the sources before you rely on it.")


def load_explainers():
    items = [json.loads(f.read_text(encoding="utf-8")) for f in sorted(EXPLAINER_DIR.glob("*.json"))]
    pub = sorted((x for x in items if x["status_page"] == "published"), key=lambda x: x["published"], reverse=True)
    return pub, [x for x in items if x["status_page"] == "draft"]


def bp_tabs(active):
    """Switch between the two kinds of Blueprint page. Hidden until there is a published explainer."""
    if not load_explainers()[0]:
        return ""
    def tab(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    return ('<div class="bp-tabs" role="navigation" aria-label="Blueprint sections"><div class="container">'
            + tab("/blueprints/", "Architectures", "arch") + tab("/blueprints/new/", "New in AI, explained", "new")
            + "</div></div>")


def page_new_hub():
    pub = load_explainers()[0]
    cards = "".join(f"""<article class="bph-card">
  <div class="bph-top"><span class="bph-cat">{e(x['vendor'])}</span>{new_stamp(x.get('published'))}</div>
  <h2><a href="/blueprints/new/{x['slug']}/">{e(x['name'])}</a></h2>
  <p>{e(x['one_line'])}</p>
  <p class="nx-meta">{e(x['status'])} · checked {e(x['checked'])}</p>
  <a class="bph-link" href="/blueprints/new/{x['slug']}/">Read the explainer →</a>
</article>""" for x in pub) or '<div class="empty"><h3>The first explainer is on its way.</h3></div>'
    body = f"""<header class="page-hero">
  <div class="container">
    <span class="eyebrow">AI Blueprints</span>
    <h1>New in AI, <em>explained.</em></h1>
    <p class="lede">New tools, frameworks and models in a few minutes each: what they are, what they are good for, when to skip them and how to start.</p>
  </div>
</header>
{bp_tabs("new")}
<main class="radar-body">
  <div class="container">
    <div class="bph-grid">{cards}</div>
  </div>
</main>
"""
    schema = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "New in AI, explained",
              "url": f"{SITE}/blueprints/new/"}
    extra = "" if pub else '<meta name="robots" content="noindex"/>\n'
    write("blueprints/new/index.html", head("New in AI, Explained: Tools and Models | DeployReady",
          "New AI tools, frameworks and models explained: what each is, what it is good for, when to skip it and how to start.",
          "/blueprints/new/", schema, extra=extra) + nav("blueprints") + body + footer())


def page_explainer(x, draft_token=None):
    path = f"/blueprints/new/drafts/{draft_token}/" if draft_token else f"/blueprints/new/{x['slug']}/"
    def ul(items):
        return "<ul>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"
    steps = "".join(f"<li><strong>{e(t)}</strong><p>{e(d)}</p>" + (f'<pre class="bp-code"><code>{e(c)}</code></pre>' if c else "") + "</li>"
                    for t, d, c in x["steps"])
    alts = "".join(f"<li><strong>{e(n)}.</strong> {e(t)}</li>" for n, t in x["alternatives"])
    srcs = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a></li>' for t, u in x["sources"])
    cases = "".join(f'''<article class="nx-case"><h3>{e(c['title'])}</h3>
      <dl><dt>Example</dt><dd>{e(c['example'])}</dd><dt>How it helps</dt><dd>{e(c['solution'])}</dd><dt>Still on you</dt><dd>{e(c['your_part'])}</dd></dl></article>'''
                    for c in x["challenges"])
    walks = "".join(f'''<article class="nx-case"><h3>“{e(w['question'])}”</h3><ol>{"".join(f"<li>{e(t)}</li>" for t in w["steps"])}</ol>
      <p><strong>Result:</strong> {e(w['outcome'])}</p></article>''' for w in x["walkthroughs"])
    if walks:
        walks = f'<section class="bp-sec"><h2>Worked examples</h2><p>From the maker’s own documentation; we have not reproduced them.</p>{walks}</section>'
    related = next((b for b in BLUEPRINTS if b["slug"] == x.get("blueprint_slug")), None)
    rel = f' <a href="/blueprints/{related["slug"]}/">See the Blueprint: {e(related["title"])} →</a>' if related else ""
    banner = ('<div class="bp-draft-banner">Draft for review. Not published, not linked from the site, '
              'and hidden from search engines.</div>\n') if draft_token else ""
    body = banner + f"""<header class="page-hero bp-hero">
  <div class="container">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/blueprints/">Blueprints</a><span>/</span><a href="/blueprints/new/">New in AI</a></nav>
    <h1>{e(x['name'])}</h1>
    <p class="lede">{e(x['one_line'])}</p>
    <ul class="nx-facts"><li><span>By</span>{e(x['vendor'])}</li><li><span>Status</span>{e(x['status'])}</li><li><span>Licence</span>{e(x['licence'])}</li><li><span>Checked on</span>{e(x['checked'])}</li></ul>
    <p class="nx-meta">{e(x['status_note'])}</p>
  </div>
</header>
<main class="bp-detail nx">
  <div class="container">
    <section class="bp-sec"><h2>The problem it solves</h2><p>{e(x['problem'])}</p>{cases}</section>
    {walks}
    <section class="bp-sec nx-two"><div><h2>Use it when</h2>{ul(x['use_when'])}</div><div><h2>Skip it when</h2>{ul(x['skip_when'])}</div></section>
    <section class="bp-sec"><h2>How to start</h2><ol class="nx-steps">{steps}</ol></section>
    <section class="bp-sec"><h2>Where it fits</h2><p>{e(x['fits'])}{rel}</p></section>
    <section class="bp-sec nx-two"><div><h2>Alternatives</h2><ul>{alts}</ul></div><div><h2>Known limits</h2>{ul(x['limits'])}</div></section>
    <section class="bp-sources"><h2>Sources</h2><ul>{srcs}</ul><p class="bp-versions">{e(new_note(x))}</p></section>
  </div>
</main>
"""
    schema = {"@context": "https://schema.org", "@type": "TechArticle", "headline": x["name"], "description": x["one_line"],
              "publisher": {"@type": "Organization", "name": "DeployReady"}, "mainEntityOfPage": SITE + path}
    extra = '<meta name="robots" content="noindex, nofollow"/>\n' if draft_token else ""
    write(path.lstrip("/") + "index.html",
          head(x["seo_title"], x["seo_desc"], path, schema, "article", extra) + nav("blueprints") + body + footer())


def page_explainers():
    shutil.rmtree(ROOT / "blueprints" / "new", ignore_errors=True)  # so discarded drafts disappear
    pub, drafts = load_explainers()
    page_new_hub()
    for x in pub:
        page_explainer(x)
    for x in drafts:
        page_explainer(x, x["draft_token"])


def page_detail(b, draft_token=None):
    path = f"/blueprints/drafts/{draft_token}/" if draft_token else f"/blueprints/{b['slug']}/"
    # Each metric is [label, value] or [label, value, one line saying what it means].
    metrics = "".join(f'<div class="bp-metric"><span>{e(k)}</span><strong>{e(v)}</strong>'
                      + "".join(f"<p>{e(n)}</p>" for n in note) + "</div>" for k, v, *note in b["metrics"])
    rows = "".join(f'<tr><td><span class="yes">✓</span>{e(u)}</td><td><span class="no">✕</span>{e(a)}</td></tr>'
                   for u, a in zip(b["use"], b["avoid"]))
    budget = "".join(f'<tr><td>{e(c)}</td><td class="num">{e(l)}</td><td class="num">{e(cost)}</td><td class="note">{e(n)}</td></tr>'
                     for c, l, cost, n in b["budget"])
    lat_total, cost_total = b["budget_total"]
    fails = ""
    for i, (t, symptom, fixes) in enumerate(b.get("failures", []), 1):
        fx = "".join(f"<li>{e(f)}</li>" for f in fixes)
        fails += f"""<article class="fm">
  <div class="fm-num">{i}</div>
  <div><h3>{e(t)}</h3>
    <p class="fm-sym"><span>Symptom</span>{e(symptom)}</p>
    <div class="fm-fix"><span>Mitigation</span><ul>{fx}</ul></div></div>
</article>"""
    others = [x for x in BLUEPRINTS if x["slug"] != b["slug"]]
    related = sorted(others, key=lambda x: (x["category"] != b["category"]))[:3]
    related_html = "\n".join(hub_card(x) for x in related)
    schema = {"@context": "https://schema.org", "@type": "TechArticle", "headline": b["title"],
              "description": b["summary"], "about": b["category"], "keywords": ", ".join(b["tags"]),
              "author": {"@type": "Organization", "name": "DeployReady"},
              "publisher": {"@type": "Organization", "name": "DeployReady"}, "mainEntityOfPage": SITE + path}

    banner = ('<div class="bp-draft-banner">Draft for review. Not published, not linked from the site, '
              'and hidden from search engines.</div>\n') if draft_token else ""
    body = banner + f"""<header class="page-hero bp-hero">
  <div class="container">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/blueprints/">Blueprints</a><span>/</span><span>{e(b['category'])}</span></nav>
    <div class="bp-hero-tags"><span class="bph-cat cat-{cat_slug(b['category'])} on-dark">{e(b['category'])}</span>{badges(b, dark=True)}{new_stamp(b.get('published'))}<span class="bp-updated">Updated {e(b.get('updated', UPDATED))}</span></div>
    <h1>{e(b['title'])}</h1>
    <p class="lede">{e(b['summary'])}</p>
    <div class="bp-metrics-head"><h2>At a glance: planning targets</h2>
      <p>Estimates for the production design on this page, not measured results. <a href="#budget">See the latency and cost budget</a>.</p></div>
    <div class="bp-metrics">{metrics}</div>
  </div>
</header>

<main class="bp-detail">
  <div class="container">
    {bp_story(b)}
    <div class="bp-bottleneck"><span>The bottleneck</span><p>{e(b['bottleneck'])}</p></div>
    {bp_flow(b)}

    <section class="bp-sec" id="fit">
      <h2>When to use vs. when to avoid</h2>
      <p class="bp-sub">If the right column describes you, a simpler deterministic workflow will usually ship faster and fail less.</p>
      <div class="table-wrap"><table class="fit-table">
        <thead><tr><th scope="col">Use it when</th><th scope="col">Avoid it when</th></tr></thead>
        <tbody>{rows}</tbody>
      </table></div>
    </section>

    <section class="bp-sec" id="architecture">
      <h2>System architecture</h2>
      {diagram_image(b) or diagram(b)}
    </section>
    {bp_guide(b)}

    <section class="bp-sec" id="budget">
      <h2>Latency &amp; cost budget</h2>
      <p class="bp-sub">Planning estimates for a typical enterprise deployment. Validate against your own traffic before committing to an SLA.</p>
      <div class="table-wrap"><table class="budget-table">
        <thead><tr><th scope="col">Component</th><th scope="col" class="num">Latency</th><th scope="col" class="num">Cost</th><th scope="col">Notes</th></tr></thead>
        <tbody>{budget}</tbody>
        <tfoot><tr><th scope="row">Total target</th><td class="num">{e(lat_total)}</td><td class="num" colspan="2">{e(cost_total)}</td></tr></tfoot>
      </table></div>
      <p class="bp-assume">Model costs assume mid-tier hosted models at roughly $2 input / $10 output per million tokens. Frontier models typically cost 2–5× more; small models, less.</p>
    </section>

    {bp_problems(b) or f'''<section class="bp-sec" id="failures">
      <h2>Top 3 production failure modes</h2>
      <div class="fm-list">{fails}</div>
    </section>'''}
    {bp_build(b)}
    {bp_faq(b)}
    {bp_sources(b)}

    <aside class="bp-convert" aria-label="Go further">
      <a class="bp-convert-card" data-cfg-href="starterKit.url" href="/toolkits/#waitlist">
        <span class="bp-convert-label">Self-serve · Coming soon</span>
        <h3><span data-cfg="starterKit.name">DeployReady AI Toolkit</span> · <span data-cfg="starterKit.price">Coming soon</span></h3>
        <p>Governance templates, a vendor evaluation matrix, an ROI calculator and reference diagrams to take this pattern through review.</p>
        <span class="bp-convert-cta">Join the launch list →</span>
      </a>
      <a class="bp-convert-card alt" href="/ask/?blueprint={b['slug']}">
        <span class="bp-convert-label">Free · Weekly Brief</span>
        <h3>Ask DeployReady</h3>
        <p>Stuck on your version of this architecture? Send your question and one of our experts will reply to you by email.</p>
        <span class="bp-convert-cta">Ask a question →</span>
      </a>
    </aside>
  </div>
</main>

<section class="bp-related">
  <div class="container">
    <h2>Related blueprints</h2>
    <div class="bph-grid">{related_html}</div>
  </div>
</section>
"""
    title = b.get("seo_title") or f"{b['title']}: Reference Architecture | DeployReady"
    desc = b.get("seo_desc") or b["summary"][:155].rsplit(" ", 1)[0] + "…"
    extra = '<meta name="robots" content="noindex, nofollow"/>\n' if draft_token else ""
    out = f"blueprints/drafts/{draft_token}/index.html" if draft_token else f"blueprints/{b['slug']}/index.html"
    write(out, head(title, desc, path, schema, "article", extra) + nav("blueprints") + body + footer())


def page_ask():
    roles = '<option value="">Prefer not to say</option>' + "".join(f"<option>{e(o)}</option>" for o in ROLES)
    checks = "".join(f"<li>{d}</li>" for d in ASK_DELIVERABLES)
    popular = "".join(f'<li><a href="/answers/{x}/">{e(ANS[x]["q"])}</a></li>' for x in A.HOME_FEATURED[:4])
    titles = {b["slug"]: b["title"] for b in BLUEPRINTS}
    schema = {"@context": "https://schema.org", "@type": "WebPage", "name": "Ask DeployReady a question about AI",
              "url": f"{SITE}/ask/", "publisher": {"@type": "Organization", "name": "DeployReady"}}
    body = f"""<header class="page-hero ask-hero">
  <div class="container">
    <span class="ask-badge">Free questions · Paid 1-to-1 sessions</span>
    <h1>Got a question about AI? <em>Ask our experts.</em></h1>
    <p class="lede">Careers, studying, tools or your business: ask anything about AI. Real people who work with AI every day, not a chatbot, read your question and reply to you by email in plain English.</p>
  </div>
</header>

<section class="ask-tiers" aria-label="Ways to get help">
  <div class="container">
    <div class="tier-grid">
      <div class="tier">
        <span class="tier-tag">Free</span>
        <h2>Ask a question</h2>
        <p>Send us your question and a real person replies by email, in plain English.</p>
        <ul class="ask-checks light"><li>Careers, studying, tools or your business</li><li>A written reply to your email</li><li>No sign-up, no payment</li></ul>
        <a class="btn-outline tier-btn" href="#ask">Ask your question</a>
      </div>
      <div class="tier tier-premium">
        <span class="tier-tag">Premium · 1-to-1</span>
        <h2>Book a session with an expert</h2>
        <p>Talk your situation through on a video call and leave with a clear plan. A small fee, quoted for your case before you commit.</p>
        <ul class="ask-checks light"><li>A video call at a time that suits you, in India or abroad</li><li>Focused on you: a career move, a learning plan or AI in your business</li><li>Price agreed up front, paid only when you book</li></ul>
        <a class="btn-primary tier-btn" href="#session">Request a session</a>
      </div>
    </div>
  </div>
</section>

<main class="ask-body" id="ask">
  <div class="container">
    <div class="ask-context" id="askContext" hidden></div>
    <div class="ask-grid">
      <aside class="ask-offer">
        <div class="ask-offer-price"><strong>Free</strong><span>no sign-up needed</span></div>
        <h2>What to expect</h2>
        <ul class="ask-checks light">{checks}</ul>
        <h3>How it works</h3>
        <ol class="ask-steps">
          <li><strong>Ask your question.</strong> One or two sentences is enough.</li>
          <li><strong>An expert reads it.</strong> A real person, not a chatbot, writes your answer.</li>
          <li><strong>Get your reply by email.</strong> Questions that could help others may also appear, anonymised, in the Answers library and the Weekly Brief.</li>
        </ol>
        <h3>People also read</h3>
        <ul class="ask-popular">{popular}</ul>
      </aside>

      <form class="ask-form" id="askForm" novalidate>
        <h2>Ask your question</h2>
        <label class="hp" aria-hidden="true">Leave empty<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off"/></label>
        <input type="hidden" name="blueprint"/><input type="hidden" name="source"/>
        <label>Your question about AI
          <textarea name="question" rows="5" required placeholder="e.g. I'm a marketing manager. Which AI skills should I learn first?"></textarea>
          <span class="word-count" id="wordCount" aria-live="polite">0 / 300 words</span></label>
        <label>I'm a… <span class="opt">(optional)</span>
          <select name="role">{roles}</select></label>
        <label>Email
          <input type="email" name="email" autocomplete="email" placeholder="you@email.com" required/>
          <span class="field-hint">We'll send our reply here. We never publish or share your email.</span></label>
        <label class="ask-optin"><input type="checkbox" name="subscribe"/> <span>Also send me the free Weekly Brief: one plain-English AI email a week. Unsubscribe anytime.</span></label>
        <button class="btn-primary ask-submit" type="submit">Send my question</button>
        <p class="ask-msg" id="askMsg" role="status"></p>
        <p class="ask-disclaimer">{e(DISCLAIMER)}</p>
        <p class="ask-privacy">By sending, you agree we may publish an anonymised version of your question and our answer. We never publish your name or email. Please don't include passwords or sensitive personal details.</p>
      </form>

      <div class="ask-done" id="askDone" hidden>
        <h2>Question received.</h2>
        <p id="askDoneText"></p>
        <div class="ask-done-brief" id="askDoneBrief">
          <h3>While you wait: get the Weekly AI Brief</h3>
          <p>One email a week: the AI changes that matter to you, explained in five minutes. Free, unsubscribe anytime.</p>
          <button type="button" class="btn-primary" id="askDoneSub">Yes, send it to me</button>
          <p class="ask-msg" id="askDoneSubMsg" role="status"></p>
        </div>
        <p><a href="/answers/">Browse the Answers library →</a> · <a href="/labs/">Learn by doing in a hands-on lab →</a></p>
      </div>
    </div>
  </div>
</main>

<section class="session" id="session">
  <div class="container session-grid">
    <div class="session-info">
      <span class="tier-tag">Premium · 1-to-1</span>
      <h2>Request a 1-to-1 session</h2>
      <p>Tell us what you'd like help with. We'll reply by email with what we suggest, how long the call should be and the price for your case. If you're happy, you pick a time and pay when you book. Nothing is charged before that.</p>
      <h3>How it works</h3>
      <ol class="ask-steps">
        <li><strong>Tell us your situation.</strong> A few lines is enough.</li>
        <li><strong>Get a quote by email.</strong> Suggested length, price and what we'll cover.</li>
        <li><strong>Book and pay.</strong> Pick a time that suits you; payment is taken securely when you book.</li>
        <li><strong>Talk it through.</strong> A video call with one of our experts.</li>
      </ol>
      <p class="session-fine">Sessions are general guidance, not legal, financial, medical or formal career advice.</p>
    </div>

    <form class="ask-form session-form" id="sessionForm" novalidate>
      <h2>Your request</h2>
      <label class="hp" aria-hidden="true">Leave empty<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off"/></label>
      <label>What would you like help with?
        <textarea name="need" rows="5" required maxlength="3000" placeholder="e.g. I'm a finance analyst with 6 years' experience. I want to move into an AI role and don't know where to start."></textarea></label>
      <label>I'm a… <span class="opt">(optional)</span>
        <select name="role">{roles}</select></label>
      <label>How long do you think you need?
        <select name="duration"><option>Not sure, please suggest</option><option>About 30 minutes</option><option>About 60 minutes</option></select></label>
      <div class="session-two">
        <label>Name
          <input type="text" name="name" autocomplete="name" required maxlength="120"/></label>
        <label>Email
          <input type="email" name="email" autocomplete="email" required placeholder="you@email.com"/></label>
      </div>
      <label>Country or time zone <span class="opt">(optional)</span>
        <input type="text" name="timezone" maxlength="80" placeholder="e.g. India (IST)"/></label>
      <button class="btn-primary ask-submit" type="submit">Request my quote</button>
      <p class="ask-msg" id="sessionMsg" role="status"></p>
      <p class="ask-privacy">We use these details only to reply about your session. We never publish or share them.</p>
    </form>
    <div class="ask-done" id="sessionDone" hidden>
      <h2>Request received.</h2>
      <p id="sessionDoneText"></p>
    </div>
  </div>
</section>

<section class="tk-faq">
  <div class="container">
    <h2>Questions</h2>
    <dl>
      <dt>Is asking a question really free?</dt>
      <dd>Yes. There's no payment and no sign-up. We reply to you by email, and when a question could help others too, we may also publish the answer, anonymised. Only 1-to-1 sessions are paid.</dd>
      <dt>What can I ask?</dt>
      <dd>Anything about AI: careers and skills, studying, choosing tools, using AI in your business, safety and privacy. We can't give personal medical, legal or financial advice.</dd>
      <dt>Will every question be answered?</dt>
      <dd>Yes. A real person reads every question and replies to the email you give us. If a question is outside what we can help with, such as personal medical, legal or financial advice, we'll tell you and point you somewhere better.</dd>
      <dt>What does a 1-to-1 session cost?</dt>
      <dd>It depends on what you need, so we quote each case. Tell us your situation and we'll email you a price and suggested length before you commit. You pay only when you book a time.</dd>
      <dt>Will my name be published?</dt>
      <dd>No. We remove names and anything identifying before publishing. We use your email only to reply to you, and to send the Weekly Brief if you ask for it. We never publish or share it.</dd>
    </dl>
  </div>
</section>
"""
    scripts = (f"<script>window.DR_BLUEPRINT_TITLES={json.dumps(titles, ensure_ascii=False)};</script>\n"
               '<script src="/assets/js/ask.js" defer></script>\n'
               '<script src="/assets/js/session.js" defer></script>\n')
    title = "Ask a Question About AI: Free, Plain-English Answers | DeployReady"
    desc = "Ask anything about AI: careers, skills, studying, tools or your small business. A real person replies to you by email in plain English, free and with no sign-up."
    write("ask/index.html", head(title, desc, "/ask/", schema) + nav("ask") + body + footer(scripts))


# ─────────────────────────────────────────────────────────────── labs ──

def lab_flow(l, cls="lab-flow"):
    if not l.get("flow"):
        return ""
    f = l["flow"]
    items = "".join(f'<b><span>{e(x)}</span><i aria-hidden="true">→</i></b>' for x in f[:-1]) + f'<b><span class="lf-end">{e(f[-1])}</span></b>'
    return f'<div class="{cls}" aria-label="What you build: {e(" then ".join(l["flow"]))}">{items}</div>'


def lab_poster(l, n):
    steps = "".join(f"<li>{e(x)}</li>" for x in l["steps"])
    skills = "".join(f"<span>{e(x)}</span>" for x in l["skills"])
    return f"""      <article class="lab-card lab-poster" id="lab-{l['slug']}" data-aud="{e(l['audience'])}">
        <div class="lp-main">
          <div class="lp-top"><span class="lp-num">Lab {n:02d}</span><span class="lab-aud">{e(l['audience'])}</span><span class="lab-status lab-ready">Sandbox ready</span></div>
          <h3>{e(l['title'])}</h3>
          <p class="lp-sum">{e(l['summary'])}</p>
          <p class="lp-label">What you'll build</p>
          {lab_flow(l)}
          <p class="lp-used"><strong>Used in the real world:</strong> {e(l['used_in'])}</p>
        </div>
        <div class="lp-side">
          <p class="lp-label">In this lab you will</p>
          <ol class="lp-steps">{steps}</ol>
          <p class="lp-label">Skills for your CV</p>
          <div class="lp-skills">{skills}</div>
          <p class="lab-leave"><strong>You leave with:</strong> {e(l['leave'])}</p>
          <div class="lp-foot">
            <div class="lab-meta"><span>{e(l['level'])}</span><span>Live, small group</span></div>
            <a class="lab-btn" href="#reserve" data-lab="{e(l['slug'])}">Reserve a spot</a>
          </div>
        </div>
      </article>
"""


LAB_ICONS = {
    "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
    "research": '<circle cx="10" cy="10" r="6"/><path d="m14.5 14.5 5.5 5.5"/><path d="M7.5 10h5M10 7.5v5"/>',
    "data": '<rect x="3" y="4" width="18" height="16"/><path d="M3 9h18M9 9v11"/><path d="m13 15 2 2 4-4"/>',
    "shop": '<path d="M4 9h16l-1 11H5z"/><path d="M8 9V6a4 4 0 0 1 8 0v3"/>',
    "finance": '<path d="m3 17 5-5 4 4 8-8"/><path d="M15 8h5v5"/>',
    "code": '<path d="m8 7-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
    "book": '<path d="M4 4h6a2 2 0 0 1 2 2v14a2 2 0 0 0-2-2H4zM20 4h-6a2 2 0 0 0-2 2v14a2 2 0 0 1 2-2h6z"/>',
    "list": '<path d="M10 6h10M10 12h10M10 18h10"/><path d="m3 6 1.5 1.5L7 5M3 12l1.5 1.5L7 11M3 18l1.5 1.5L7 17"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
}


def lab_icon(l):
    return (f'<svg class="lt-icon" width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{LAB_ICONS[l["icon"]]}</svg>')


def lab_tile(l, href=None):
    """One lab as a box: coloured icon panel on the left, details on the right. Shown two per row on the
    homepage and on /labs/. On /labs/ it opens the lab's details; on the homepage it links there."""
    ready = l["status"] == "ready"
    link = href or f"#lab-{l['slug']}"
    badge = "Sandbox ready" if ready else "Coming soon"
    return f"""      <a class="lab-box" href="{link}" data-open="{e(l['slug'])}" data-aud="{e(l['audience'])}">
        <span class="lb-side lt-{l['theme']}">{lab_icon(l)}</span>
        <span class="lb-body">
          <span class="lb-tags"><span class="lab-aud">{e(l['audience'])}</span><span class="lab-status {'lab-ready' if ready else 'lab-coming'}">{badge}</span></span>
          <strong class="lb-title">{e(l['title'])}</strong>
          <span class="lb-tag">{e(l['tagline'])}</span>
          <span class="lb-foot"><span>{e(l['level'])}</span><em>View lab →</em></span>
        </span>
      </a>
"""


def lab_detail(l):
    """Full details, shown in a pop-up when a tile or row is opened."""
    if l["status"] == "ready":
        n = ready_labs().index(l) + 1
        return lab_poster(l, n)
    return f"""      <article class="lab-card lab-poster lab-poster-soon" data-aud="{e(l['audience'])}">
        <div class="lp-main">
          <div class="lp-top"><span class="lab-aud">{e(l['audience'])}</span><span class="lab-status lab-coming">Coming soon</span></div>
          <h3>{e(l['title'])}</h3>
          <p class="lp-sum">{e(l['summary'])}</p>
        </div>
        <div class="lp-side">
          <p class="lab-leave"><strong>You'll leave with:</strong> {e(l['leave'])}</p>
          <p class="lp-sum">This lab is being prepared. Reserve now to get first place and an early-access price.</p>
          <div class="lp-foot">
            <div class="lab-meta"><span>{e(l['level'])}</span></div>
            <a class="lab-btn" href="#reserve" data-lab="{e(l['slug'])}">Get first place</a>
          </div>
        </div>
      </article>
"""


def lab_row(l):
    ready = l["status"] == "ready"
    return f"""      <div class="lab-row" data-aud="{e(l['audience'])}">
        <span class="lr-icon lt-{l['theme']}">{lab_icon(l)}</span>
        <div class="lr-text"><strong>{e(l['title'])}</strong><span>{e(l['audience'])} · {e(l['level'])}</span></div>
        <span class="lab-status {'lab-ready' if ready else 'lab-coming'}">{'Sandbox ready' if ready else 'Coming soon'}</span>
        <a class="lr-btn" href="#lab-{l['slug']}" data-open="{e(l['slug'])}">Details</a>
      </div>
"""


def ready_labs():
    """Sandbox-ready labs, numbered in tile order (Lab 01 is the first tile)."""
    return sorted((l for l in L.LABS if l["status"] == "ready"), key=lambda l: l.get("tile") or 99)


def featured_labs():
    return sorted((l for l in L.LABS if l.get("tile")), key=lambda l: l["tile"])


def home_labs():
    """A slim one-line Learn by Doing banner on the homepage (the full catalogue is on /labs/)."""
    n_ready = sum(l["status"] == "ready" for l in L.LABS)
    return f"""  <div class="container">
    <a class="labs-band" href="/labs/">
      <span class="labs-band-pill">New · Learn by Doing</span>
      <span class="labs-band-text"><strong>Learn AI by building a real project</strong>, step by step, with an expert guiding you. {n_ready} labs ready now.</span>
      <span class="labs-band-go">Explore labs →</span>
    </a>
  </div>"""


def page_labs():
    roles = '<option value="">Prefer not to say</option>' + "".join(f"<option>{e(o)}</option>" for o in ROLES)
    filt = '<button type="button" class="lab-filter is-on" data-aud="">All</button>' + "".join(
        f'<button type="button" class="lab-filter" data-aud="{e(a)}">{e(a)}</button>' for a in L.AUDIENCES)
    ready = ready_labs()
    coming = [l for l in L.LABS if l["status"] != "ready"]
    tiles = "".join(lab_tile(l) for l in featured_labs())
    rows = "".join(lab_row(l) for l in ready + coming)
    details = "".join(f'<template id="tpl-{l["slug"]}">\n{lab_detail(l)}</template>\n' for l in L.LABS)
    opt = lambda ls: "".join(f'<option value="{e(l["slug"])}">{e(l["title"])}</option>' for l in ls)
    options = f'<optgroup label="Build labs: sandbox ready">{opt(ready)}</optgroup><optgroup label="No-code labs: coming soon">{opt(coming)}</optgroup>'
    schema = {"@context": "https://schema.org", "@type": "WebPage", "name": "Learn by Doing: hands-on AI labs from DeployReady",
              "url": f"{SITE}/labs/", "publisher": {"@type": "Organization", "name": "DeployReady"}}
    body = f"""<header class="labs-hero2">
  <div class="container">
    <span class="labs-pill"><i></i>Learn by Doing · Early access</span>
    <h1>Learn AI by building <em>a real project.</em></h1>
    <p class="lede">Hands-on labs for students, professionals and small business owners. Pick a lab, build it yourself in a ready-made workspace with an expert guiding you, and keep what you make.</p>
    <ul class="labs-hero-stats">
      <li><strong>Hands-on</strong><span>you build it yourself</span></li>
      <li><strong>0 installs</strong><span>opens in your browser</span></li>
      <li><strong>Live expert</strong><span>small groups</span></li>
      <li><strong>Yours to keep</strong><span>for your CV or business</span></li>
    </ul>
  </div>
</header>

<main class="labs-body" id="catalogue">
  <div class="container">
    <div class="labs-sec-head">
      <div><span class="labs-kicker">Most popular</span><h2>Pick a lab and start building</h2></div>
      <a class="labs-browse-link" href="#browse" data-browse>Browse all {len(L.LABS)} labs →</a>
    </div>
    <div class="lab-boxes">
{tiles}    </div>
    <div class="labs-browse-cta">
      <button type="button" class="btn-outline" data-browse aria-controls="browse" aria-expanded="false">Browse all {len(L.LABS)} labs</button>
      <a class="labs-request-link" href="#request" data-lab="other">Can't see what you need? Ask for a lab →</a>
    </div>

    <section class="labs-browse" id="browse" hidden aria-labelledby="browseTitle">
      <div class="labs-cat-head">
        <h2 id="browseTitle">All labs</h2>
        <div class="lab-filters" role="group" aria-label="Show labs for">{filt}</div>
      </div>
      <div class="lab-rows">
{rows}      </div>
    </section>
  </div>
</main>

<section class="labs-how" aria-labelledby="howTitle">
  <div class="container">
    <h2 id="howTitle">How a lab works</h2>
    <ol class="labs-how-grid">
      <li><span>1</span><strong>Pick a lab, or ask for one</strong><p>Choose a lab above, or tell us what you want to learn and we'll build a lab around it.</p></li>
      <li><span>2</span><strong>Get your personal lab</strong><p>Once you sign up, we set up your own lab and email you access. It opens in the browser, ready to run, with nothing to install.</p></li>
      <li><span>3</span><strong>Build it, keep it</strong><p>You build, change and test it yourself with an expert on hand, and keep the working project plus a one-page summary.</p></li>
    </ol>
  </div>
</section>

<dialog class="lab-dialog" id="labDialog" aria-label="Lab details">
  <button type="button" class="lab-dialog-close" aria-label="Close">×</button>
  <div class="lab-dialog-body" id="labDialogBody"></div>
</dialog>
{details}
<section class="session labs-form-sec" id="reserve">
  <span class="anchor" id="request"></span>
  <div class="container session-grid">
    <div class="session-info">
      <span class="tier-tag">Early access</span>
      <h2>Reserve a spot, or ask for a lab</h2>
      <p>Labs run live online in small groups. Reserve a spot and we'll email you the next date and the price. When you confirm, we set up your personal lab and send you access. Nothing is charged now.</p>
      <h3>What you get</h3>
      <ul class="ask-checks light">
        <li>A live, small-group lab online, guided by an expert</li>
        <li>Your own browser workspace: nothing to install</li>
        <li>The working project to keep, and a one-page summary</li>
        <li>A small, fixed price, confirmed by email before you pay</li>
      </ul>
      <p class="session-fine">Prefer to learn one-to-one, or need it for your team? Say so in the form and we'll suggest options.</p>
    </div>

    <form class="ask-form session-form" id="labForm" novalidate>
      <h2>Your place</h2>
      <label class="hp" aria-hidden="true">Leave empty<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off"/></label>
      <label>Which lab?
        <select name="lab" required><option value="">Choose a lab…</option>{options}<option value="other">Something else: I'll describe it below</option></select></label>
      <label id="labGoalLabel">What do you want to be able to do? <span class="opt" id="labGoalOpt">(optional)</span>
        <textarea name="goal" rows="4" maxlength="3000" placeholder="e.g. I want to use AI to prepare client reports faster in my accounting job."></textarea></label>
      <label>I'm a… <span class="opt">(optional)</span>
        <select name="role">{roles}</select></label>
      <div class="session-two">
        <label>Name
          <input type="text" name="name" autocomplete="name" required maxlength="120"/></label>
        <label>Email
          <input type="email" name="email" autocomplete="email" required placeholder="you@email.com"/></label>
      </div>
      <label>Country or time zone <span class="opt">(optional)</span>
        <input type="text" name="timezone" maxlength="80" placeholder="e.g. India (IST)"/></label>
      <button class="btn-primary ask-submit" type="submit">Reserve my spot</button>
      <p class="ask-msg" id="labMsg" role="status"></p>
      <p class="ask-privacy">We use these details only to contact you about labs. We never publish or share them.</p>
    </form>
    <div class="ask-done" id="labDone" hidden>
      <h2>You're on the list.</h2>
      <p id="labDoneText"></p>
    </div>
  </div>
</section>

<section class="tk-faq">
  <div class="container">
    <h2>Questions</h2>
    <dl>
      <dt>Is this a course?</dt>
      <dd>No. Each lab is a short, focused, hands-on session built around one clear result. How long it takes depends on your experience, and we'll agree the timing with you before you start. Take one lab, or several in any order.</dd>
      <dt>Do I need to know how to code?</dt>
      <dd>For the build labs, some Python helps, and each lab shows its level. Beginners are welcome on the labs marked "Beginner Python is enough". The no-code labs, coming soon, need no coding at all.</dd>
      <dt>What do I need?</dt>
      <dd>A laptop, a modern browser and a free GitHub account. Your workspace opens in the browser with the project ready to run, so there's nothing to install.</dd>
      <dt>Do I need to pay for an AI tool or API key?</dt>
      <dd>No. Every build lab runs in a built-in practice mode, so it works without any paid AI account. If you have your own API key, you can plug it in to see live AI answers.</dd>
      <dt>How much does a lab cost?</dt>
      <dd>A small, fixed price per lab. We confirm it by email with the date before you commit, and you pay only when you confirm your place.</dd>
      <dt>Who teaches the labs?</dt>
      <dd>The same people who answer your questions: former consultants from leading global consulting firms and practitioners with deep industry experience. <a href="/about/#team">More about us</a>.</dd>
      <dt>Can I ask for a lab that isn't listed?</dt>
      <dd>Yes. Choose "Something else" in the form and describe what you want to learn. We build new labs from these requests.</dd>
    </dl>
  </div>
</section>
"""
    scripts = '<script src="/assets/js/labs.js" defer></script>\n'
    title = "Learn by Doing: Hands-On AI Labs with an Expert"
    desc = "Hands-on AI labs for students, professionals and small business owners. Build a real AI project step by step with an expert, nothing to install, and keep it."
    write("labs/index.html", head(title, desc, "/labs/", schema) + nav("labs") + body + footer(scripts))


# ──────────────────────────────────────────────────────────── starter kit ──

KIT_COPY_SCRIPT = """<script>
document.querySelectorAll('.kit-copy').forEach(function (b) {
  b.addEventListener('click', function () {
    var t = b.parentNode.querySelector('.kit-text').textContent;
    var done = function () { b.textContent = 'Copied ✓'; setTimeout(function () { b.textContent = 'Copy prompt'; }, 1600); };
    if (navigator.clipboard) navigator.clipboard.writeText(t).then(done, function () { b.textContent = 'Select and copy the text'; });
  });
});
</script>
"""

KIT_NOINDEX = '<meta name="robots" content="noindex"/>\n'


def page_starter_kit():
    """The free AI Starter Kit, one page per audience, sent to new Weekly Brief subscribers.
    /starter-kit/ (the page Kit redirects to after confirming) asks which kit is theirs.
    None are in the sitemap or indexed."""
    tips = "".join(f"<li>{e(t)}</li>" for t in K.TIPS)
    for sec in K.SECTIONS:
        cards = ""
        for n, (title, when, prompt) in enumerate(sec["prompts"], 1):
            cards += f"""        <article class="kit-prompt">
          <div class="kit-prompt-head"><span class="kit-num">{n:02d}</span><div><h3>{e(title)}</h3><p>{e(when)}</p></div></div>
          <pre class="kit-text">{e(prompt)}</pre>
          <button type="button" class="kit-copy">Copy prompt</button>
        </article>
"""
        n = len(sec["prompts"])
        body = f"""<header class="labs-hero2 kit-hero">
  <div class="container">
    <span class="labs-pill"><i></i>Your free AI Starter Kit · {e(sec['who'])}</span>
    <h1>{n} ready-to-use AI prompts <em>{e(sec['title'][0].lower() + sec['title'][1:])}.</em></h1>
    <p class="lede">{e(sec['intro'])} Copy a prompt, fill in the [square brackets] with your details, and paste it into ChatGPT, Claude, Gemini or any AI assistant.</p>
  </div>
</header>

<main class="kit-body">
  <div class="container">
    <aside class="kit-tips">
      <h2>4 rules for better answers</h2>
      <ol>{tips}</ol>
    </aside>
  <section class="kit-sec" id="{sec['id']}">
    <h2>Your {n} prompts</h2>
    <div class="kit-grid">
{cards}    </div>
  </section>
    <section class="kit-next">
      <h2>Want help with something specific?</h2>
      <p>Ask our experts any question about AI and get a personal reply by email, free. Or learn by building a real AI project, hands-on with an expert.</p>
      <div class="labs-hero-cta"><a class="btn-primary" href="/ask/">Ask an expert</a><a class="btn-outline" href="/labs/">Learn by Doing</a></div>
      <p class="kit-switch">Picked the wrong kit? <a href="/starter-kit/">Choose another</a></p>
    </section>
  </div>
</main>
"""
        title = f"Your Free AI Starter Kit ({sec['who']}): {n} Ready-to-Use Prompts | DeployReady"
        desc = f"{n} ready-to-use AI prompts {sec['title'][0].lower() + sec['title'][1:]}, from DeployReady."
        write(f"starter-kit/{sec['id']}/index.html", head(title, desc, f"/starter-kit/{sec['id']}/", extra=KIT_NOINDEX)
              + nav() + body + footer(KIT_COPY_SCRIPT))

    # The chooser: where Kit sends new subscribers.
    opts = "".join(
        f"""      <a class="kit-choice" href="/starter-kit/{s['id']}/" data-aud="{s['id']}">
        <span class="kc-ico" aria-hidden="true">{s['icon']}</span>
        <strong>I'm a {e(s['who'].lower() if s['who'] != 'Small business owner' else 'small business owner')}</strong>
        <span class="kc-eg">{e(s['prompts'][1][0])} · {e(s['prompts'][3][0])} · and {len(s['prompts']) - 2} more</span>
        <span class="kc-go">Open my kit →</span>
      </a>
""" for s in K.SECTIONS)
    body = f"""<header class="labs-hero2 kit-hero">
  <div class="container">
    <span class="labs-pill"><i></i>Your free AI Starter Kit</span>
    <h1>Welcome to the Weekly AI Brief. <em>Which kit is yours?</em></h1>
    <p class="lede">Each kit has 10 ready-to-use AI prompts written for your situation. Pick yours to open it, and bookmark it for later.</p>
  </div>
</header>

<main class="kit-body">
  <div class="container">
    <div class="kit-choices">
{opts}    </div>
  </div>
</main>
"""
    write("starter-kit/index.html", head("Your Free AI Starter Kit | DeployReady",
          "Free AI Starter Kits from DeployReady: ready-to-use AI prompts for students, professionals and small business owners.",
          "/starter-kit/", extra=KIT_NOINDEX) + nav() + body + footer())


# ──────────────────────────────────────────────────────────────── answers ──

ANS = {a["slug"]: a for a in A.ANSWERS}


def first_sentences(text, n=2):
    parts = re.split(r"(?<=[.!?])\s+", text)
    return " ".join(parts[:n])


LINK_MD = re.compile(r"\[([^\]]+)\]\((/[^)\s]*)\)")


def il(text):
    """Answer inline text: escaped, with [text](/site/path) links turned into real links."""
    return LINK_MD.sub(r'<a href="\2">\1</a>', e(str(text)))


def plain(text):
    """Answer text for schema and search: [text](/path) links reduced to their text."""
    return LINK_MD.sub(r"\1", str(text))


def render_blocks(blocks):
    """Answer body blocks. All text is escaped; [text](/site/path) links work in prose, lists, steps, tables,
    notes and FAQ answers. ("links", ...) and ("sources", ...) take (text, href) pairs."""
    out = []
    for kind, val in blocks:
        if kind == "h":
            hid = re.sub(r"[^a-z0-9]+", "-", val.lower()).strip("-")[:60]
            out.append(f'<h2 id="{hid}">{e(val)}</h2>')
        elif kind == "h3":
            out.append(f"<h3>{e(val)}</h3>")
        elif kind == "p":
            out.append(f"<p>{il(val)}</p>")
        elif kind in ("ul", "ol"):
            out.append(f"<{kind}>" + "".join(f"<li>{il(i)}</li>" for i in val) + f"</{kind}>")
        elif kind == "steps":  # [(label, text)]
            out.append('<ol class="ans-steps">' + "".join(
                f"<li><strong>{e(k)}</strong> {il(t)}</li>" for k, t in val) + "</ol>")
        elif kind == "stats":  # [(number, label, source)]
            out.append('<div class="ans-stats">' + "".join(
                f'<div class="ans-stat"><b>{e(n)}</b><span>{e(l)}</span><small>{e(src)}</small></div>'
                for n, l, src in val) + "</div>")
        elif kind == "table":  # {"head": [...], "rows": [[...]]}; the first cell of each row is its header
            head = "".join(f'<th scope="col">{e(h)}</th>' for h in val["head"])
            rows = "".join("<tr>" + "".join(
                (f'<th scope="row">{e(c)}</th>' if i == 0 else f'<td data-label="{e(val["head"][i])}">{il(c)}</td>')
                for i, c in enumerate(r)) + "</tr>" for r in val["rows"])
            out.append(f'<div class="ans-table-wrap"><table class="ans-table"><thead><tr>{head}</tr></thead>'
                       f"<tbody>{rows}</tbody></table></div>")
        elif kind == "note":
            out.append(f'<p class="ans-note">{il(val)}</p>')
        elif kind == "faq":  # [(question, answer)]; also added to the page's FAQPage schema
            out.append('<div class="ans-faq">' + "".join(
                f"<details><summary>{e(q)}</summary><p>{il(x)}</p></details>" for q, x in val) + "</div>")
        elif kind == "links":  # [(text, href)]
            out.append('<ul class="ans-links">' + "".join(
                f'<li><a href="{e(h)}">{e(t)}</a></li>' for t, h in val) + "</ul>")
        elif kind == "sources":  # [(text, href)]
            out.append('<ol class="ans-sources">' + "".join(
                f'<li><a href="{e(h)}" rel="noopener" target="_blank">{e(t)}</a></li>' for t, h in val) + "</ol>")
    return "\n      ".join(out)


def answer_card(a):
    search = " ".join([a["q"], a["short"], a["audience"]]).lower()
    return f"""<article class="bph-card ans-card" data-category="{e(a['audience'])}" data-search="{e(search)}">
  <div class="bph-top"><span class="bph-cat cat-{cat_slug(a['audience'])}">{e(a['audience'])}</span></div>
  <h2><a href="/answers/{a['slug']}/">{e(a['q'])}</a></h2>
  <p>{e(first_sentences(a['short']))}</p>
  <a class="bph-link" href="/answers/{a['slug']}/">Read the answer →</a>
</article>"""


def page_answers_hub():
    items = A.ANSWERS
    pills = '<button class="pill" type="button" aria-pressed="true" data-cat="All">All<span class="count">' + str(len(items)) + "</span></button>"
    for c in A.AUDIENCES:
        n = sum(1 for a in items if a["audience"] == c)
        pills += f'<button class="pill" type="button" aria-pressed="false" data-cat="{e(c)}">{e(c)}<span class="count">{n}</span></button>'
    cards = "\n".join(answer_card(a) for a in items)
    schema = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "AI Answers",
              "url": f"{SITE}/answers/",
              "hasPart": [{"@type": "Article", "headline": a["q"], "url": f"{SITE}/answers/{a['slug']}/"} for a in items]}
    body = f"""<header class="page-hero">
  <div class="container">
    <span class="eyebrow">Answers</span>
    <h1>Plain-English answers to <em>the AI questions people actually ask.</em></h1>
    <p class="lede">For students, job seekers, professionals and small business owners. Practical, vendor-neutral answers you can act on today. Can't find your question? <a href="/ask/?source=answers-hub" style="color:#fca5a5;">Ask it</a>.</p>
  </div>
</header>

<div class="radar-controls">
  <div class="container">
    <div class="pills" id="bpPills" role="group" aria-label="Filter by audience">{pills}</div>
    <label class="search">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#999" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
      <input type="search" id="bpSearch" placeholder="Search questions…" aria-label="Search answers"/>
    </label>
  </div>
</div>

<main class="radar-body">
  <div class="container">
    <div class="bph-grid" id="bpGrid" aria-live="polite">
{cards}
      <div class="empty" id="bpEmpty" hidden><h3>No answers match yet.</h3><p>Try a broader search, or <a href="/ask/?source=answers-search">ask your question</a> and we'll answer it.</p></div>
    </div>
  </div>
</main>

<section class="ask-section">
  <div class="container">{ask_card("source=answers-hub", "Can't find your question? Ask us.")}</div>
</section>
"""
    title = "AI Questions Answered in Plain English | DeployReady Answers"
    desc = "Plain-English answers to common AI questions for students, job seekers, professionals and small business owners: careers, skills, tools, safety and using AI at work."
    write("answers/index.html", head(title, desc, "/answers/", schema) + nav("answers") + body
          + footer('<script src="/assets/js/blueprints.js" defer></script>\n'))


def page_answer(a):
    related = "".join(f'<li><a href="/answers/{r}/">{e(ANS[r]["q"])}</a></li>' for r in a["related"])
    aud_href = "/answers/?category=" + a["audience"].replace(" ", "+").replace("&", "%26")
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": a["q"], "description": a["short"], "url": f"{SITE}/answers/{a['slug']}/",
         "dateModified": a.get("modified", "2026-12-09"), "author": {"@type": "Organization", "name": "DeployReady"},
         "publisher": {"@type": "Organization", "name": "DeployReady"}},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(x)}}
            for q, x in [(a["q"], a["short"])] + next((v for k, v in a["body"] if k == "faq"), [])]}]}
    body = f"""<header class="page-hero ans-hero">
  <div class="container">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/answers/">Answers</a> › <a href="{aud_href}">{e(a['audience'])}</a></nav>
    <h1>{e(a['q'])}</h1>
    <p class="meta">Updated {e(a.get("updated", A.UPDATED))} · DeployReady Answers{f" · {a['minutes']} min read" if a.get("minutes") else ""}</p>
  </div>
</header>

<main class="ans-body">
  <div class="container ans-grid">
    <article class="ans-article">
      <div class="ans-short"><span>Short answer</span><p>{e(a['short'])}</p></div>
      {render_blocks(a['body'])}
      <p class="ans-disclaimer">{e(DISCLAIMER)}</p>
    </article>
    <aside class="ans-side">
      <div class="ans-ask">
        <h3>Have a different question?</h3>
        <p>Ask our experts anything about AI. It's free, and a real person replies to you by email.</p>
        <a class="btn-primary" href="/ask/?source=answer-{a['slug']}">Ask your question</a>
      </div>
      <div class="ans-related">
        <h3>Related questions</h3>
        <ul>{related}</ul>
        <a href="/answers/">Browse all answers →</a>
      </div>
    </aside>
  </div>
</main>

<section class="waitlist" id="brief">
  <div class="container waitlist-grid">
    <div>
      <span class="eyebrow" style="color:#fca5a5;">The Weekly Brief</span>
      <h2>One plain-English AI email a week.</h2>
      <p>New answers, useful AI tools and what the latest AI news means for you. Free.</p>
    </div>
    <form class="nl-bar" data-newsletter data-source="answer" novalidate style="margin-top:0;">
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
"""
    title = f"{a['q']} | DeployReady Answers"
    write(f"answers/{a['slug']}/index.html", head(title, a["short"], f"/answers/{a['slug']}/", schema, "article")
          + nav("answers") + body + footer())


# ──────────────────────────────────────────────────── homepage injection ──

def new_stamp(published):
    """A "New" stamp for content published in the last NEW_DAYS days. The page carries the end date and
    site.js hides the stamp after it, so static pages never show a stale stamp."""
    try:
        until = date.fromisoformat(str(published)[:10]) + timedelta(days=NEW_DAYS)
    except ValueError:
        return ""
    return f'<span class="new-stamp" data-new-until="{until.isoformat()}" hidden>New</span>'


def is_new(b, today):
    try:
        return (today - date.fromisoformat(str(b.get("published"))[:10])).days < NEW_DAYS
    except ValueError:
        return False


def home_picks(today=None):
    """Three blueprints for today's homepage: anything published this week first, then a pick that
    changes every day (the same for every visitor; the daily news job rebuilds the homepage)."""
    today = today or datetime.now(timezone.utc).date()
    new = [b for b in BLUEPRINTS if is_new(b, today)]
    rest = [b for b in BLUEPRINTS if b not in new]
    random.Random(today.isoformat()).shuffle(rest)
    return (new + rest)[:3], today


def home_blueprints():
    """Three AI Blueprint tiles for the bottom of the homepage (all blueprints are on /blueprints/)."""
    cards = ""
    picks, today = home_picks()
    for b in picks:
        new = new_stamp(b.get("published"))
        cards += f"""      <a class="hbp-card" href="/blueprints/{b['slug']}/">
        <span class="hbp-cat">{e(b['category'])}{new}</span>
        <h3>{e(b['title'])}</h3>
        <p>{e(b['summary'].split('. ')[0].rstrip('.'))}.</p>
        <span class="hbp-meta">{e(b['complexity'])}</span>
        <span class="hbp-go">View the architecture →</span>
      </a>
"""
    return f"""  <div class="container">
    <div class="hbp-head">
      <div><span class="hbp-kicker">AI Blueprints · for teams building AI</span>
      <h2 class="display">Production-ready AI architectures, explained.</h2></div>
      <a class="hbp-all" href="/blueprints/">Explore all {len(BLUEPRINTS)} blueprints →</a>
    </div>
    <div class="hbp-grid">
{cards}    </div>
  </div>"""


def inject(text, name, block):
    pat = re.compile(rf"(<!-- {name}:START -->)(.*?)(<!-- {name}:END -->)", re.S)
    if not pat.search(text):
        raise SystemExit(f"index.html is missing the <!-- {name}:START/END --> markers")
    return pat.sub(lambda m: f"{m.group(1)}\n{block}\n{m.group(3)}", text)


def home_answers():
    groups = [
        ("Students & Learners", "I'm a student or learner", "Learn AI, study smarter and plan your career."),
        ("Job Seekers & Professionals", "I'm job hunting or working", "Protect your career and use AI well at work."),
        ("Small Business", "I run a small business", "Save time and grow with AI, without the hype."),
    ]
    aud = ""
    for key, label, blurb in groups:
        qs = [a for a in A.ANSWERS if a["audience"] == key][:2]
        links = "".join(f'<li><a href="/answers/{a["slug"]}/">{e(a["q"])}</a></li>' for a in qs)
        href = "/answers/?category=" + key.replace(" ", "+").replace("&", "%26")
        aud += f"""      <div class="ha-aud">
        <h3>{e(label)}</h3>
        <p>{e(blurb)}</p>
        <ul>{links}</ul>
        <a class="ha-more" href="{href}">See all answers →</a>
      </div>
"""
    cards = "".join(f"""      <a class="ha-card" href="/answers/{ANS[x]['slug']}/">
        <span>{e(ANS[x]['audience'])}</span>
        <h3>{e(ANS[x]['q'])}</h3>
        <p>{e(first_sentences(ANS[x]['short'], 2))}</p>
        <em>Read the answer →</em>
      </a>
""" for x in A.HOME_FEATURED[:3])
    return f"""    <div class="today-head">
      <div><span class="eyebrow">Answers for you</span><h2 class="display">Real questions about AI, answered in plain English.</h2></div>
      <a class="today-all" href="/answers/">Browse all {len(A.ANSWERS)} answers →</a>
    </div>
    <div class="ha-auds">
{aud}    </div>
    <h3 class="ha-sub">Most read</h3>
    <div class="ha-grid">
{cards}    </div>"""


def update_home():
    p = ROOT / "index.html"
    t = p.read_text(encoding="utf-8")
    t = inject(t, "LABS", home_labs())
    t = inject(t, "BLUEPRINTS", home_blueprints())
    p.write_text(t, encoding="utf-8")
    print("  updated index.html (answers)")


def last_modified(url):
    """Date the page's file last changed in git (today if it has uncommitted changes or is new)."""
    import subprocess
    from datetime import date
    rel = url.lstrip("/") or "index.html"
    if rel.endswith("/"):
        rel += "index.html"
    today = date.today().isoformat()
    try:
        dirty = subprocess.run(["git", "status", "--porcelain", "--", rel], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        if dirty:
            return today
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", rel], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        return out or today
    except OSError:
        return today


def sitemap():
    urls = ["/", "/answers/"] + [f"/answers/{a['slug']}/" for a in A.ANSWERS] + ["/ask/", "/labs/", "/radar/", "/blueprints/"] + [f"/blueprints/{b['slug']}/" for b in BLUEPRINTS] + (
        ["/blueprints/new/"] + [f"/blueprints/new/{x['slug']}/" for x in load_explainers()[0]] if load_explainers()[0] else []) + [
        "/ship-it/", "/toolkits/"] + [a["path"] for a in RA.ARCHITECTURES] + ["/toolkits/governance/enterprise-ai-policy/", "/about/"]
    thoughts_dir = ROOT / "content" / "thoughts"
    posts = [json.loads(f.read_text(encoding="utf-8")) for f in sorted(thoughts_dir.glob("*.json"))] if thoughts_dir.exists() else []
    urls += ["/thoughts/"] + [f"/thoughts/{p['slug']}/" for p in posts if p.get("status") == "published"]
    urls += ["/privacy-policy.html", "/terms-of-service.html", "/cookie-policy.html"]
    body = "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{last_modified(u)}</lastmod></url>\n" for u in urls)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n')


def page_404():
    body = """<header class="page-hero">
  <div class="container">
    <span class="eyebrow">Page not found</span>
    <h1>We couldn't find that page.</h1>
    <p>It may have moved, or the link may be mistyped. These are good places to start:</p>
  </div>
</header>
<main class="ans-body">
  <div class="container" style="max-width:820px;">
    <ul class="nf-links">
      <li><a href="/">Home</a> · questions, news and a 60-second AI challenge</li>
      <li><a href="/answers/">Answers</a> · plain-English answers to real questions</li>
      <li><a href="/radar/">Daily AI News</a> · the AI news worth knowing</li>
      <li><a href="/thoughts/">Deep Dives</a> · one deep technical read twice a month</li>
      <li><a href="/ask/">Ask an Expert</a> · ask our experts anything about AI</li>
      <li><a href="/labs/">Learn by Doing</a> · build a real AI project, hands-on with an expert</li>
    </ul>
  </div>
</main>
"""
    page = head("Page not found | DeployReady", "The page you were looking for could not be found. Try AI Answers, the AI Radar or AI Thoughts instead.", "/404.html",
                extra='<meta name="robots" content="noindex"/>\n')
    write("404.html", page + nav() + body + footer())


def main():
    if "--home" in sys.argv:  # daily: rotate the homepage blueprint tiles only
        update_home()
        print("Homepage updated.")
        return
    for b in BLUEPRINTS + DRAFTS:
        assert b["category"] in CATEGORIES, b["slug"]
        assert set(STAGES) <= set(b["diagram"]) and "Observability" in b["diagram"], b["slug"]
        assert len(b["use"]) == len(b["avoid"]), b["slug"]
        assert len(b.get("failures", [])) == 3 or b.get("problems"), b["slug"]
    for a in A.ANSWERS:
        assert a["audience"] in A.AUDIENCES, a["slug"]
        assert all(r in ANS for r in a["related"]), a["slug"]
    assert all(x in ANS for x in A.HOME_FEATURED)
    assert all(l["audience"] in L.AUDIENCES for l in L.LABS)
    print("Building pages…")
    page_answers_hub()
    for a in A.ANSWERS:
        page_answer(a)
    page_hub()
    for b in BLUEPRINTS:
        page_detail(b)
    shutil.rmtree(ROOT / "blueprints" / "drafts", ignore_errors=True)
    for b in DRAFTS:
        page_detail(b, b["draft_token"])
    page_explainers()
    page_ask()
    page_labs()
    page_starter_kit()
    page_404()
    update_home()
    sitemap()
    from stamp_assets import stamp  # version tags on CSS/JS links, so browsers fetch fresh copies
    print(f"  stamped asset versions in {stamp()} pages")
    print("Done.")


if __name__ == "__main__":
    main()
