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
Each diagram is drawn twice: four steps per row for wide screens and two per row for phones;
CSS shows the right one. All text stays real text, so search engines and screen readers can read it.
"""
import html
import itertools

_ids = itertools.count(1)

INK, TEAL, RED, MUTED, RULE = "#1c2530", "#0f766e", "#b91c1c", "#6b7280", "#d9d3c7"
TONES = {"neutral": (INK, "#ffffff", "#f4f1ea"), "good": (TEAL, "#ffffff", "#e8f3ef"), "bad": (RED, "#ffffff", "#f9ecec")}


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
    bw, bh = (220, 96) if narrow else (200, 88)
    gap, pad, lane_gap, label_h = 46, 16, 26, 30
    t_size, s_size = (16, 14) if narrow else (14, 12.5)
    chars = 24 if narrow else 27
    width = pad * 2 + cols * bw + (cols - 1) * gap
    out, y = [], pad
    for li, lane in enumerate(spec["lanes"]):
        stroke, fill, band = TONES.get(lane.get("tone", "neutral"), TONES["neutral"])
        steps = lane["steps"]
        rows = [steps[i:i + cols] for i in range(0, len(steps), cols)]
        lane_h = label_h + len(rows) * bh + (len(rows) - 1) * gap
        out.append(f'<rect x="{pad / 2}" y="{y - 6}" width="{width - pad}" height="{lane_h + 12}" rx="4" fill="{band}"/>')
        out.append(f'<text x="{pad}" y="{y + 15}" font-size="{s_size}" font-weight="700" letter-spacing="1" fill="{stroke}">'
                   f'{_e(lane["label"].upper())}</text>')
        top = y + label_h
        for r, row in enumerate(rows):
            ry = top + r * (bh + gap)
            for c, (title, sub) in enumerate(row):
                x = pad + c * (bw + gap)
                out.append(f'<rect x="{x}" y="{ry}" width="{bw}" height="{bh}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
                out.append(f'<rect x="{x}" y="{ry}" width="4" height="{bh}" fill="{stroke}"/>')
                ty = ry + 24
                for line in _wrap(title, chars - 2)[:2]:
                    out.append(f'<text x="{x + 14}" y="{ty}" font-size="{t_size}" font-weight="700" fill="{INK}">{_e(line)}</text>')
                    ty += t_size + 4
                for line in _wrap(sub, chars):
                    if ty > ry + bh - 6:
                        break
                    out.append(f'<text x="{x + 14}" y="{ty}" font-size="{s_size}" fill="{MUTED}">{_e(line)}</text>')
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
    steps = "; ".join(f'{lane["label"]}: ' + " → ".join(t for t, _ in lane["steps"]) for lane in spec["lanes"])
    title = f'<p class="dg-title">{_e(spec["title"])}</p>' if spec.get("title") else ""
    cap = f'<figcaption>{_e(spec["caption"])}</figcaption>' if spec.get("caption") else ""
    return (f'<figure class="dg">{title}{_svg(spec, 4, False)}{_svg(spec, 2, True)}{cap}'
            f'<p class="sr-only">{_e(steps)}</p></figure>')
