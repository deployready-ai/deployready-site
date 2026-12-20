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

A lane with "arrows": False is a set of items, not a sequence. tone: "good" lanes are teal, "bad" lanes purple, "neutral" lanes purple then blue. Long lanes wrap onto the next row.
A step is (title, sub) or (title, sub, icon). Without an icon name, one is picked from the
title's wording (see ICON_WORDS); every icon is drawn here as simple line art (no icon library).
Each diagram is drawn twice: four steps per row for wide screens and one column for phones;
CSS shows the right one. The style is "illustrated": a soft gradient canvas, a two-tone title,
gradient lane tiles and white cards with tinted icon tiles. All text stays real text, so search engines and screen readers can read it.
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
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M5.3 18.7l2.1-2.1M16.6 7.4l2.1-2.1"/><circle cx="12" cy="12" r="6.5"/>',
    "chart": '<path d="M5 20v-6M10 20V10M15 20v-8M20 20V5"/>',
    "dot": '<circle cx="12" cy="12" r="4"/>',
}

# First match wins: (icon, words looked for at the start of a word in the step title).
ICON_WORDS = [
    ("user", "approv human person sign-off reviewer"),
    ("clock", "budget limit cap quota"),
    ("sync", "loop retry"),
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

# ── Illustrated style: soft gradient canvas, gradient lane tiles, white cards with tinted icon tiles ──

NAVY, ACCENT, BODY = "#1b2559", "#4338ca", "#525b75"
PALETTES = {  # tile gradient (from, to), lane band, band border, arrow, icon tile, icon stroke
    "purple": ("#8b5cf6", "#5b21b6", "#f4f0fe", "#e6defb", "#6d28d9", "#efe9fd", "#6d28d9"),
    "teal": ("#14b8a6", "#0f766e", "#e8f7f4", "#cdeee7", "#0f8a7e", "#dcf3ee", "#0f766e"),
    "blue": ("#3b82f6", "#1e3a8a", "#ecf2fd", "#d6e2f8", "#1d4ed8", "#e4ecfb", "#1e40af"),
    "indigo": ("#6366f1", "#3730a3", "#eef0fd", "#dcdffa", "#4338ca", "#e6e8fc", "#3730a3"),
}
LANE_ICONS = {"good": "gear", "bad": "layers"}


def _lane_style(lane, neutral_n, has_bad=False):
    tone = lane.get("tone", "neutral")
    if tone == "good":
        return "teal", lane.get("icon", "gear")
    if tone == "bad":
        return "purple", lane.get("icon", "layers")
    pal = (("blue", "indigo") if has_bad else ("purple", "blue"))[neutral_n % 2]
    return pal, lane.get("icon", ("layers", "chart")[neutral_n % 2])


def _split_label(label):
    head, _, tail = str(label).partition("·")
    return head.strip(), tail.strip()


def _title_words(title):
    """Words with a colour: the part before ':' in navy, the rest in the accent colour."""
    head, sep, tail = str(title).partition(":")
    if not sep:
        return [(w, NAVY) for w in head.split()]
    return [(w, NAVY) for w in (head + ":").split()] + [(w, ACCENT) for w in tail.split()]


def _title_lines(words, chars):
    lines, cur, n = [], [], 0
    for w, c in words:
        if cur and n + 1 + len(w) > chars:
            lines.append(cur)
            cur, n = [], 0
        cur.append((w, c))
        n += len(w) + (1 if n else 0)
    if cur:
        lines.append(cur)
    return lines


def _card(out, x, y, w, h, title, sub, icon, pal, t_size, s_size, t_chars, s_chars, uid):
    _, _, _, _, _, ic_bg, ic_fg = PALETTES[pal]
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#ffffff" stroke="#e7e3f3" '
               f'stroke-width="1" filter="url(#{uid}-sh)"/>')
    ic = 44
    out.append(f'<rect x="{x + 14}" y="{y + 14}" width="{ic}" height="{ic}" rx="11" fill="{ic_bg}"/>')
    k = 24 / 24
    out.append(f'<g transform="translate({x + 14 + 10} {y + 14 + 10}) scale({k})" fill="none" stroke="{ic_fg}" '
               f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>')
    tx, ty = x + 14 + ic + 14, y + 30
    for line in _wrap(title, t_chars)[:2]:
        out.append(f'<text x="{tx}" y="{ty}" font-size="{t_size}" font-weight="700" fill="{NAVY}">{_e(line)}</text>')
        ty += t_size + 4
    ty += 3
    for line in _wrap(sub, s_chars):
        out.append(f'<text x="{tx}" y="{ty}" font-size="{s_size}" fill="{BODY}">{_e(line)}</text>')
        ty += s_size + 5


def _card_h(title, sub, t_size, s_size, t_chars, s_chars):
    t = len(_wrap(title, t_chars)[:2])
    s = len(_wrap(sub, s_chars))
    return max(72, 30 + t * (t_size + 4) + 3 + s * (s_size + 5) + 6)


def _svg(spec, cols, narrow, tile_top=False):
    """narrow: one column for phones. tile_top: the lane title is a strip across the top instead of a tile on the
    left, for columns narrower than a Blueprint page (Deep Dives)."""
    uid = f"d{next(_ids)}"  # gradient, marker and filter ids must be unique per SVG on the page
    pad, lp = 24, 16                     # canvas padding; lane inner padding
    if narrow:
        width, bw, gap = 380, 380 - 2 * pad - 2 * lp, 30
        t_size, s_size, t_chars, s_chars = 16, 14, 24, 30
        head_size, head_chars = 21, 30
    else:
        tile_w, bw, gap = 200, 236, 42
        width = pad * 2 + lp * 2 + (0 if tile_top else tile_w + 24) + cols * bw + (cols - 1) * gap
        t_size, s_size, t_chars, s_chars = 16.5, 14, 17, 21
        head_size, head_chars = 30, 70
    out, defs = [], []
    # Header: two-tone title, a subtitle made of the lane names, and a short accent bar
    y = pad + 18
    lines = _title_lines(_title_words(spec.get("title", "")), head_chars) if spec.get("title") else []
    for line in lines:
        y += head_size
        spans = "".join(f'<tspan fill="{c}">{_e(w)} </tspan>' for w, c in line)
        out.append(f'<text x="{width / 2}" y="{y}" text-anchor="middle" font-size="{head_size}" font-weight="800">{spans}</text>')
        y += 6
    sub = " • ".join(_split_label(l["label"])[0] for l in spec["lanes"])
    if lines:
        y += 4
        for sl in _wrap_all(sub, 44 if narrow else 110):  # phones: wrap the lane names instead of running off the edge
            y += 18
            out.append(f'<text x="{width / 2}" y="{y}" text-anchor="middle" font-size="{17 if not narrow else 14}" '
                       f'font-weight="600" fill="{ACCENT}">{_e(sl)}</text>')
            y += 4 if narrow else 6
        y += 14
        out.append(f'<rect x="{width / 2 - 36}" y="{y}" width="72" height="5" rx="2.5" fill="url(#{uid}-bar)"/>')
        y += 30
    else:
        y = pad
    neutral_n = 0
    for lane in spec["lanes"]:
        pal, lane_icon = _lane_style(lane, neutral_n, any(l.get("tone") == "bad" for l in spec["lanes"]))
        if lane.get("tone", "neutral") == "neutral":
            neutral_n += 1
        g1, g2, band, band_b, arrow, _, _ = PALETTES[pal]
        gid = f"{uid}-{pal}"
        if not any(gid in d for d in defs):
            defs.append(f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{g1}"/>'
                        f'<stop offset="1" stop-color="{g2}"/></linearGradient>'
                        f'<marker id="{gid}-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
                        f'orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{arrow}"/></marker>')
        steps = [_step(s) for s in lane["steps"]]
        name, note = _split_label(lane["label"])
        lane_top = y
        if narrow:
            # lane title as a gradient strip, then one card per row with arrows pointing down
            cy = y + lp
            tile_h = 58
            out.append(f'@@BAND@@')
            band_i = len(out) - 1
            out.append(f'<rect x="{pad + lp}" y="{cy}" width="{bw}" height="{tile_h}" rx="14" fill="url(#{gid})"/>')
            out.append(f'<g transform="translate({pad + lp + 16} {cy + 17})" fill="none" stroke="#ffffff" stroke-width="2" '
                       f'stroke-linecap="round" stroke-linejoin="round">{ICONS[lane_icon]}</g>')
            out.append(f'<text x="{pad + lp + 52}" y="{cy + (25 if note else 35)}" font-size="18" font-weight="800" fill="#ffffff">{_e(name)}</text>')
            if note:
                out.append(f'<text x="{pad + lp + 52}" y="{cy + 45}" font-size="13" fill="#ffffff" fill-opacity=".9">{_e(note)}</text>')
            cy += tile_h + 18
            for i, (title, sub_, icon) in enumerate(steps):
                h = _card_h(title, sub_, t_size, s_size, t_chars, s_chars)
                _card(out, pad + lp, cy, bw, h, title, sub_, icon, pal, t_size, s_size, t_chars, s_chars, uid)
                cy += h
                if i < len(steps) - 1 and lane.get("arrows", True):
                    ax = pad + lp + bw / 2
                    out.append(f'<line x1="{ax}" y1="{cy + 3}" x2="{ax}" y2="{cy + gap - 6}" stroke="{arrow}" stroke-width="2.2" '
                               f'marker-end="url(#{gid}-ar)"/>')
                    cy += gap
                elif i < len(steps) - 1:
                    cy += 12
            lane_h = cy + lp - lane_top
        else:
            rows = [steps[i:i + cols] for i in range(0, len(steps), cols)]
            row_hs = [max(_card_h(t, s, t_size, s_size, t_chars, s_chars) for t, s, _ in r) for r in rows]
            inner_h = sum(row_hs) + (len(rows) - 1) * gap
            out.append('@@BAND@@')
            band_i = len(out) - 1
            tx = pad + lp
            if tile_top:  # lane title as a strip across the top, cards underneath
                strip_w = cols * bw + (cols - 1) * gap
                tile_h = 58
                out.append(f'<rect x="{tx}" y="{y + lp}" width="{strip_w}" height="{tile_h}" rx="14" fill="url(#{gid})"/>')
                out.append(f'<g transform="translate({tx + 18} {y + lp + 17})" fill="none" stroke="#ffffff" stroke-width="2" '
                           f'stroke-linecap="round" stroke-linejoin="round">{ICONS[lane_icon]}</g>')
                out.append(f'<text x="{tx + 56}" y="{y + lp + (25 if note else 36)}" font-size="20" font-weight="800" fill="#ffffff">{_e(name)}</text>')
                if note:
                    out.append(f'<text x="{tx + 56}" y="{y + lp + 46}" font-size="14" fill="#ffffff" fill-opacity=".92">{_e(note)}</text>')
                x0, ry = tx, y + lp + tile_h + 16
                inner_h += tile_h + 16
                tile_h = 0
            else:
                name_l, note_l = _wrap(name, 11)[:2], _wrap_all(note, 17)
                tile_h = max(row_hs[0], 110, 36 + len(name_l) * 26 + len(note_l) * 18 + 10)
                out.append(f'<rect x="{tx}" y="{y + lp}" width="{tile_w}" height="{tile_h}" rx="16" fill="url(#{gid})" filter="url(#{uid}-sh)"/>')
                out.append(f'<g transform="translate({tx + 18} {y + lp + 20}) scale(1.25)" fill="none" stroke="#ffffff" stroke-width="1.9" '
                           f'stroke-linecap="round" stroke-linejoin="round">{ICONS[lane_icon]}</g>')
                ny = y + lp + 36
                for ln in name_l:
                    out.append(f'<text x="{tx + 60}" y="{ny}" font-size="22" font-weight="800" fill="#ffffff">{_e(ln)}</text>')
                    ny += 26
                for ln in note_l:
                    out.append(f'<text x="{tx + 60}" y="{ny + 2}" font-size="14" fill="#ffffff" fill-opacity=".92">{_e(ln)}</text>')
                    ny += 18
                x0 = tx + tile_w + 24
                ry = y + lp
            for r, row in enumerate(rows):
                for c, (title, sub_, icon) in enumerate(row):
                    x = x0 + c * (bw + gap)
                    _card(out, x, ry, bw, row_hs[r], title, sub_, icon, pal, t_size, s_size, t_chars, s_chars, uid)
                    if c < len(row) - 1 and lane.get("arrows", True):
                        ax, ay = x + bw + 6, ry + row_hs[r] / 2
                        out.append(f'<line x1="{ax}" y1="{ay}" x2="{ax + gap - 12}" y2="{ay}" stroke="{arrow}" stroke-width="2.4" '
                                   f'marker-end="url(#{gid}-ar)"/>')
                if r < len(rows) - 1 and lane.get("arrows", True):  # elbow from the end of this row to the start of the next
                    lx = x0 + (len(row) - 1) * (bw + gap) + bw / 2
                    fx = x0 + bw / 2
                    y1, ym, y2 = ry + row_hs[r] + 4, ry + row_hs[r] + gap / 2, ry + row_hs[r] + gap - 6
                    out.append(f'<path d="M{lx} {y1} V{ym} H{fx} V{y2}" fill="none" stroke="{arrow}" stroke-width="2.4" '
                               f'marker-end="url(#{gid}-ar)"/>')
                ry += row_hs[r] + gap
            lane_h = max(inner_h, tile_h) + lp * 2
        out[band_i] = (f'<rect x="{pad}" y="{lane_top}" width="{width - 2 * pad}" height="{lane_h}" rx="22" '
                       f'fill="{band}" stroke="{band_b}" stroke-width="1.2"/>')
        y = lane_top + lane_h + 22
    # Caption as an info panel
    if spec.get("caption"):
        cap_lines = _wrap_all(spec["caption"], 36 if narrow else 150)
        ch = 30 + len(cap_lines) * 22
        out.append(f'<rect x="{pad}" y="{y}" width="{width - 2 * pad}" height="{ch}" rx="18" fill="#ffffff" fill-opacity=".85" '
                   f'stroke="#e6e0f7"/>')
        out.append(f'<circle cx="{pad + 34}" cy="{y + ch / 2}" r="15" fill="none" stroke="#6d28d9" stroke-width="2.2"/>'
                   f'<path d="M{pad + 34} {y + ch / 2 - 1}v8M{pad + 34} {y + ch / 2 - 6.5}v.5" stroke="#6d28d9" stroke-width="2.6" '
                   f'stroke-linecap="round"/>')
        cy = y + 15 + 17
        for ln in cap_lines:
            out.append(f'<text x="{pad + 62}" y="{cy}" font-size="{14.5 if narrow else 16}" font-style="italic" fill="{NAVY}">{_e(ln)}</text>')
            cy += 22
        y += ch + 10
    height = y + pad - 10
    bg = (f'<linearGradient id="{uid}-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6f3ff"/>'
          f'<stop offset=".55" stop-color="#f8f9ff"/><stop offset="1" stop-color="#eefaf7"/></linearGradient>'
          f'<linearGradient id="{uid}-bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7c3aed"/>'
          f'<stop offset="1" stop-color="#4338ca"/></linearGradient>'
          f'<filter id="{uid}-sh" x="-10%" y="-10%" width="120%" height="135%"><feDropShadow dx="0" dy="4" stdDeviation="5" '
          f'flood-color="#4c1d95" flood-opacity=".10"/></filter>')
    label = _e(spec.get("title", "Diagram"))
    cls = "dg-narrow" if narrow else "dg-wide"
    return (f'<svg class="dg-svg {cls}" viewBox="0 0 {width} {height}" role="img" aria-label="{label}" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="DM Sans, Arial, sans-serif"><defs>{bg}{"".join(defs)}</defs>'
            f'<rect x="0" y="0" width="{width}" height="{height}" rx="24" fill="url(#{uid}-bg)"/>{"".join(out)}</svg>')


def _wrap_all(text, width):
    words, lines, cur = str(text).split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return lines


def figure(spec):
    """The diagram as a <figure>: a wide version and a one-column phone version (CSS shows the right one).
    Title and caption are drawn inside the picture; the same text is repeated for screen readers."""
    steps = "; ".join(f'{lane["label"]}: ' + " → ".join(st[0] for st in lane["steps"]) for lane in spec["lanes"])
    text = " ".join(x for x in (spec.get("title", ""), steps + ".", spec.get("caption", "")) if x)
    return (f'<figure class="dg">{_svg(spec, 4, False)}{_svg(spec, 1, True)}'
            f'<figcaption class="sr-only">{_e(text)}</figcaption></figure>')
