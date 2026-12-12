#!/usr/bin/env python3
"""Adds a version tag to every local stylesheet and script link, e.g.
/assets/css/light.css -> /assets/css/light.css?v=1a2b3c4d (a short hash of the file).

When a file changes, its tag changes, so browsers fetch the new copy instead of a stale one.
Run it after any build (build_pages.py and thoughts.py also run it at the end):

    python3 scripts/stamp_assets.py
"""
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r'((?:href|src)="(/assets/(?:css|js)/[\w.-]+\.(?:css|js)))(?:\?v=[0-9a-f]*)?"')


def stamp(paths=None):
    cache = {}

    def tag(asset):
        if asset not in cache:
            f = ROOT / asset.lstrip("/")
            cache[asset] = hashlib.md5(f.read_bytes()).hexdigest()[:8] if f.exists() else None
        return cache[asset]

    def sub(m):
        v = tag(m.group(2))
        return f'{m.group(1)}?v={v}"' if v else m.group(0)

    changed = 0
    for p in paths or ROOT.rglob("*.html"):
        if any(part in {".git", "node_modules"} for part in p.parts):
            continue
        t = p.read_text(encoding="utf-8")
        n = LINK.sub(sub, t)
        if n != t:
            p.write_text(n, encoding="utf-8")
            changed += 1
    return changed


if __name__ == "__main__":
    print(f"stamped asset versions in {stamp()} pages")
