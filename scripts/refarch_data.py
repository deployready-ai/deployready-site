"""Toolkit reference architectures: layout, components and the spec tables under each diagram.

Coordinates are on a 1920x1080 canvas. Each architecture has one or more modes
(here: the voice agent, and the same system with the speech pipeline collapsed
for text). Connector waypoints are explicit and orthogonal; refarch_svg.check()
fails the build if a label overflows or a segment goes diagonal.
"""

LAYER_STYLE = {
    "edge":  {"n": 1, "name": "Client edge",          "accent": "#2563eb", "tint": "#eff6ff", "line": "#bfdbfe"},
    "gw":    {"n": 2, "name": "Gateway & security",   "accent": "#7c3aed", "tint": "#f5f3ff", "line": "#ddd6fe"},
    "speech": {"n": 3, "name": "Speech pipeline",     "accent": "#0d9488", "tint": "#f0fdfa", "line": "#99f6e4"},
    "orch":  {"n": 4, "name": "Agent runtime",        "accent": "#4f46e5", "tint": "#eef2ff", "line": "#c7d2fe"},
    "mem":   {"n": 5, "name": "Memory, state & event backbone", "accent": "#15803d", "tint": "#f0fdf4", "line": "#bbf7d0"},
    "tools": {"n": 6, "name": "Tools & integrations", "accent": "#c2410c", "tint": "#fff7ed", "line": "#fed7aa"},
    "obs":   {"n": 7, "name": "Observability, evals & governance", "accent": "#475569", "tint": "#f1f5f9", "line": "#cbd5e1"},
}

MAIN_Y, MAIN_H = 272, 550          # five main columns
BB = (40, 104, 1840, 148)          # backbone strip (x, y, w, h)
BAND = (40, 846, 1490, 216)        # observability band
LEGEND = {"x": 1550, "y": 846, "w": 330, "h": 216}
PIPE_Y, PIPE_H = 116, 36


def layer(key, x, w, y=MAIN_Y, h=MAIN_H, note=None):
    d = dict(LAYER_STYLE[key], key=key, x=x, y=y, w=w, h=h)
    if note:
        d["note"] = note
    return d


def N(id, layer, x, y, w, h, icon, title, sub=None, pills=None, **kw):
    d = {"id": id, "layer": layer, "x": x, "y": y, "w": w, "h": h, "icon": icon, "title": title}
    if sub:
        d["sub"] = sub
    if pills:
        d["pills"] = pills
    d.update(kw)
    return d


def E(kind, a, b, pts, hop=None, badge=None, bidir=False, labels=None):
    d = {"kind": kind, "a": a, "b": b, "pts": pts, "bidir": bidir}
    if hop:
        d["hop"], d["badge"] = hop, badge
    if labels:
        d["labels"] = labels
    return d


def pipe(x0, x1):
    """The event bus drawn as a horizontal stream inside the backbone strip."""
    y, h = PIPE_Y, PIPE_H
    chips, cx = [], x0 + 150
    for t in ["sense", "understand", "action", "audit"]:
        w = len(t) * 6.4 + 18
        chips.append(f'<rect x="{cx:.0f}" y="{y + 9}" width="{w:.0f}" height="18" rx="9" fill="#fff" stroke="#f59e0b"/>'
                     f'<text x="{cx + w / 2:.0f}" y="{y + 21.5}" text-anchor="middle" class="m" fill="#b45309">{t}</text>')
        cx += w + 8
    return (f'<g class="pipe"><rect x="{x0}" y="{y}" width="{x1 - x0}" height="{h}" rx="18" fill="#fffbeb" stroke="#f59e0b"/>'
            f'<ellipse cx="{x1 - 18}" cy="{y + h / 2}" rx="8" ry="{h / 2 - 3}" fill="#fef3c7" stroke="#f59e0b"/>'
            f'<g transform="translate({x0 + 14},{y + 7}) scale(0.92)" fill="none" stroke="#b45309" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M2.5 8h13M2.5 16h13M15.5 5l3.5 3-3.5 3M15.5 13l3.5 3-3.5 3"/></g>'
            f'<text x="{x0 + 44}" y="{y + 23}" class="lg" fill="#92400e">Event bus</text>'
            + "".join(chips) +
            f'<text x="{cx + 14:.0f}" y="{y + 22}" class="m" fill="#92400e">Kafka · Event Hubs · key = session_id · consumers: CRM sync · analytics · eval sampler · audit sink</text></g>')


def schema_text():
    lines = ["event {type, tenant_id, session_id,", "       trace_id, ts, payload}", "type: sense|understand|action|audit",
             "at-least-once; consumers dedupe"]
    return "".join(f'<text x="60" y="{170 + i * 18}" class="m" fill="#166534">{l}</text>' for i, l in enumerate(lines))


def engine_note(x, y, lines=("stateful cyclic graph · checkpoint after every step", "loop cap 8 steps/turn · 2 tool retries · then escalate")):
    return (f'<g class="note"><g transform="translate({x},{y - 13}) scale(0.75)" fill="none" stroke="#4f46e5" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
            '<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M8.5 6h7M16.8 8.2l-3.6 7.6M7.2 8.2l3.6 7.6"/></g>'
            f'<text x="{x + 26}" y="{y}" class="m" fill="#3730a3">{lines[0]}</text>'
            f'<text x="{x + 26}" y="{y + 17}" class="m" fill="#3730a3">{lines[1]}</text></g>')


TEAL, VIOLET, INDIGO, GREEN, ORANGE = "#0d9488", "#7c3aed", "#4f46e5", "#15803d", "#c2410c"


def obs_nodes():
    return [
        N("otel", "obs", 60, 892, 260, 70, "trace", "OTel Collector", pills=["~OTLP", "GenAI semconv", "sampling"]),
        N("audit", "obs", 60, 974, 260, 70, "lock", "Audit log sink", pills=["WORM storage", "~append-only"]),
        N("cost", "obs", 1130, 880, 380, 54, "coin", "Token & cost metering", compact=True, pills=["Langfuse", "~per tenant", "~per turn"]),
        N("evals", "obs", 1130, 942, 380, 54, "eye", "Online safety & quality evals", compact=True, pills=["Arize Phoenix", "~sampled turns"]),
        N("traces", "obs", 1130, 1004, 380, 54, "graph", "Trace store & SLO alerts", compact=True, pills=["Grafana Tempo", "~p95 alerts"]),
    ]


# ───────────────────────────── voice mode ─────────────────────────────
def voice():
    layers = [layer("edge", 40, 250), layer("gw", 326, 280), layer("speech", 642, 360, note="voice only"),
              layer("orch", 1038, 470), layer("tools", 1544, 336),
              layer("mem", BB[0], BB[2], BB[1], BB[3]), layer("obs", BAND[0], BAND[2], BAND[1], BAND[3])]
    nodes = [
        # 1 client edge
        N("app", "edge", 56, 318, 218, 70, "app", "Web / mobile app", pills=["~HTTPS/SSE", "LiveKit SDK"]),
        N("token", "edge", 56, 528, 218, 70, "key", "Session token", pills=["~HTTPS", "JWT · 15 min"]),
        N("phone", "edge", 56, 664, 218, 70, "phone", "Phone (PSTN)", pills=["~SIP/RTP", "Twilio SIP"]),
        N("mic", "edge", 56, 746, 218, 56, "mic", "Mic & speaker", pills=["~WebRTC", "Opus 48 kHz"]),
        # 2 gateway
        N("aigw", "gw", 342, 318, 248, 100, "route", "AI gateway", sub=["Route, fall back, cache", "Meter tokens per tenant"], pills=["LiteLLM", "Envoy AI GW"]),
        N("guard", "gw", 342, 436, 248, 74, "shield", "Guardrails", sub=["PII + prompt injection"], pills=["Presidio PII", "~in + out"]),
        N("edgegw", "gw", 342, 528, 248, 70, "gateway", "Edge API gateway", pills=["~HTTPS", "JWT auth", "rate limit"]),
        # 3 speech
        N("tts", "speech", 682, 350, 280, 56, "speaker", "Streaming TTS", pills=["Cartesia", "ElevenLabs", "~WebSocket"]),
        N("turn", "speech", 682, 430, 280, 64, "turn", "Turn-taking & barge-in", pills=["turn detector", "resume buffer"]),
        N("stt", "speech", 682, 518, 280, 56, "text", "Streaming STT", pills=["Deepgram", "~WebSocket", "partials"]),
        N("vad", "speech", 682, 598, 280, 56, "vad", "Voice activity (VAD)", pills=["Silero VAD", "~20 ms frames"]),
        N("media", "speech", 682, 678, 280, 128, "wave", "Media edge (SFU)", sub=["Joins the room, echo cancel,", "jitter buffer, recording"],
          pills=[["LiveKit", "Pipecat"], ["~WebRTC", "~SIP/RTP"]]),
        # 4 agent runtime
        N("sup", "orch", 1062, 350, 412, 150, "router", "Supervisor / router", sub=["Classifies intent, picks a worker,", "streams the reply, owns the turn"],
          pills=[["LangGraph", "~state graph"], ["fast model · voice turns", "frontier · planning"]]),
        N("esc", "orch", 1062, 530, 132, 80, "headset", "Escalation", compact=True, wide_sub=True, sub=["Hands to a human"], pills=["warm transfer"]),
        N("act", "orch", 1202, 530, 132, 80, "bolt", "Action", compact=True, wide_sub=True, sub=["Does the task"], pills=["booking, CRM"]),
        N("ret", "orch", 1342, 530, 132, 80, "search", "Retrieval", compact=True, wide_sub=True, sub=["Grounds answers"], pills=["hybrid search"]),
        N("retry", "orch", 1062, 640, 200, 90, "retry", "Retry & breaker", sub=["Bounded, then escalate"], pills=["max 2 retries", "breaker"]),
        N("hitl", "orch", 1276, 640, 198, 90, "approve", "Approval gate", sub=["Pauses before writes"], pills=["LangGraph interrupt"]),
        # 6 tools
        N("saas", "tools", 1564, 350, 296, 80, "cloud", "SaaS / ERP APIs", sub=["CRM, booking, billing, ERP"], pills=["~HTTPS", "OAuth 2.1"]),
        N("read", "tools", 1564, 470, 142, 120, "contract", "Read tools", compact=True, wide_sub=True, sub=["lookup, search", "no side effects"], pills=["readOnlyHint"]),
        N("write", "tools", 1718, 470, 142, 120, "contract", "Write tools", compact=True, wide_sub=True, sub=["book, refund", "idempotency key"], pills=["approval token"]),
        N("mcp", "tools", 1564, 630, 296, 130, "plug", "MCP gateway & registry",
          sub=["Allow-list per tenant and agent", "Validates JSON Schema in + out", "Idempotency keys on writes"], pills=["MCP", "~Streamable HTTP"]),
        # 5 backbone stores
        N("sor", "mem", 1240, 172, 140, 70, "db", "Records DB", compact=True, pills=["Postgres", "~read"]),
        N("ckpt", "mem", 1392, 172, 140, 70, "db", "Checkpoints", compact=True, pills=["Redis", "~TTL 24h"]),
        N("vec", "mem", 1560, 172, 170, 70, "db", "Vector memory", compact=True, pills=["pgvector", "~long-term"]),
        N("bus", "mem", 520, PIPE_Y, 1346, PIPE_H, "stream", "Event bus", hidden=True),
    ] + obs_nodes()
    edges = [
        E("sync", "app", "token", [(165, 388), (165, 528)], labels=[(165, 458, "on load")]),
        E("sync", "token", "edgegw", [(274, 563), (342, 563)], hop=1, badge=(308, 563)),
        E("stream", "mic", "media", [(274, 774), (682, 774)], hop=2, badge=(308, 774), bidir=True, labels=[(470, 774, "WebRTC · Opus")]),
        E("stream", "phone", "media", [(274, 699), (682, 699)], bidir=True, labels=[(470, 699, "SIP trunk · RTP")]),
        E("sync", "media", "vad", [(822, 678), (822, 654)], hop=3, badge=(846, 666)),
        E("sync", "vad", "stt", [(822, 598), (822, 574)], hop=4, badge=(846, 586)),
        E("sync", "stt", "turn", [(822, 518), (822, 494)], hop=5, badge=(846, 506)),
        E("sync", "turn", "sup", [(962, 446), (1062, 446)], hop=6, badge=(1004, 446)),
        E("sync", "sup", "ckpt", [(1440, 350), (1440, 242)], hop=7, badge=(1440, 326), bidir=True),
        E("sync", "sup", "sor", [(1340, 350), (1340, 242)], bidir=True),
        E("sync", "sup", "esc", [(1128, 500), (1128, 530)], bidir=True),
        E("sync", "sup", "act", [(1268, 500), (1268, 530)], bidir=True),
        E("sync", "sup", "ret", [(1408, 500), (1408, 530)], bidir=True),
        E("sync", "ret", "vec", [(1474, 570), (1490, 570), (1490, 262), (1645, 262), (1645, 242)], hop=8, badge=(1490, 420)),
        E("sync", "sup", "aigw", [(1062, 362), (1020, 362), (1020, 330), (590, 330)], hop=9, badge=(906, 330), bidir=True, labels=[(740, 330, "HTTPS · SSE tokens")]),
        E("sync", "act", "hitl", [(1310, 610), (1310, 640)]),
        E("sync", "hitl", "mcp", [(1474, 685), (1564, 685)], hop=10, badge=(1519, 685)),
        E("sync", "mcp", "read", [(1635, 630), (1635, 590)]),
        E("sync", "mcp", "write", [(1789, 630), (1789, 590)]),
        E("sync", "read", "saas", [(1635, 470), (1635, 430)]),
        E("sync", "write", "saas", [(1789, 470), (1789, 430)]),
        E("stream", "sup", "tts", [(1062, 384), (962, 384)], hop=11, badge=(1004, 384)),
        E("stream", "tts", "media", [(682, 378), (662, 378), (662, 666), (700, 666), (700, 678)], hop=12, badge=(662, 520)),
        # barge-in control path
        E("cancel", "vad", "turn", [(962, 626), (982, 626), (982, 482), (962, 482)]),
        E("cancel", "turn", "tts", [(920, 430), (920, 406)]),
        E("cancel", "turn", "sup", [(962, 464), (1062, 464)]),
        # events
        E("event", "aigw", "bus", [(574, 318), (574, PIPE_Y + PIPE_H)]),
        E("event", "sup", "bus", [(1074, 350), (1074, 330), (1046, 330), (1046, PIPE_Y + PIPE_H)]),
        E("event", "saas", "bus", [(1845, 350), (1845, PIPE_Y + PIPE_H)]),
        # telemetry
        E("otlp", "app", "otel", [(165, 822), (165, 846)]),
        E("otlp", "edgegw", "otel", [(466, 822), (466, 846)]),
        E("otlp", "media", "otel", [(822, 822), (822, 846)]),
        E("otlp", "sup", "otel", [(1268, 822), (1268, 846)]),
        E("otlp", "mcp", "otel", [(1556, 822), (1556, 834), (1520, 834), (1520, 846)]),
    ]
    return {
        "label": "Voice agent",
        "title": "Real-Time Voice AI Agent: Reference Architecture",
        "subtitle": "left-to-right data flow · hops 1–12 = one spoken turn · coral = barge-in control path",
        "version": "v1.0 · checked 21 Dec 2026",
        "desc": ("Seven-layer reference architecture for a real-time voice AI agent: client edge, gateway and security, "
                 "speech pipeline, agent runtime, memory and event backbone, MCP tools, and an observability band."),
        "layers": layers, "nodes": [n for n in nodes if not n.get("hidden")], "all_nodes": nodes, "edges": edges,
        "extras": [pipe(520, 1866), schema_text(), engine_note(1066, 774)],
        "legend": LEGEND,
        "waterfall": {"x": 430, "y": 884, "w": 680, "total": 900, "ticks": [0, 200, 400, 600, 800],
                      "title": "one voice turn · t0 = caller stops talking · same trace_id on every span",
                      "spans": [("audio.uplink", 0, 30, TEAL, False), ("turn.end_of_speech", 30, 200, TEAL, False),
                                ("stt.finalize", 230, 80, TEAL, False), ("agent.step", 310, 40, INDIGO, False),
                                ("llm.ttft (fast model)", 350, 300, VIOLET, False), ("mcp.tool_call", 350, 300, ORANGE, True),
                                ("tts.first_byte", 650, 100, TEAL, False), ("audio.downlink", 750, 50, TEAL, False)]},
    }


# ───────────────────────────── text-only mode ─────────────────────────────
def text():
    layers = [layer("edge", 40, 300), layer("gw", 380, 340), layer("orch", 760, 600),
              layer("tools", 1400, 480),
              layer("mem", BB[0], BB[2], BB[1], BB[3]), layer("obs", BAND[0], BAND[2], BAND[1], BAND[3])]
    nodes = [
        N("app", "edge", 56, 318, 268, 70, "app", "Web / mobile chat", pills=["~HTTPS + SSE", "~WebSocket"]),
        N("token", "edge", 56, 408, 268, 70, "key", "Session token", pills=["~HTTPS", "JWT · 15 min"]),
        N("chat", "edge", 56, 498, 268, 70, "text", "Slack / Teams / email", pills=["~webhooks", "signed payloads"]),
        N("edgegw", "gw", 396, 318, 308, 250, "gateway", "Edge API gateway",
          sub=["Verifies the JWT, sets tenant_id", "Per-tenant rate limits and quotas", "Starts the trace (traceparent)", "Holds the SSE stream to the client"],
          pills=[["~HTTPS", "JWT auth", "rate limit"], ["Envoy", "~WAF"]]),
        N("aigw", "gw", 396, 590, 308, 100, "route", "AI gateway", sub=["Route, fall back, semantic cache", "Meter tokens per tenant"], pills=["LiteLLM", "Envoy AI GW"]),
        N("guard", "gw", 396, 710, 308, 74, "shield", "Guardrails", sub=["PII + prompt injection, in and out"], pills=["Presidio PII", "~in + out"]),
        N("sup", "orch", 800, 350, 520, 150, "router", "Supervisor / router", sub=["Classifies intent, picks a worker,", "streams the reply, owns the turn"],
          pills=[["LangGraph", "~state graph"], ["fast model · routing", "frontier model · planning"]]),
        N("esc", "orch", 800, 530, 168, 80, "headset", "Escalation", compact=True, wide_sub=True, sub=["Hands to a human"], pills=["ticket + summary"]),
        N("act", "orch", 976, 530, 168, 80, "bolt", "Action", compact=True, wide_sub=True, sub=["Does the task"], pills=["booking, CRM"]),
        N("ret", "orch", 1152, 530, 168, 80, "search", "Retrieval", compact=True, wide_sub=True, sub=["Grounds answers"], pills=["hybrid search"]),
        N("retry", "orch", 800, 640, 250, 90, "retry", "Retry & breaker", sub=["Bounded, then escalate"], pills=["max 2 retries", "breaker"]),
        N("hitl", "orch", 1064, 640, 256, 90, "approve", "Approval gate", sub=["Pauses before writes"], pills=["LangGraph interrupt"]),
        N("saas", "tools", 1420, 350, 440, 80, "cloud", "SaaS / ERP APIs", sub=["CRM, booking, billing, ERP"], pills=["~HTTPS", "OAuth 2.1"]),
        N("read", "tools", 1420, 470, 214, 120, "contract", "Read tools", compact=True, wide_sub=True, sub=["lookup, search", "no side effects"], pills=["readOnlyHint"]),
        N("write", "tools", 1646, 470, 214, 120, "contract", "Write tools", compact=True, wide_sub=True, sub=["book, refund", "idempotency key"], pills=["approval token"]),
        N("mcp", "tools", 1420, 630, 440, 130, "plug", "MCP gateway & registry",
          sub=["Allow-list per tenant and agent", "Validates JSON Schema in + out", "Idempotency keys on writes"], pills=["MCP", "~Streamable HTTP"]),
        N("sor", "mem", 1040, 172, 140, 70, "db", "Records DB", compact=True, pills=["Postgres", "~read"]),
        N("ckpt", "mem", 1190, 172, 140, 70, "db", "Checkpoints", compact=True, pills=["Postgres", "~step"]),
        N("vec", "mem", 1420, 172, 170, 70, "db", "Vector memory", compact=True, pills=["pgvector", "~long-term"]),
        N("bus", "mem", 640, PIPE_Y, 1226, PIPE_H, "stream", "Event bus", hidden=True),
    ] + obs_nodes()
    edges = [
        E("sync", "token", "edgegw", [(324, 443), (396, 443)], hop=1, badge=(360, 443)),
        E("stream", "app", "edgegw", [(324, 353), (396, 353)], hop=2, badge=(360, 353), bidir=True),
        E("sync", "chat", "edgegw", [(324, 533), (396, 533)]),
        E("sync", "edgegw", "sup", [(704, 420), (800, 420)], hop=3, badge=(752, 420)),
        E("sync", "sup", "ckpt", [(1230, 350), (1230, 242)], hop=4, badge=(1230, 326), bidir=True),
        E("sync", "sup", "sor", [(1100, 350), (1100, 242)], bidir=True),
        E("sync", "sup", "esc", [(884, 500), (884, 530)], bidir=True),
        E("sync", "sup", "act", [(1060, 500), (1060, 530)], bidir=True),
        E("sync", "sup", "ret", [(1236, 500), (1236, 530)], bidir=True),
        E("sync", "ret", "vec", [(1320, 570), (1340, 570), (1340, 262), (1505, 262), (1505, 242)], hop=5, badge=(1340, 420)),
        E("sync", "sup", "aigw", [(800, 490), (784, 490), (784, 640), (704, 640)], hop=6, badge=(744, 640), bidir=True),
        E("sync", "act", "hitl", [(1100, 610), (1100, 640)]),
        E("sync", "hitl", "mcp", [(1320, 685), (1420, 685)], hop=7, badge=(1370, 685)),
        E("sync", "mcp", "read", [(1527, 630), (1527, 590)]),
        E("sync", "mcp", "write", [(1753, 630), (1753, 590)]),
        E("sync", "read", "saas", [(1527, 470), (1527, 430)]),
        E("sync", "write", "saas", [(1753, 470), (1753, 430)]),
        E("stream", "sup", "edgegw", [(800, 470), (704, 470)], hop=8, badge=(752, 470)),
        E("event", "edgegw", "bus", [(690, 318), (690, PIPE_Y + PIPE_H)]),
        E("event", "sup", "bus", [(812, 350), (812, 330), (768, 330), (768, PIPE_Y + PIPE_H)]),
        E("event", "saas", "bus", [(1845, 350), (1845, PIPE_Y + PIPE_H)]),
        E("otlp", "app", "otel", [(190, 822), (190, 846)]),
        E("otlp", "edgegw", "otel", [(550, 822), (550, 846)]),
        E("otlp", "sup", "otel", [(1060, 822), (1060, 846)]),
        E("otlp", "mcp", "otel", [(1420, 822), (1420, 846)]),
    ]
    return {
        "label": "Text-only",
        "title": "Text AI Agent: Reference Architecture",
        "subtitle": "same system with the speech pipeline collapsed · hops 1–8 = one chat turn",
        "version": "v1.0 · checked 21 Dec 2026",
        "desc": ("The same reference architecture with the speech pipeline collapsed for chat: client edge, gateway and security, "
                 "agent runtime, memory and event backbone, MCP tools, and an observability band."),
        "layers": layers, "nodes": [n for n in nodes if not n.get("hidden")], "all_nodes": nodes, "edges": edges,
        "extras": [pipe(640, 1866), schema_text(), engine_note(804, 774)],
        "legend": LEGEND,
        "waterfall": {"x": 430, "y": 884, "w": 680, "total": 1000, "ticks": [0, 250, 500, 750, 1000],
                      "title": "one chat turn · t0 = request reaches the edge · same trace_id on every span",
                      "spans": [("gateway.request", 0, 20, VIOLET, False), ("guardrails.input", 20, 60, VIOLET, False),
                                ("agent.step", 80, 40, INDIGO, False), ("retrieval.query", 120, 150, GREEN, False),
                                ("llm.ttft", 270, 500, VIOLET, False), ("mcp.tool_call", 270, 400, ORANGE, True),
                                ("guardrails.output", 770, 20, VIOLET, False), ("stream.first_chunk", 790, 10, TEAL, False)]},
    }


VOICE_AGENT = {
    "slug": "realtime-voice-ai-agent",
    "path": "/toolkits/reference-architectures/realtime-voice-ai-agent/",
    "seo_title": "Real-Time Voice AI Agent Reference Architecture (2027)",
    "seo_desc": ("A full reference architecture for a real-time voice AI agent: 7 layers, 12 numbered hops, latency budgets, "
                 "failure modes, fallbacks and production invariants."),
    "h1": "Real-Time Voice AI Agent: <em>reference architecture</em>",
    "lede": ("Every layer a production voice agent needs, from the caller's microphone to the MCP tool that books the appointment, "
             "with the latency budget for each hop, what fails and what takes over. Switch to text-only to see the same system without the speech pipeline."),
    "modes": {"voice": voice(), "text": text()},
    "hops": {
        "voice": [
            ("1", "Session token → Edge API gateway", "HTTPS", "The app swaps the user's login for a short-lived room token (JWT, 15 minutes). tenant_id is set here, from the verified token, never by the model."),
            ("2", "Mic & speaker ⇄ Media edge", "WebRTC (Opus)", "The client joins the media room. Audio flows both ways on one connection; phone callers arrive the same way over a SIP trunk."),
            ("3", "Media edge → VAD", "20 ms PCM frames", "Echo-cancelled frames go to voice activity detection, which marks speech start and speech end."),
            ("4", "VAD → Streaming STT", "WebSocket", "Speech frames stream to STT, which returns partial transcripts while the caller is still talking."),
            ("5", "STT → Turn-taking", "in-process", "The turn detector combines silence and the words so far to decide the caller has finished, not just paused."),
            ("6", "Turn-taking → Supervisor", "in-process", "The final utterance starts one agent turn. A trace_id is created for the turn here."),
            ("7", "Supervisor ⇄ Checkpoints", "Redis", "The graph loads session state (slots, history, pending approvals) and saves a checkpoint after every step."),
            ("8", "Retrieval worker → Vector memory", "SQL (pgvector)", "If the answer needs facts, the retrieval worker runs a hybrid search, time-boxed to 150 ms."),
            ("9", "Supervisor ⇄ AI gateway → model", "HTTPS + SSE", "The voice turn uses a fast model through the gateway, which applies guardrails, the semantic cache and fallback routing, and streams tokens back."),
            ("10", "Action → Approval gate → MCP", "MCP (Streamable HTTP)", "Write actions pause at the approval gate, then call a typed MCP tool with an idempotency key. Reads go straight through."),
            ("11", "Supervisor → Streaming TTS", "WebSocket", "Reply tokens stream to TTS clause by clause, so speech starts before the full reply exists."),
            ("12", "TTS → Media edge → speaker", "WebRTC", "Audio frames go back down the same WebRTC connection. Voice-to-voice target: under 800 ms at p50."),
        ],
        "text": [
            ("1", "Session token → Edge API gateway", "HTTPS", "The chat client exchanges the user's login for a short-lived JWT; the gateway sets tenant_id from it."),
            ("2", "Chat client ⇄ Edge API gateway", "HTTPS + SSE", "The message goes up as a POST; the reply streams back as server-sent events on the same request."),
            ("3", "Edge API gateway → Supervisor", "gRPC / HTTPS", "The gateway starts the trace (W3C traceparent) and hands the turn to the agent runtime."),
            ("4", "Supervisor ⇄ Checkpoints", "SQL", "Session state loads from the checkpoint store; every step writes a new checkpoint."),
            ("5", "Retrieval worker → Vector memory", "SQL (pgvector)", "Hybrid search for grounding facts, with a time budget."),
            ("6", "Supervisor ⇄ AI gateway → model", "HTTPS + SSE", "Chat can afford a larger model for planning; the gateway still routes, caches and falls back."),
            ("7", "Action → Approval gate → MCP", "MCP (Streamable HTTP)", "Same write path as voice: approval, then a typed tool call with an idempotency key."),
            ("8", "Supervisor → Edge API gateway → client", "SSE", "Tokens stream back through the gateway to the user, with output guardrails applied per chunk."),
        ],
    },
    "components": [
        ("Client edge", "Web / mobile app", "LiveKit client SDK", "WebRTC, HTTPS", "Network drops mid-turn → the SDK reconnects and the agent resumes from the last checkpoint instead of restarting the call."),
        ("Client edge", "Phone (PSTN)", "Twilio Elastic SIP Trunking", "SIP / RTP", "Carrier or trunk outage → a second trunk on a failover route; if both fail, play a callback message, never dead air."),
        ("Client edge", "Session token", "Your identity provider", "HTTPS, JWT", "Token expires mid-call → 15-minute tokens with silent refresh. No long-lived keys ever reach the client."),
        ("Gateway", "Edge API gateway", "Envoy or your cloud's API gateway", "HTTPS", "One tenant floods the system → per-tenant rate limits return 429 before any model or speech spend."),
        ("Gateway", "AI gateway", "LiteLLM or Envoy AI Gateway", "HTTPS, SSE", "Model provider errors or slow first tokens → automatic fallback to a second model or region; repeated FAQs come from the semantic cache."),
        ("Gateway", "Guardrails", "Microsoft Presidio + an injection classifier", "In-process", "Classifier unavailable → fail closed on write actions, fail open with logging on read-only answers."),
        ("Speech", "Media edge (SFU)", "LiveKit, or Pipecat with Daily", "WebRTC, SIP", "Media node lost → the client reconnects to another node and the turn replays from the checkpoint."),
        ("Speech", "Voice activity (VAD)", "Silero VAD", "20–30 ms frames", "Background noise triggers a false barge-in → the resume buffer continues the paused reply instead of dropping it."),
        ("Speech", "Turn-taking & barge-in", "LiveKit turn detector or Pipecat Smart Turn", "In-process", "The agent cuts callers off mid-thought → raise the end-of-turn threshold and log every cut-off as an eval sample."),
        ("Speech", "Streaming STT", "Deepgram", "WebSocket", "STT stalls or errors → switch to a backup STT provider on the next turn and ask the caller to repeat."),
        ("Speech", "Streaming TTS", "Cartesia or ElevenLabs", "WebSocket", "TTS slow to start → play a short pre-rendered filler line, then fall back to a second voice provider."),
        ("Agent runtime", "Supervisor / router", "LangGraph", "In-process", "The graph loops → hard cap of 8 steps per turn, then a scripted handoff."),
        ("Agent runtime", "Workers (retrieval, action, escalation)", "LangGraph sub-graphs", "In-process", "A worker fails → one bounded retry, then the supervisor apologises and escalates with a summary."),
        ("Agent runtime", "Approval gate", "LangGraph interrupt()", "In-process", "No approval in time → the write is cancelled, never auto-approved."),
        ("Agent runtime", "Retry & circuit breaker", "Gateway policy + client library", "—", "A downstream system is down → the breaker opens after repeated failures and the agent offers a callback instead of retrying forever."),
        ("Memory & events", "Checkpoints", "Redis (voice), Postgres (text)", "RESP / SQL", "Redis fails over → state rehydrates from the last durable checkpoint."),
        ("Memory & events", "Vector memory", "Postgres + pgvector", "SQL", "Slow search → retrieval is time-boxed and the agent answers without it, saying it will confirm by follow-up."),
        ("Memory & events", "Records DB", "Postgres", "SQL", "Replica lag → agent reads are advisory; every write goes through an MCP write tool."),
        ("Memory & events", "Event bus", "Kafka or Azure Event Hubs", "Kafka protocol", "Broker unavailable → events land in an outbox table and are relayed when the broker is back."),
        ("Tools", "MCP gateway & registry", "MCP servers over Streamable HTTP", "MCP (JSON-RPC over HTTPS)", "Arguments don't match the schema → a typed error the agent can read and correct, never a silent failure."),
        ("Tools", "Write tools", "Your MCP servers", "MCP", "A retry repeats a booking → the idempotency key turns the second call into a no-op that returns the first result."),
        ("Tools", "SaaS / ERP APIs", "CRM, booking, billing, ERP", "HTTPS, OAuth 2.1", "Third-party outage → breaker opens and the write is queued with a clear message to the customer."),
        ("Observability", "OTel Collector", "OpenTelemetry Collector", "OTLP", "Collector down → exporters drop spans and never block a turn."),
        ("Observability", "Traces, cost and evals", "Langfuse or Arize Phoenix, Grafana Tempo", "OTLP", "Quality drifts → sampled turns are scored online and alerts fire on eval scores as well as latency."),
        ("Observability", "Audit log sink", "Write-once (WORM) object storage", "—", "Audit write fails → page on-call; audit events also live on the bus until stored."),
    ],
    "budget": {
        "voice": [
            ("Network uplink + jitter buffer", "30 ms", "audio.uplink", "Callers far from the media edge. Run media nodes in the callers' region."),
            ("End-of-turn decision (VAD + turn detector)", "200 ms", "turn.end_of_speech", "Long fixed silence thresholds. Use a turn-detection model and tune per language."),
            ("STT finalisation", "80 ms", "stt.finalize", "Batch transcription endpoints. Use streaming STT with partial results."),
            ("Agent step (load state, route)", "40 ms", "agent.step", "State store in another region. Keep Redis next to the agent."),
            ("LLM time to first token", "300 ms", "llm.ttft", "A large model on the voice path, long prompts, no prompt caching. Keep the voice model small and the prompt cached."),
            ("TTS first byte", "100 ms", "tts.first_byte", "Waiting for whole sentences. Send text to TTS at clause boundaries."),
            ("Downlink + playout", "50 ms", "audio.downlink", "Large client buffers."),
            ("Total, voice to voice (p50)", "≈ 800 ms", "turn (root span)", "Any one hop over budget. Alert on the hop, not just the total."),
            ("Tool call, when one is needed", "+ up to 300 ms", "mcp.tool_call", "Slow backends. Speak a short filler line while the tool runs."),
            ("Barge-in: caller speaks → TTS silent", "< 150 ms", "bargein.stop", "TTS audio already queued on the client. Flush the client buffer, not just the server."),
        ],
        "text": [
            ("Edge gateway (auth, rate limit)", "20 ms", "gateway.request", "Token introspection over the network. Verify JWTs locally."),
            ("Input guardrails", "60 ms", "guardrails.input", "Running every check serially. Run PII and injection checks in parallel."),
            ("Agent step", "40 ms", "agent.step", "Cold state loads. Keep checkpoints close to the runtime."),
            ("Retrieval", "150 ms", "retrieval.query", "Unfiltered vector scans. Filter by tenant first; cap top-k."),
            ("LLM time to first token", "500 ms", "llm.ttft", "Prompts without caching; planning model used for simple turns."),
            ("First chunk to the user (p50)", "≈ 800 ms", "turn (root span)", "Any one hop over budget."),
        ],
    },
    "problems": [
        {"title": "Names are misheard or misspelled",
         "hear": "\u201cSiobhan\u201d is saved as \u201cShivon\u201d, \u201cSarah\u201d as \u201cSara\u201d, and the booking goes under the wrong name.",
         "why": "Names are rare words with many spellings. Phone audio is narrowband (8 kHz), so sounds like f/s and m/n blur, and speech-to-text picks the most common spelling it knows.",
         "fixes": [
             "Look the caller up before asking. Match caller ID or the account number to your records and confirm (\u201cAm I speaking with Siobhan?\u201d) instead of transcribing a name from scratch.",
             "Give the expected names to speech-to-text for that call: the customer's name, your staff and product names. Most streaming STT services accept a per-request list of key terms or a custom vocabulary.",
             "Use the word-level confidence score from STT. When it is low on a name, ask the caller to spell it, and accept \u201cS as in Sam\u201d style spelling.",
             "Spell the name back only when it matters (bookings, legal records), letter by letter, so the caller can correct one letter.",
             "Keep the raw transcript and the confirmed value as separate fields. Never let the model quietly \u201ccorrect\u201d a name.",
             "Send a text or email confirmation with the name on it, so a mistake is caught in writing before the appointment."]},
        {"title": "Email addresses come out wrong",
         "hear": "\u201cjohn dot smith at gmail dot com\u201d becomes \u201cjohnsmith@gmail.com\u201d or \u201cjohn.smith@g mail.com\u201d. B, D, P and V get mixed up.",
         "why": "A spoken email is a mix of letters, symbols and words that STT formats inconsistently, and single letters are the hardest thing to hear on a phone line.",
         "fixes": [
             "Don't collect it by voice if you can avoid it. If you already have the email, confirm it masked (\u201cthe one ending in gmail.com?\u201d). If you need a new one, text the caller a short link to type it.",
             "Collect it in two parts: the domain first, from a short list (gmail, outlook, yahoo, icloud or \u201csomething else\u201d), then the part before the @, spelled.",
             "Convert it with plain code, not the model: \u201cat\u201d to @, \u201cdot\u201d to a full stop, \u201cunderscore\u201d and \u201cdash\u201d to symbols. Then check the format and that the domain accepts mail (an MX record lookup) before saving it.",
             "Read it back in short chunks using a phonetic alphabet, and let the caller fix just one chunk.",
             "While a spelling field is active, lengthen the end-of-turn silence so pauses between letters don't end the caller's turn."]},
        {"title": "Numbers, dates and account IDs are wrong",
         "hear": "\u201cFifteen\u201d becomes \u201cfifty\u201d, \u201coh\u201d is not read as zero, and 03/04 is booked as the wrong month.",
         "why": "Numbers that sound alike, regional date formats and long digit strings spoken in groups are all easy to mishear.",
         "fixes": [
             "Turn on number and date formatting in your STT, then check every field with code: expected length, valid date, checksum where one exists.",
             "Read numbers back in groups (\u201c4 1 7, 5 5 0\u201d) and say dates with the day name (\u201cTuesday the 3rd of March\u201d).",
             "On phone calls, let callers type long numbers on the keypad (DTMF) instead of saying them.",
             "Never take card numbers through the model or transcripts. Hand off to a PCI-compliant payment line or keypad capture."]},
        {"title": "Long silences while the agent works out what the caller wants",
         "hear": "Two to four seconds of dead air after a harder question. Callers say \u201chello?\u201d, repeat themselves or hang up.",
         "why": "A large reasoning model on the voice path, long prompts, tool calls run one after another, or waiting for the full reply before speaking.",
         "fixes": [
             "Use two tiers. A fast model answers and routes every turn. Only hard requests go to a reasoning model, while the fast model says something useful straight away (\u201cLet me pull up your booking\u201d).",
             "Stream the reply into text-to-speech at clause boundaries, so the caller hears the first words while the rest is still being written.",
             "Cache the fixed part of the prompt (instructions and tool definitions) and keep the voice prompt short.",
             "Load likely data when the call starts (account, open orders, last ticket) from caller ID, and run independent tool calls in parallel.",
             "Start generating on the interim transcript when the turn detector is confident the caller has finished, and throw that draft away if the final transcript differs.",
             "Limit how long the model may reason on voice turns, and set a timeout that falls back to a safe reply or a callback offer.",
             "Track the gap from the end of the caller's speech to the agent's first audio on every turn, and alert on the slowest hop, not just the average."]},
        {"title": "The agent cuts callers off, or won't stop talking",
         "hear": "It replies while the caller pauses to think, or keeps talking after the caller interrupts.",
         "why": "A fixed silence timer can't tell thinking from finishing. Without echo cancellation the agent hears itself, and short words like \u201cuh-huh\u201d get treated as interruptions.",
         "fixes": [
             "Use a turn-detection model that reads the words as well as the silence, rather than a fixed timeout.",
             "Allow longer pauses when the question invites a long answer (addresses, spelling, describing a problem).",
             "Don't count backchannels (\u201cuh-huh\u201d, \u201cright\u201d) as barge-in. Require a minimum length or real words, and resume the reply if it was a false alarm.",
             "Cancel echo at the media edge, and clear the audio already queued on the caller's device when they interrupt, not just on the server."]},
        {"title": "Accents, background noise and speakerphones",
         "hear": "Accuracy is fine in testing and much worse on real calls from cars, shops and kitchens.",
         "why": "Test calls are made by the team in quiet rooms. Real callers have accents, background noise and cheap handsets.",
         "fixes": [
             "Add noise suppression at the media edge and pick the STT model and language setting for your callers' region.",
             "Build a test set from real (consented, redacted) calls and measure word error rate on names, numbers and key terms, not only overall.",
             "Confirm every field that triggers an action, and offer the keypad or a text link when recognition keeps failing."]},
        {"title": "The agent makes up details or calls tools with the wrong values",
         "hear": "It books the wrong date, quotes a policy that doesn't exist, or sends a half-filled request to your system.",
         "why": "Unvalidated tool inputs, and the model filling gaps instead of asking.",
         "fixes": [
             "Define every tool with a strict JSON Schema, check it in the MCP gateway, and return a clear error the agent can act on.",
             "Before any write, read back a one-sentence summary of all the details and wait for a clear yes.",
             "Answer policy questions only from retrieved documents, with an \u201cI'll check and come back to you\u201d fallback.",
             "Score sampled transcripts every day for invented facts and wrong tool calls."]},
        {"title": "Details get lost in long calls or on transfer",
         "hear": "The caller repeats their account number, or the human agent asks everything again.",
         "why": "Details live only in the chat history, which gets trimmed or summarised.",
         "fixes": [
             "Keep confirmed details (name, account, intent, what's been done) as structured state in the checkpoint, separate from the chat history.",
             "Summarise older turns but never drop confirmed fields.",
             "On transfer, pass a short summary and the confirmed fields to the human agent's screen before the call connects."]},
    ],
    "invariants": [
        ("Idempotency on every write", "Every write tool call carries an idempotency key built from session_id, turn_id, tool name and a hash of the arguments. MCP servers keep keys for 24 hours and return the first result on a repeat, so retries, reconnects and replays can never book twice."),
        ("Hard loop caps", "At most 8 graph steps and 2 tool retries per turn, and at most 3 turns in a row without progress before a human takes over. Every downstream call sits behind a circuit breaker with a timeout."),
        ("Tenant isolation from the token, not the model", "tenant_id comes only from the verified JWT at the edge. It scopes Postgres row-level security, vector namespaces, Redis keys, MCP allow-lists, rate limits and budgets. Nothing the model writes can change it."),
        ("A named fallback for every dependency", "Each model, STT, TTS and SIP route has a tested fallback, exercised by fault injection at least weekly. The voice path never falls back to a slower model without a filler line covering the gap."),
        ("One trace per turn, everywhere", "The edge creates the trace and passes it as W3C traceparent through the gateway, speech pipeline, agent steps, model calls and MCP tools. The same trace_id is stamped on every bus event and audit record, so one ID explains any turn end to end."),
    ],
    "stack": [
        ("Edge & voice transport", "LiveKit (WebRTC media server + Agents framework), Twilio Elastic SIP Trunking", "Pipecat with Daily; a managed voice-agent platform", "You want Python pipelines you fully control (Pipecat), or speed over control (managed)."),
        ("Speech (STT / TTS / VAD)", "Deepgram streaming STT, Cartesia or ElevenLabs TTS, Silero VAD", "Your cloud's speech services; open-source Whisper-family models", "Data must stay in one cloud or region, or call volume makes self-hosting cheaper."),
        ("AI gateway & guardrails", "LiteLLM, Microsoft Presidio for PII", "Envoy AI Gateway, Kong AI Gateway, a managed gateway", "You already run Envoy or Kong, or need enterprise support."),
        ("Agent orchestration", "LangGraph (stateful graph, checkpoints, interrupt for approvals)", "Mastra (TypeScript), a hand-written state machine", "Your team is TypeScript-first, or the flow is small enough to fit a plain state machine."),
        ("Models", "A small fast model for voice turns and routing; a frontier reasoning model for planning and hard cases", "One mid-size model everywhere", "Volume is low and latency targets are relaxed (text-only)."),
        ("Tooling & data", "MCP servers, Postgres + pgvector, Redis, Kafka or Event Hubs", "A dedicated vector database; a managed queue", "Vector counts or query rates outgrow Postgres, or you need fewer moving parts."),
        ("Observability", "OpenTelemetry Collector → Langfuse or Arize Phoenix (LLM traces, cost, evals) + Grafana Tempo (infrastructure traces)", "Your existing APM with GenAI semantic conventions", "Your company has standardised on one APM vendor."),
    ],
    "related": [
        ("Sub-second streaming voice AI agent (blueprint)", "/blueprints/streaming-voice-agent/"),
        ("Supervisor-worker multi-agent system (blueprint)", "/blueprints/supervisor-worker-multi-agent/"),
        ("Build an MCP server for your product (blueprint)", "/blueprints/mcp-server-for-your-product/"),
        ("AI gateway with semantic cache and guardrails (blueprint)", "/blueprints/ai-gateway-semantic-cache-guardrails/"),
    ],
}

from refarch_multi import MULTI_AGENT  # noqa: E402

VOICE_AGENT["related"].insert(0, ("Multi-agent orchestration (reference architecture)", MULTI_AGENT["path"]))
ARCHITECTURES = [VOICE_AGENT, MULTI_AGENT]

# shown on /toolkits/ as coming next, in this order
NEXT = ["Production RAG with evaluation", "Human-in-the-loop approval workflow", "LLM monitoring & evaluation stack"]
