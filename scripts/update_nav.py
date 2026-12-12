#!/usr/bin/env python3
"""Rewrites the menu (ul.nav-links) and footer link labels on hand-written pages so every
page uses the same names. Generated pages get theirs from build_pages.nav()/footer().

    python scripts/update_nav.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAV = [("/ask/", "Ask an Expert"), ("/labs/", "Learn by Doing"), ("/answers/", "Answers"), ("/radar/", "Daily AI News"), ("/thoughts/", "Deep Dives"), ("/blueprints/", "AI Blueprints"), ("/ship-it/", "Your AI Strategy Lab"), ("/toolkits/", "Toolkit"), ("/about/", "About Us")]
FOOTER_LABELS = {"/ask/": "Ask an Expert", "/labs/": "Learn by Doing", "/answers/": "Answers", "/radar/": "Daily AI News", "/thoughts/": "Deep Dives", "/blueprints/": "AI Blueprints", "/ship-it/": "Your AI Strategy Lab", "/toolkits/": "Toolkit"}
NAV_UL = re.compile(r'(<ul class="nav-links"[^>]*>)(.*?)(\s*</ul>)', re.S)
FOOTER = re.compile(r"<footer.*?</footer>", re.S)


def fix_nav(m):
    open_tag, inner, close = m.groups()
    current = re.search(r'href="([^"]+)"[^>]*aria-current="page"', inner)
    cur = current.group(1) if current else None
    indent = re.search(r"\n(\s*)<li", inner)
    pad = indent.group(1) if indent else "    "
    items = "".join(
        f'\n{pad}<li><a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{label}</a></li>' for h, label in NAV)
    return open_tag + items + close


def fix_footer(m):
    block = m.group(0)
    for h, label in FOOTER_LABELS.items():
        block = re.sub(rf'(<a href="{re.escape(h)}"[^>]*>)[^<]*(</a>)', rf"\g<1>{label}\g<2>", block)
    if 'href="/labs/"' not in block:
        block = re.sub(r'(\s*)(<li><a href="/ask/"[^>]*>[^<]*</a></li>)',
                       r'\1\2\1<li><a href="/labs/">Learn by Doing</a></li>', block, count=1)
    if 'href="/thoughts/"' not in block:
        block = re.sub(r'(\s*)(<li><a href="/radar/"[^>]*>[^<]*</a></li>)',
                       r'\1\2\1<li><a href="/thoughts/">Deep Dives</a></li>', block, count=1)
    return block


changed = []
for p in sorted(ROOT.rglob("*.html")):
    if any(part in {".git", "node_modules"} for part in p.parts):
        continue
    t = p.read_text(encoding="utf-8")
    n = NAV_UL.sub(fix_nav, t)
    n = FOOTER.sub(fix_footer, n)
    if n != t:
        p.write_text(n, encoding="utf-8")
        changed.append(str(p.relative_to(ROOT)))
print(f"updated {len(changed)} pages")
for c in changed:
    print("  ", c)
