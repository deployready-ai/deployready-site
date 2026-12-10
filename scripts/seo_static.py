#!/usr/bin/env python3
"""SEO housekeeping for hand-written pages (generated pages get the same from build_pages.head()).

Adds favicon/theme tags and og:site_name, sets titles and descriptions where they were too long,
gives legal pages a description, canonical and share tags, and marks legacy pages noindex.
Safe to run repeatedly.   python scripts/seo_static.py
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://deployready.ai"
ICONS = ('<link rel="icon" href="/favicon.svg" type="image/svg+xml"/>\n'
         '<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png"/>\n'
         '<link rel="apple-touch-icon" href="/apple-touch-icon.png"/>\n'
         '<meta name="theme-color" content="#0f1c2e"/>\n')

META = {  # page: (title, description)
    "about/index.html": ("About DeployReady | Plain-English Answers About AI",
                         "DeployReady is an independent, vendor-neutral source of plain-English AI answers, curated AI news and in-depth technical guides for teams building with AI."),
    "radar/index.html": ("AI Radar: The AI News Worth Knowing | DeployReady",
                         "The AI news worth knowing: model launches, new tools, problems and fixes, each explained in plain English, plus a feed for teams deploying AI."),
    "ship-it/index.html": ("AI Simulator: Can You Ship an AI Pilot? | DeployReady",
                           "88% of AI pilots never reach production. Make 8 real decisions and see if yours ships. A free 5-minute AI simulation with no sign-up."),
    "toolkits/index.html": ("The DeployReady AI Toolkit (Coming Soon) | DeployReady",
                            "AI governance policy templates, an LLM vendor evaluation matrix, a CFO ROI calculator and architecture diagrams, ready to adapt. Coming soon."),
    "privacy-policy.html": ("Privacy Policy | DeployReady",
                            "How DeployReady collects, uses and protects personal information when you use deployready.ai, subscribe to the Weekly Brief or ask a question."),
    "terms-of-service.html": ("Terms of Service | DeployReady",
                              "The terms that apply when you use deployready.ai, including the free answers, AI Radar, AI Thoughts, AI Blueprints and the AI Simulator."),
    "cookie-policy.html": ("Cookie Policy | DeployReady",
                           "Which cookies and similar technologies deployready.ai uses, why we use them, and how you can control them in your browser."),
}
NOINDEX = ["clarity_ai_real_demo.html", "sample-report.html", "team.html", "assessment.html"]


def set_meta(t, title, desc, path):
    te, de = html.escape(title, quote=True), html.escape(desc, quote=True)
    t = re.sub(r"<title>.*?</title>", f"<title>{te}</title>", t, count=1, flags=re.S)
    for name, val in (('name="description"', de), ('property="og:title"', te), ('property="og:description"', de),
                      ('name="twitter:title"', te), ('name="twitter:description"', de)):
        if name in t:
            t = re.sub(rf'<meta {name} content="[^"]*"\s*/?>', f'<meta {name} content="{val}"/>', t)
    add = ""
    if 'name="description"' not in t:
        add += f'<meta name="description" content="{de}"/>\n'
    if 'rel="canonical"' not in t:
        add += f'<link rel="canonical" href="{SITE}{path}"/>\n'
    if 'property="og:title"' not in t:
        add += (f'<meta property="og:type" content="website"/>\n<meta property="og:url" content="{SITE}{path}"/>\n'
                f'<meta property="og:title" content="{te}"/>\n<meta property="og:description" content="{de}"/>\n'
                f'<meta property="og:image" content="{SITE}/og-image.png"/>\n<meta name="twitter:card" content="summary_large_image"/>\n')
    return t.replace("</title>", "</title>\n" + add, 1) if add else t


changed = []
for p in sorted(ROOT.rglob("*.html")):
    if any(x in p.parts for x in (".git", "node_modules")) or "</head>" not in (t0 := p.read_text(encoding="utf-8")):
        continue
    rel = str(p.relative_to(ROOT))
    t = t0
    if rel in META:
        path = "/" + rel.replace("index.html", "")
        t = set_meta(t, *META[rel], path)
    if 'rel="icon"' not in t:
        t = t.replace("</head>", ICONS + "</head>", 1)
    if 'property="og:title"' in t and 'og:site_name' not in t:
        t = re.sub(r'(<meta property="og:title"[^>]*>)', r'\1\n<meta property="og:site_name" content="DeployReady"/>', t, count=1)
    if rel in NOINDEX and 'name="robots"' not in t:
        t = t.replace("<head>", '<head>\n<meta name="robots" content="noindex, follow"/>', 1)
    if t != t0:
        p.write_text(t, encoding="utf-8")
        changed.append(rel)
print(f"updated {len(changed)} pages:", ", ".join(changed))
