"""Diagrams for Blueprint pages, drawn as inline SVG in the site's style.

A diagram is a list of lanes. Each lane is a row of steps joined by arrows:

    {"title": "How a question is answered",
     "caption": "One line that explains the picture.",
     "lanes": [
        {"label": "Ingestion · runs when documents change", "tone": "neutral",
         "steps": [("Parse", "PDFs, pages, tickets"), ("Chunk", "By heading, with overlap")]},
        {"label": "Before", "tone": "bad", "steps": [...]},
        {"label": "After", "tone": "good", "steps": [...]},
     ]}

tone: "neutral" (ink), "good" (teal), "bad" (red). Long lanes wrap onto the next row.
A step is (title, sub) or (title, sub, icon). Without an icon name, one is picked from the
title's wording (see ICON_WORDS); every icon is drawn here as simple line art (no icon library).
Each diagram is drawn twice: four steps per row for wide screens and two per row for phones;
CSS shows the right one. All text stays real text, so search engines and screen readers can read it.
"""
import html
import itertools
import re

_ids = itertools.count(1)

INK, TEAL, RED, MUTED, RULE = "#1c2530", "#0f766e", "#b91c1c", "#6b7280", "#d9d3c7"
TONES = {"neutral": (INK, "#ffffff", "#f4f1ea"), "good": (TEAL, "#ffffff", "#e8f3ef"), "bad": (RED, "#ffffff", "#f9ecec")}


# Line icons on a 24×24 grid, drawn with a 2px stroke. Ours, so no licence questions.
ICONS = {
    "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/><path d="M9 12h6M9 16h6"/>',
    "sync": '<path d="M20 11a8 8 0 0 0-14.5-4.5L4 8.5"/><path d="M4 3.5v5h5"/><path d="M4 13a8 8 0 0 0 14.5 4.5l1.5-2"/><path d="M20 20.5v-5h-5"/>',
    "layers": '<path d="M12 3 3 8l9 5 9-5z"/><path d="m3 12.5 9 5 9-5"/><path d="m3 17 9 5 9-5"/>',
    "database": '<ellipse cx="12" cy="5.5" rx="8" ry="2.8"/><path d="M4 5.5v13c0 1.5 3.6 2.8 8 2.8s8-1.3 8-2.8v-13"/><path d="M4 12c0 1.5 3.6 2.8 8 2.8s8-1.3 8-2.8"/>',
    "chat": '<path d="M4 5h16v11H10l-5 4v-4H4z"/><path d="M8 9.5h8M8 12.5h5"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m20 20-4.8-4.8"/>',
    "rank": '<path d="M5 20v-7M12 20V5M19 20v-10"/><path d="M3 20h18"/>',
    "spark": '<path d="M12 3c.6 4.5 2.5 6.4 7 7-4.5.6-6.4 2.5-7 7-.6-4.5-2.5-6.4-7-7 4.5-.6 6.4-2.5 7-7z"/><path d="M19 16.5v4M17 18.5h4"/>',
    "shield": '<path d="M12 3 5 6v6c0 4.4 3 7.6 7 9 4-1.4 7-4.6 7-9V6z"/><path d="m9 12 2.2 2.2L15.5 10"/>',
    "send": '<path d="M21 3 3 10.5l7.5 3L14 21z"/><path d="M10.5 13.5 21 3"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7"/>',
    "cross": '<path d="M6 6l12 12M18 6 6 18"/>',
    "alert": '<path d="M12 3.5 2.5 20h19z"/><path d="M12 10v4.5M12 17.2v.3"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>',
    "filter": '<path d="M3 4h18l-7 8.5V19l-4 2v-8.5z"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    "tool": '<path d="M14.5 4a4.5 4.5 0 0 0-4.2 6.1L3.5 17v3.5H7l6.9-6.8A4.5 4.5 0 0 0 20 9.5l-3 1-2.5-2.5 1-3z"/>',
    "chip": '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9.5 2.5V6M14.5 2.5V6M9.5 18v3.5M14.5 18v3.5M2.5 9.5H6M2.5 14.5H6M18 9.5h3.5M18 14.5h3.5"/>',
    "eye": '<path d="M2 12s3.8-7 10-7 10 7 10 7-3.8 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7.5a4 4 0 0 1 8 0V11"/>',
    "route": '<circle cx="5" cy="12" r="2"/><path d="M7 12h4l5-6h3M11 12l5 6h3"/><path d="m17 4 2 2-2 2M17 16l2 2-2 2"/>',
    "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/>',
    "speaker": '<path d="M4 9.5h4l5-4.5v14l-5-4.5H4z"/><path d="M16.5 9a4 4 0 0 1 0 6M19 6.5a7.5 7.5 0 0 1 0 11"/>',
    "dot": '<circle cx="12" cy="12" r="4"/>',
}

# First match wins: (icon, words looked for at the start of a word in the step title).
ICON_WORDS = [
    ("alert", "hallucinat fail wrong miss error stale outdated old risk"),
    ("sync", "sync refresh update re-index reindex"),
    ("lock", "access auth permission acl secur pii private"),
    ("filter", "filter screen"),
    ("shield", "check verif ground guard validat evaluat test input"),
    ("rank", "rerank rank score sort"),
    ("search", "search retriev find lookup bm25 hybrid vector"),
    ("database", "embed index store database memory cache"),
    ("layers", "chunk split section heading"),
    ("doc", "parse clean document pdf page source ingest load"),
    ("mic", "listen speech stt transcri voice audio"),
    ("speaker", "speak tts synthes"),
    ("route", "route router classif plan orchestrat"),
    ("tool", "tool api call action"),
    ("eye", "trace log monitor observ"),
    ("clock", "latency time wait timeout"),
    ("spark", "answer generat draft write llm model respond"),
    ("send", "reply send return deliver"),
    ("chat", "question query ask understand rewrite chat user"),
]


def _icon_for(title, explicit=None):
    if explicit:
        return explicit if explicit in ICONS else "dot"
    words = re.findall(r"[a-z0-9-]+", str(title).lower())
    for name, keys in ICON_WORDS:
        if any(w.startswith(k) for k in keys.split() for w in words):
            return name
    return "dot"


def _step(step):
    """(title, sub) or (title, sub, icon) → (title, sub, icon name)."""
    title, sub = step[0], step[1]
    return title, sub, _icon_for(title, step[2] if len(step) > 2 else None)


def icon_svg(name, size=18, color="currentColor"):
    """One icon as a standalone inline SVG, for HTML (stage headings and the like)."""
    return (f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS.get(name, ICONS["dot"])}</svg>')


def _e(s):
    return html.escape(str(s), quote=True)


def _wrap(text, width):
    words, lines, cur = str(text).split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return lines[:3]


def _svg(spec, cols, narrow):
    uid = f"d{next(_ids)}"  # arrowhead ids must be unique: the hidden copy's markers don't render
    bw, bh = (232, 116) if narrow else (212, 106)
    gap, pad, lane_gap, label_h = 46, 16, 26, 30
    t_size, s_size = (16, 14) if narrow else (14, 12.5)
    t_chars, s_chars = (18, 22) if narrow else (19, 23)
    ic, tx = 30, 54  # icon circle size; text starts right of it
    width = pad * 2 + cols * bw + (cols - 1) * gap
    out, y = [], pad
    for li, lane in enumerate(spec["lanes"]):
        stroke, fill, band = TONES.get(lane.get("tone", "neutral"), TONES["neutral"])
        steps = [_step(s) for s in lane["steps"]]
        rows = [steps[i:i + cols] for i in range(0, len(steps), cols)]
        lane_h = label_h + len(rows) * bh + (len(rows) - 1) * gap
        out.append(f'<rect x="{pad / 2}" y="{y - 6}" width="{width - pad}" height="{lane_h + 12}" rx="4" fill="{band}"/>')
        out.append(f'<text x="{pad}" y="{y + 15}" font-size="{s_size}" font-weight="700" letter-spacing="1" fill="{stroke}">'
                   f'{_e(lane["label"].upper())}</text>')
        top = y + label_h
        for r, row in enumerate(rows):
            ry = top + r * (bh + gap)
            for c, (title, sub, icon) in enumerate(row):
                x = pad + c * (bw + gap)
                out.append(f'<rect x="{x}" y="{ry}" width="{bw}" height="{bh}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
                out.append(f'<rect x="{x}" y="{ry}" width="4" height="{bh}" fill="{stroke}"/>')
                cx, cy = x + 14 + ic / 2, ry + 12 + ic / 2
                out.append(f'<circle cx="{cx}" cy="{cy}" r="{ic / 2}" fill="{stroke}"/>')
                k = 17 / 24
                out.append(f'<g transform="translate({cx - 8.5} {cy - 8.5}) scale({k:.4f})" fill="none" stroke="#ffffff" '
                           f'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>')
                ty = ry + 24
                for line in _wrap(title, t_chars)[:2]:
                    out.append(f'<text x="{x + tx}" y="{ty}" font-size="{t_size}" font-weight="700" fill="{INK}">{_e(line)}</text>')
                    ty += t_size + 4
                ty += 2
                for line in _wrap(sub, s_chars):
                    if ty > ry + bh - 6:
                        break
                    out.append(f'<text x="{x + tx}" y="{ty}" font-size="{s_size}" fill="{MUTED}">{_e(line)}</text>')
                    ty += s_size + 4
                if c < len(row) - 1:  # arrow to the next step in the row
                    ax, ay = x + bw + 6, ry + bh / 2
                    out.append(f'<line x1="{ax}" y1="{ay}" x2="{ax + gap - 14}" y2="{ay}" stroke="{stroke}" stroke-width="2" marker-end="url(#{uid}-{lane.get("tone", "neutral")})"/>')
            if r < len(rows) - 1:  # elbow from the end of this row to the start of the next
                lx = pad + (len(row) - 1) * (bw + gap) + bw / 2
                fx = pad + bw / 2
                y1, ym, y2 = ry + bh + 4, ry + bh + gap / 2, ry + bh + gap - 6
                out.append(f'<path d="M{lx} {y1} V{ym} H{fx} V{y2}" fill="none" stroke="{stroke}" stroke-width="2" '
                           f'marker-end="url(#{uid}-{lane.get("tone", "neutral")})"/>')
        y += lane_h + lane_gap + 12
    height = y - lane_gap
    markers = "".join(
        f'<marker id="{uid}-{k}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0 0 L10 5 L0 10 z" fill="{v[0]}"/></marker>' for k, v in TONES.items())
    label = _e(spec.get("title", "Diagram"))
    cls = "dg-narrow" if narrow else "dg-wide"
    return (f'<svg class="dg-svg {cls}" viewBox="0 0 {width} {height}" role="img" aria-label="{label}" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="DM Sans, Arial, sans-serif"><defs>{markers}</defs>{"".join(out)}</svg>')


def figure(spec):
    """The diagram as a <figure>: wide and phone versions, title and caption."""
    steps = "; ".join(f'{lane["label"]}: ' + " → ".join(st[0] for st in lane["steps"]) for lane in spec["lanes"])
    title = f'<p class="dg-title">{_e(spec["title"])}</p>' if spec.get("title") else ""
    cap = f'<figcaption>{_e(spec["caption"])}</figcaption>' if spec.get("caption") else ""
    return (f'<figure class="dg">{title}{_svg(spec, 4, False)}{_svg(spec, 2, True)}{cap}'
            f'<p class="sr-only">{_e(steps)}</p></figure>')
