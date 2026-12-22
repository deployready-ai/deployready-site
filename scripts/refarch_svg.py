"""SVG renderer for Toolkit reference architectures.

A reference architecture is plain data: layer containers, nodes (with an icon,
title, optional sub lines and badge pills) and connectors whose orthogonal
waypoints are given explicitly, so nothing overlaps or crosses. render(arch)
returns one 1920x1080 inline SVG. check(arch) asserts that every label fits its
box, so a long title fails the build instead of spilling over an edge.
"""
import html

e = html.escape
W, H = 1920, 1080

FONT = "Inter, 'Segoe UI', system-ui, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace"

INK, INK2, MUTED, RULE = "#0f172a", "#334155", "#64748b", "#e2e8f0"
KIND = {  # connector semantics (legend order)
    "sync":   {"color": "#1e293b", "dash": "",    "w": 1.8, "label": "Synchronous request / response", "proto": "HTTPS · gRPC · MCP"},
    "stream": {"color": "#0d9488", "dash": "",    "w": 2.6, "label": "Real-time media / token stream", "proto": "WebRTC · WebSocket · SSE"},
    "event":  {"color": "#d97706", "dash": "8 6", "w": 1.8, "label": "Async event publish / subscribe", "proto": "Kafka · Event Hubs"},
    "otlp":   {"color": "#64748b", "dash": "2 5", "w": 1.8, "label": "Non-blocking telemetry export", "proto": "OTLP"},
    "cancel": {"color": "#f0524a", "dash": "",    "w": 2.2, "label": "Barge-in / cancellation control", "proto": "control"},
}

# 24x24 stroke icons (lucide-style geometry, drawn here so the page has no icon dependency)
ICONS = {
    "app": '<rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>',
    "phone": '<path d="M5 3.5h3.2l1.6 4-2 1.4a11 11 0 0 0 7.3 7.3l1.4-2 4 1.6V19a1.6 1.6 0 0 1-1.7 1.6A16.5 16.5 0 0 1 3.4 5.2 1.6 1.6 0 0 1 5 3.5z"/>',
    "key": '<circle cx="8" cy="15" r="4"/><path d="M11 12l8.5-8.5M16 7l2.5 2.5M14 9l2 2"/>',
    "mic": '<rect x="9" y="2.5" width="6" height="11.5" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5v4M8.5 21.5h7"/>',
    "wave": '<path d="M2.5 12h2M6.5 8v8M10.5 4.5v15M14.5 7.5v9M18.5 10v4M21.5 12h0"/>',
    "vad": '<path d="M2.5 12h3l2-5 3 10 3-13 3 11 2-3h3"/>',
    "turn": '<path d="M4 7h11a4 4 0 0 1 0 8H8"/><path d="M11 12l-3 3 3 3"/><path d="M19 4v3"/>',
    "text": '<path d="M4 6h16M4 11h16M4 16h10"/><path d="M17 15l2 2 3-4"/>',
    "speaker": '<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 9a4.5 4.5 0 0 1 0 6M18 6.5a8 8 0 0 1 0 11"/>',
    "gateway": '<rect x="3" y="4" width="18" height="6" rx="1.5"/><rect x="3" y="14" width="18" height="6" rx="1.5"/><path d="M7 7h.01M7 17h.01M11 7h6M11 17h6"/>',
    "route": '<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.5 18h7M8 16.5L16 7.8"/>',
    "shield": '<path d="M12 2.8l7.5 3v5.7c0 4.6-3.2 8.3-7.5 9.7-4.3-1.4-7.5-5.1-7.5-9.7V5.8z"/><path d="M9 12l2.2 2.2L15.5 10"/>',
    "router": '<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="19" r="2.5"/><circle cx="12" cy="19" r="2.5"/><circle cx="19" cy="19" r="2.5"/><path d="M12 7.5v9M12 11l-6.2 5.6M12 11l6.2 5.6"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5.5 5.5"/>',
    "bolt": '<path d="M13 2.5L4.5 13.5H12l-1 8 8.5-11H12z"/>',
    "headset": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="13.5" width="4" height="6" rx="1.5"/><rect x="17" y="13.5" width="4" height="6" rx="1.5"/><path d="M19 19.5c0 1.5-1.5 2-4 2h-2"/>',
    "approve": '<rect x="4" y="3.5" width="16" height="17" rx="2"/><path d="M8 12l2.8 2.8L16 9.5"/>',
    "retry": '<path d="M20 12a8 8 0 1 1-2.3-5.7"/><path d="M20 3.5v5h-5"/>',
    "plug": '<path d="M9 2.5v5M15 2.5v5"/><path d="M6.5 7.5h11v3a5.5 5.5 0 0 1-11 0z"/><path d="M12 16v5.5"/>',
    "contract": '<path d="M14 2.5H6.5A1.5 1.5 0 0 0 5 4v16a1.5 1.5 0 0 0 1.5 1.5h11A1.5 1.5 0 0 0 19 20V7.5z"/><path d="M14 2.5v5h5M9.5 13l-2 2 2 2M14.5 13l2 2-2 2"/>',
    "cloud": '<path d="M7 18.5a4.5 4.5 0 0 1-.6-9 6 6 0 0 1 11.5 1.7A3.7 3.7 0 0 1 17.5 18.5z"/>',
    "db": '<ellipse cx="12" cy="5.5" rx="7.5" ry="3"/><path d="M4.5 5.5v13c0 1.7 3.4 3 7.5 3s7.5-1.3 7.5-3v-13M4.5 12c0 1.7 3.4 3 7.5 3s7.5-1.3 7.5-3"/>',
    "stream": '<path d="M2.5 8h13M2.5 16h13M15.5 5l3.5 3-3.5 3M15.5 13l3.5 3-3.5 3"/>',
    "trace": '<path d="M3 5h8M6 10h10M9 15h7M13 20h8"/>',
    "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "lock": '<rect x="4.5" y="10.5" width="15" height="10.5" rx="2"/><path d="M8 10.5V7a4 4 0 0 1 8 0v3.5"/>',
    "coin": '<circle cx="12" cy="12" r="8.5"/><path d="M14.8 9.2c-.6-.9-1.6-1.4-2.8-1.4-1.6 0-2.8.8-2.8 2.1 0 3 5.8 1.5 5.8 4.4 0 1.3-1.3 2.1-3 2.1-1.3 0-2.4-.5-3-1.5M12 6v1.8M12 16.4v1.8"/>',
    "cpu": '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5"/><path d="M9.5 2.5V6M14.5 2.5V6M9.5 18v3.5M14.5 18v3.5M2.5 9.5H6M2.5 14.5H6M18 9.5h3.5M18 14.5h3.5"/>',
    "graph": '<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M8.5 6h7M16.8 8.2l-3.6 7.6M7.2 8.2l3.6 7.6"/>',
}


def tw(text, size, weight=400, mono=False):
    """Rough rendered width in px, used only by check() to keep labels inside boxes."""
    if mono:
        return len(text) * size * 0.61
    k = 0.56 if weight >= 600 else 0.52
    return sum(size * (0.3 if c in " .,:;|il'·" else 0.66 if c.isupper() or c in "mwMW" else k) for c in text)


def pill_w(t):
    return tw(t, 10.5, mono=True) + 14


def icon(name, x, y, size, color):
    s = size / 24
    return (f'<g transform="translate({x},{y}) scale({s:.4f})" fill="none" stroke="{color}" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>')


def pills(items, x, y, accent, tint):
    out, cx = [], x
    for p in items:
        proto = p.startswith("~")
        t = p[1:] if proto else p
        w = pill_w(t)
        if proto:
            out.append(f'<rect x="{cx:.1f}" y="{y}" width="{w:.1f}" height="17" rx="8.5" fill="#fff" stroke="#cbd5e1"/>'
                       f'<text x="{cx + w / 2:.1f}" y="{y + 12.3}" text-anchor="middle" class="m" fill="{INK2}">{e(t)}</text>')
        else:
            out.append(f'<rect x="{cx:.1f}" y="{y}" width="{w:.1f}" height="17" rx="8.5" fill="{tint}"/>'
                       f'<text x="{cx + w / 2:.1f}" y="{y + 12.3}" text-anchor="middle" class="m" fill="{accent}">{e(t)}</text>')
        cx += w + 5
    return "".join(out)


def geom(n):
    """Box geometry shared by node_svg() and check(): icon tile, text block and pill rows."""
    x, y, h = n["x"], n["y"], n["h"]
    rows = (n["pills"] if isinstance(n["pills"][0], list) else [n["pills"]]) if n.get("pills") else []
    subs = n.get("sub", [])
    block = 18 + 16 * len(subs) + (6 + 17 + 22 * (len(rows) - 1) if rows else 0)
    top = y + max(6, (h - block) / 2)
    small = h < 90  # short boxes: a small tile beside the title, so pills can use the full width below it
    box = 24 if small else (26 if n.get("compact") else 32)
    tile_y = top - 3 if small else y + 10
    tx = x + 10 + box + 10
    pill_rows = []
    py = top + 18 + 16 * len(subs) + 6
    for r in rows:
        pill_rows.append((r, tx if py < tile_y + box + 3 else x + 12, py))
        py += 22
    return {"box": box, "isz": 16 if small else (18 if n.get("compact") else 20), "tile_y": tile_y, "top": top, "tx": tx, "rows": pill_rows, "block": block}


def node_svg(n, layer):
    x, y, w, h = n["x"], n["y"], n["w"], n["h"]
    acc, tint = layer["accent"], layer["tint"]
    g = geom(n)
    box, isz, ty, top, tx = g["box"], g["isz"], g["tile_y"], g["top"], g["tx"]
    out = [f'<g class="node" tabindex="0" data-id="{n["id"]}" role="img" aria-label="{e(n["title"])}">',
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#fff" stroke="{layer["line"]}" filter="url(#sh)"/>',
           f'<rect x="{x + 10}" y="{ty:.1f}" width="{box}" height="{box}" rx="{7 if box < 30 else 8}" fill="{tint}"/>',
           icon(n["icon"], x + 10 + (box - isz) / 2, round(ty + (box - isz) / 2, 1), isz, acc)]
    out.append(f'<text x="{tx}" y="{top + 14:.1f}" class="t{" ts" if n.get("compact") else ""}">{e(n["title"])}</text>')
    ly = top + 18 + 12
    for s in n.get("sub", []):
        out.append(f'<text x="{tx if not n.get("wide_sub") else x + 12}" y="{ly:.1f}" class="s">{e(s)}</text>')
        ly += 16
    for r, px, py in g["rows"]:
        out.append(pills(r, px, round(py, 1), acc, tint))
    if n.get("split"):  # a vertical rule inside one node (read | write)
        sx = n["split"]
        out.append(f'<path d="M{sx} {y + 8}V{y + h - 8}" stroke="{layer["line"]}" stroke-dasharray="4 4"/>')
    out.append("</g>")
    return "".join(out)


def path_d(pts, r=9):
    d = f"M{pts[0][0]} {pts[0][1]}"
    for i in range(1, len(pts) - 1):
        (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[i + 1]
        l1 = max(abs(x1 - x0), abs(y1 - y0))
        l2 = max(abs(x2 - x1), abs(y2 - y1))
        rr = min(r, l1 / 2, l2 / 2)
        ax = x1 - rr * (x1 > x0) + rr * (x1 < x0)
        ay = y1 - rr * (y1 > y0) + rr * (y1 < y0)
        bx = x1 + rr * (x2 > x1) - rr * (x2 < x1)
        by = y1 + rr * (y2 > y1) - rr * (y2 < y1)
        d += f"L{ax} {ay}Q{x1} {y1} {bx} {by}"
    d += f"L{pts[-1][0]} {pts[-1][1]}"
    return d


def edge_svg(ed):
    k = KIND[ed["kind"]]
    ends = f'marker-end="url(#m-{ed["kind"]})"'
    if ed.get("bidir"):
        ends += f' marker-start="url(#m-{ed["kind"]}-s)"'
    dash = f' stroke-dasharray="{k["dash"]}"' if k["dash"] else ""
    hop = f' data-hop="{ed["hop"]}"' if ed.get("hop") else ""
    out = [f'<g class="edge k-{ed["kind"]}" data-a="{ed["a"]}" data-b="{ed["b"]}"{hop}>',
           f'<path d="{path_d(ed["pts"])}" fill="none" stroke="{k["color"]}" stroke-width="{k["w"]}"{dash} {ends}/>']
    for (lx, ly, text) in ed.get("labels", []):
        lw = tw(text, 10.5, mono=True) + 10
        out.append(f'<rect x="{lx - lw / 2:.1f}" y="{ly - 9}" width="{lw:.1f}" height="16" rx="4" fill="#F8FAFC"/>'
                   f'<text x="{lx}" y="{ly + 3}" text-anchor="middle" class="m" fill="{k["color"] if ed["kind"] != "sync" else INK2}">{e(text)}</text>')
    if ed.get("hop"):
        hx, hy = ed["badge"]
        fill = "#0f172a" if ed["kind"] != "stream" else "#0f766e"
        out.append(f'<g class="hop"><circle cx="{hx}" cy="{hy}" r="10.5" fill="{fill}" stroke="#fff" stroke-width="2"/>'
                   f'<text x="{hx}" y="{hy + 3.8}" text-anchor="middle" class="hn">{ed["hop"]}</text></g>')
    out.append("</g>")
    return "".join(out)


def layer_svg(L):
    x, y, w, h = L["x"], L["y"], L["w"], L["h"]
    out = [f'<g class="layer" data-layer="{L["n"]}">',
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{L["tint"]}" fill-opacity="0.55" stroke="{L["line"]}"/>',
           f'<rect x="{x + 16}" y="{y}" width="{min(120, w - 32)}" height="3.5" rx="1.75" fill="{L["accent"]}"/>',
           f'<rect x="{x + 16}" y="{y + 14}" width="24" height="18" rx="5" fill="{L["accent"]}"/>',
           f'<text x="{x + 28}" y="{y + 27}" text-anchor="middle" class="ln">{L["n"]:02d}</text>',
           f'<text x="{x + 48}" y="{y + 28}" class="lh" fill="{L["accent"]}">{e(L["name"].upper())}</text>']
    if L.get("note"):
        out.append(f'<text x="{x + w - 16}" y="{y + 28}" text-anchor="end" class="m" fill="{MUTED}">{e(L["note"])}</text>')
    out.append("</g>")
    return "".join(out)


def markers():
    out = []
    for k, v in KIND.items():
        c = v["color"]
        out.append(f'<marker id="m-{k}" viewBox="0 0 10 10" refX="8.6" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                   f'<path d="M0 0.8L9.2 5 0 9.2z" fill="{c}"/></marker>')
        out.append(f'<marker id="m-{k}-s" viewBox="0 0 10 10" refX="8.6" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                   f'<path d="M0 0.8L9.2 5 0 9.2z" fill="{c}"/></marker>')
    return "".join(out)


def legend_svg(x, y, w, h, has_cancel, cancel_label=None):
    out = [f'<g class="legend"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#fff" stroke="{RULE}" filter="url(#sh)"/>',
           f'<text x="{x + 18}" y="{y + 28}" class="lh" fill="{INK2}">LEGEND</text>']
    ly = y + 50
    for k, v in KIND.items():  # 30 px per row so six rows fit the band height
        if k == "cancel" and not has_cancel:
            continue
        dash = f' stroke-dasharray="{v["dash"]}"' if v["dash"] else ""
        ms = f' marker-start="url(#m-{k}-s)"' if k == "stream" else ""
        out.append(f'<path d="M{x + 18} {ly}H{x + 66}" stroke="{v["color"]}" stroke-width="{v["w"]}"{dash} marker-end="url(#m-{k})"{ms}/>'
                   f'<text x="{x + 78}" y="{ly - 3}" class="lg">{e(cancel_label if k == "cancel" and cancel_label else v["label"])}</text>'
                   f'<text x="{x + 78}" y="{ly + 10}" class="m" fill="{MUTED}">{e(v["proto"])}</text>')
        ly += 30
    out.append(f'<circle cx="{x + 42}" cy="{ly}" r="10.5" fill="#0f172a"/><text x="{x + 42}" y="{ly + 3.8}" text-anchor="middle" class="hn">1</text>'
               f'<text x="{x + 78}" y="{ly - 3}" class="lg">Happy-path hop, in order</text>'
               f'<text x="{x + 78}" y="{ly + 10}" class="m" fill="{MUTED}">see the hop table below</text></g>')
    return "".join(out)


def waterfall_svg(wf):
    x, y, w = wf["x"], wf["y"], wf["w"]
    label_w, total, unit = 190, wf["total"], wf.get("unit", "ms")
    bx, bw = x + label_w, w - label_w - 70
    out = [f'<g class="wf"><text x="{x}" y="{y}" class="m" fill="{INK2}">{e(wf["title"])}</text>']
    # axis ticks
    for t in wf["ticks"]:
        tx = bx + bw * t / total
        out.append(f'<path d="M{tx:.1f} {y + 10}V{y + 14 + 18 * len(wf["spans"])}" stroke="{RULE}"/>'
                   f'<text x="{tx:.1f}" y="{y + 26 + 18 * len(wf["spans"])}" text-anchor="middle" class="m" fill="{MUTED}">{t} {unit}</text>')
    ry = y + 16
    for span in wf["spans"]:
        name, start, dur, color, opt = span[:5]
        tag = span[5] if len(span) > 5 else f'{"+" if opt else ""}{dur} {unit}'
        sx, sw = bx + bw * start / total, max(3, bw * dur / total)
        out.append(f'<text x="{x}" y="{ry + 11}" class="m" fill="{INK2}">{e(name)}</text>')
        dash = ' stroke-dasharray="3 3" fill-opacity="0.25"' if opt else ""
        out.append(f'<rect x="{sx:.1f}" y="{ry + 2}" width="{sw:.1f}" height="12" rx="3" fill="{color}" stroke="{color}"{dash}/>')
        out.append(f'<text x="{sx + sw + 6:.1f}" y="{ry + 12}" class="m" fill="{MUTED}">{e(tag)}</text>')
        ry += 18
    out.append("</g>")
    return "".join(out)


def render(arch, mode):
    A = arch["modes"][mode]
    layers = {L["key"]: L for L in A["layers"]}
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" class="ra-svg" data-mode="{mode}" '
           f'role="img" aria-labelledby="t-{mode} d-{mode}">',
           f'<title id="t-{mode}">{e(A["title"])}</title><desc id="d-{mode}">{e(A["desc"])}</desc>',
           "<defs>",
           '<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="#cbd5e1"/></pattern>',
           '<filter id="sh" x="-10%" y="-10%" width="120%" height="140%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0f172a" flood-opacity="0.08"/></filter>',
           markers(),
           f"<style>.t{{font:600 14.5px {FONT};fill:{INK}}}.ts{{font-size:13px}}.s{{font:400 12px {FONT};fill:#475569}}"
           f".m{{font:500 10.5px {MONO}}}.hn{{font:700 11px {FONT};fill:#fff}}.ln{{font:700 11px {MONO};fill:#fff}}"
           f".lh{{font:700 12px {FONT};letter-spacing:1.1px}}.lg{{font:600 12.5px {FONT};fill:{INK}}}"
           f".h1{{font:700 30px {FONT};fill:{INK};letter-spacing:-0.4px}}.h2{{font:500 13px {MONO};fill:{MUTED}}}</style>",
           "</defs>",
           f'<rect width="{W}" height="{H}" fill="#F8FAFC"/><rect width="{W}" height="{H}" fill="url(#dots)" opacity="0.7"/>',
           f'<text x="40" y="58" class="h1">{e(A["title"])}</text>',
           f'<text x="40" y="86" class="h2">{e(A["subtitle"])}</text>',
           f'<text x="{W - 40}" y="58" text-anchor="end" class="lg" fill="{INK2}">DeployReady Toolkit</text>',
           f'<text x="{W - 40}" y="86" text-anchor="end" class="h2">{e(A["version"])}</text>']
    for L in A["layers"]:
        out.append(layer_svg(L))
    for extra in A.get("extras", []):
        out.append(extra)
    out.append('<g class="edges">')
    order = {"otlp": 0, "event": 1, "sync": 2, "stream": 3, "cancel": 4}
    for ed in sorted(A["edges"], key=lambda d: order[d["kind"]]):
        out.append(edge_svg(ed))
    out.append("</g>")
    for n in A["nodes"]:
        out.append(node_svg(n, layers[n["layer"]]))
    out.append(waterfall_svg(A["waterfall"]))
    lg = A["legend"]
    out.append(legend_svg(lg["x"], lg["y"], lg["w"], lg["h"], any(d["kind"] == "cancel" for d in A["edges"]), A.get("cancel_label")))
    out.append("</svg>")
    svg = "".join(out)
    # both modes sit in one page: give each its own filter, pattern and marker ids
    for i in ("sh", "dots"):
        svg = svg.replace(f'id="{i}"', f'id="{mode}-{i}"').replace(f"url(#{i})", f"url(#{mode}-{i})")
    return svg.replace('id="m-', f'id="{mode}-m-').replace("url(#m-", f"url(#{mode}-m-")


def check(arch):
    for mode, A in arch["modes"].items():
        ids = {n["id"] for n in A.get("all_nodes", A["nodes"])}
        for n in A["nodes"]:
            g = geom(n)
            size = 13 if n.get("compact") else 14.5
            avail = n["w"] - (g["tx"] - n["x"]) - 10
            assert tw(n["title"], size, 600) <= avail, f"{mode}: title too long in {n['id']} ({tw(n['title'], size, 600):.0f} > {avail})"
            for s in n.get("sub", []):
                sub_avail = n["w"] - 24 if n.get("wide_sub") else avail
                assert tw(s, 12) <= sub_avail, f"{mode}: sub line too long in {n['id']}: {s!r}"
            for r, px, _ in g["rows"]:
                used = sum(pill_w(p.lstrip("~")) + 5 for p in r) - 5
                assert px + used <= n["x"] + n["w"] - 10, f"{mode}: pills overflow in {n['id']}"
            assert n["h"] >= g["block"] + 12, f"{mode}: node {n['id']} too short"
        for ed in A["edges"]:
            assert ed["a"] in ids and ed["b"] in ids, f"{mode}: edge {ed} names an unknown node"
            for (p, q) in zip(ed["pts"], ed["pts"][1:]):
                assert p[0] == q[0] or p[1] == q[1], f"{mode}: diagonal segment in {ed['a']}->{ed['b']}"
        hops = sorted(d["hop"] for d in A["edges"] if d.get("hop"))
        assert hops == list(range(1, len(hops) + 1)), f"{mode}: hops not 1..n: {hops}"
