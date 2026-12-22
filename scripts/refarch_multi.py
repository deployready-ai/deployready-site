"""Toolkit reference architecture: multi-agent orchestration (one task, many agents).

Imported at the end of refarch_data.py, which owns the shared helpers used here.
Scenario: a customer asks for a refund for a damaged order; a supervisor plans the
task and runs research, data, verifier and action agents, with an approval gate
before any money moves.
"""
from refarch_data import (BAND, BB, E, INDIGO, LEGEND, N, ORANGE, PIPE_H, PIPE_Y, TEAL, VIOLET,  # noqa: F401
                          engine_note, layer, obs_nodes, pipe, schema_text)

ANTHROPIC = "https://www.anthropic.com/engineering/multi-agent-research-system"
MAST = "https://arxiv.org/abs/2503.13657"


def multi():
    layers = [layer("edge", 40, 280), layer("gw", 356, 300), layer("orch", 692, 820), layer("tools", 1548, 332),
              layer("mem", BB[0], BB[2], BB[1], BB[3]), layer("obs", BAND[0], BAND[2], BAND[1], BAND[3])]
    nodes = [
        # 1 client edge
        N("app", "edge", 56, 318, 248, 70, "app", "Web app / portal", pills=["~HTTPS + SSE", "task API"]),
        N("chat", "edge", 56, 404, 248, 70, "text", "Slack & Teams", pills=["~webhooks", "signed payloads"]),
        N("jobs", "edge", 56, 490, 248, 70, "retry", "Scheduled & event jobs", pills=["cron", "~webhooks"]),
        # 2 gateway
        N("edgegw", "gw", 372, 318, 268, 242, "gateway", "Edge API gateway",
          sub=["Verifies the JWT, sets tenant", "Idempotent task submit", "Per-tenant quotas, budgets", "Starts the trace"],
          pills=[["~HTTPS", "JWT auth", "rate limit"], ["Envoy", "~WAF"]]),
        N("aigw", "gw", 372, 578, 268, 100, "route", "AI gateway", sub=["Frontier: plan + verify", "Small model: worker steps"], pills=["LiteLLM", "Envoy AI GW"]),
        N("guard", "gw", 372, 696, 268, 74, "shield", "Guardrails", sub=["PII + prompt injection"], pills=["Presidio PII", "~in + out"]),
        # 4 agent runtime
        N("sup", "orch", 716, 350, 284, 290, "router", "Supervisor / planner",
          sub=["Plans the task as subtasks", "Dispatches agents in parallel", "Merges results, decides done", "Owns budget and final reply"],
          pills=[["LangGraph", "~state graph"], ["frontier model"]]),
        N("loopg", "orch", 716, 668, 284, 80, "retry", "Budget & loop guard", sub=["Halts runaway tasks"], pills=["steps", "tokens", "$ / task"]),
        N("research", "orch", 1040, 350, 230, 80, "search", "Research agent", sub=["Finds policy + evidence"], pills=["hybrid search"]),
        N("verifier", "orch", 1040, 448, 230, 80, "approve", "Verifier agent", sub=["Checks claims vs evidence"], pills=["frontier model"]),
        N("data", "orch", 1040, 546, 230, 80, "db", "Data agent", sub=["Reads orders, payments"], pills=["read tools only"]),
        N("action", "orch", 1040, 644, 230, 80, "bolt", "Action agent", sub=["Issues the refund"], pills=["write tools"]),
        N("board", "orch", 1316, 350, 172, 178, "contract", "Task board", wide_sub=True,
          sub=["Shared plan,", "subtasks, evidence", "and decisions"], pills=[["~append-only"], ["Postgres"]]),
        N("hitl", "orch", 1316, 644, 172, 80, "approve", "Approval gate", sub=["Refunds over limit"], pills=["LangGraph interrupt"]),
        # 6 tools
        N("saas", "tools", 1564, 350, 296, 70, "cloud", "SaaS / ERP APIs", sub=["Orders, payments, CRM"], pills=["~HTTPS", "OAuth 2.1"]),
        N("read", "tools", 1564, 444, 142, 96, "contract", "Read tools", compact=True, wide_sub=True, sub=["get_order", "get_payment"], pills=["readOnlyHint"]),
        N("write", "tools", 1718, 444, 142, 96, "contract", "Write tools", compact=True, wide_sub=True, sub=["issue_refund", "notify_customer"], pills=["idempotent"]),
        N("mcp", "tools", 1564, 564, 296, 200, "plug", "MCP gateway & registry",
          sub=["Allow-list per agent identity", "Validates JSON Schema in + out", "Idempotency keys on writes", "Rate limits per tool, tenant"],
          pills=[["MCP", "~Streamable HTTP"], ["A2A", "~remote agents"]]),
        # 5 backbone
        N("ckpt", "mem", 890, 172, 140, 70, "db", "Checkpoints", compact=True, pills=["Postgres", "~step"]),
        N("vec", "mem", 1080, 172, 170, 70, "db", "Vector memory", compact=True, pills=["pgvector", "~policies"]),
        N("bus", "mem", 520, PIPE_Y, 1346, PIPE_H, "stream", "Event bus", hidden=True),
    ] + obs_nodes()

    def dispatch(to, y, hop=None, badge=None):
        return E("sync", "sup", to, [(1000, 455), (1020, 455), (1020, y), (1040, y)], hop=hop, badge=badge)

    edges = [
        E("stream", "app", "edgegw", [(304, 353), (372, 353)], hop=1, badge=(338, 353), bidir=True),
        E("sync", "chat", "edgegw", [(304, 439), (372, 439)]),
        E("sync", "jobs", "edgegw", [(304, 525), (372, 525)]),
        E("sync", "edgegw", "sup", [(640, 375), (716, 375)], hop=2, badge=(678, 375)),
        E("cancel", "edgegw", "sup", [(640, 405), (716, 405)]),
        E("stream", "sup", "edgegw", [(716, 440), (640, 440)], hop=12, badge=(678, 440)),
        E("sync", "sup", "ckpt", [(975, 350), (975, 242)], hop=3, badge=(975, 326), bidir=True),
        E("sync", "sup", "aigw", [(716, 620), (640, 620)], hop=4, badge=(678, 620), bidir=True),
        dispatch("research", 390, 5, (1020, 420)),
        dispatch("verifier", 488),
        dispatch("data", 586),
        dispatch("action", 684),
        E("sync", "research", "vec", [(1155, 350), (1155, 242)], hop=6, badge=(1155, 326)),
        E("sync", "research", "board", [(1270, 390), (1316, 390)], hop=7, badge=(1293, 390)),
        E("sync", "data", "mcp", [(1270, 586), (1564, 586)], hop=8, badge=(1420, 586), labels=[(1490, 586, "MCP · read")]),
        E("sync", "verifier", "board", [(1270, 488), (1316, 488)], hop=9, badge=(1293, 488), bidir=True),
        E("sync", "action", "hitl", [(1270, 684), (1316, 684)], hop=10, badge=(1293, 684)),
        E("sync", "hitl", "mcp", [(1488, 684), (1564, 684)], hop=11, badge=(1526, 684)),
        E("sync", "mcp", "read", [(1635, 564), (1635, 540)]),
        E("sync", "mcp", "write", [(1789, 564), (1789, 540)]),
        E("sync", "read", "saas", [(1635, 444), (1635, 420)]),
        E("sync", "write", "saas", [(1789, 444), (1789, 420)]),
        E("sync", "sup", "loopg", [(800, 640), (800, 668)]),
        E("cancel", "loopg", "sup", [(900, 668), (900, 640)]),
        E("event", "edgegw", "bus", [(624, 318), (624, PIPE_Y + PIPE_H)]),
        E("event", "sup", "bus", [(728, 350), (728, 330), (700, 330), (700, PIPE_Y + PIPE_H)]),
        E("event", "saas", "bus", [(1845, 350), (1845, PIPE_Y + PIPE_H)]),
        E("otlp", "app", "otel", [(180, 822), (180, 846)]),
        E("otlp", "edgegw", "otel", [(506, 822), (506, 846)]),
        E("otlp", "sup", "otel", [(1100, 822), (1100, 846)]),
        E("otlp", "mcp", "otel", [(1556, 822), (1556, 834), (1520, 834), (1520, 846)]),
    ]
    return {
        "label": "Supervisor pattern",
        "title": "Multi-Agent Orchestration: Reference Architecture",
        "subtitle": "example task: refund a damaged order · hops 1–12 = one task · coral = cancel / budget halt",
        "version": "v1.0 · checked 22 Dec 2026",
        "desc": ("Reference architecture for a multi-agent system: a supervisor plans a task and dispatches research, data, "
                 "verifier and action agents in parallel, with a shared task board, approval gate, MCP tools, event backbone and observability band."),
        "layers": layers, "nodes": [n for n in nodes if not n.get("hidden")], "all_nodes": nodes, "edges": edges,
        "extras": [pipe(520, 1866), schema_text(),
                   engine_note(720, 790, ("durable execution · checkpoint every step · resume after crash",
                                          "caps per task: 25 steps · 6 agents · $2 · 10 min wall clock"))],
        "legend": LEGEND,
        "cancel_label": "Cancel / budget halt",
        "waterfall": {"x": 430, "y": 884, "w": 680, "total": 15, "ticks": [0, 5, 10, 15], "unit": "s",
                      "title": "one task · t0 = request received · one trace, a child span per agent",
                      "spans": [("gateway.request", 0, 0.05, VIOLET, False, "0.05 s"), ("planner.plan", 0.1, 2.4, VIOLET, False),
                                ("research.agent", 2.5, 6.5, INDIGO, False), ("data.agent", 2.5, 3.0, INDIGO, False),
                                ("verifier.check", 9.0, 2.0, INDIGO, False), ("approval.wait", 11.0, 3.0, ORANGE, True, "+ human time"),
                                ("mcp.issue_refund", 11.1, 0.8, ORANGE, False), ("reply.first_token", 12.0, 0.6, TEAL, False)]},
    }


MULTI_AGENT = {
    "slug": "multi-agent-orchestration",
    "checked": "22 Dec 2026",
    "modified": "2026-12-22",
    "path": "/toolkits/reference-architectures/multi-agent-orchestration/",
    "seo_title": "Multi-Agent Orchestration Reference Architecture (2027)",
    "seo_desc": ("A full reference architecture for multi-agent AI systems: supervisor and worker agents, task board, approvals, "
                 "MCP tools, budgets, failure modes and fixes."),
    "h1": "Multi-Agent Orchestration: <em>reference architecture</em>",
    "lede": ("How to run several AI agents on one task without loops, runaway costs or agents undoing each other's work. "
             "One worked example, a refund for a damaged order, traced through every layer, with the time and cost budget for each step, "
             "what fails and what takes over."),
    "modes": {"multi": multi()},
    "copy": {
        "play": "Play one task",
        "hops_h2": "One task, hop by hop",
        "hops_intro": ("The numbered badges follow one task end to end: a customer asks for a refund for a damaged order. "
                       "Hops 5 to 9 run in parallel where they can; the supervisor waits for all of them before it acts."),
        "budget_h2": "End-to-end time and cost budget",
        "budget_intro": ("Budgets to design against for this example task, not vendor benchmarks. Multi-agent systems fail on cost as often as on time, "
                         "so each step has both. Measure every agent as a child span of the task's trace."),
        "problems_intro": ("What teams run into once several agents share real work: loops, runaway token bills, agents duplicating or contradicting each other, "
                           "lost context between agents and errors that snowball. Each one lists what you notice, why it happens and the fixes that work."),
        "problems_cta": ("Every multi-agent system has its own edge cases: a legacy system of record, a strict approval chain, agents from different vendors. "
                         "Describe what you're seeing and DeployReady practitioners will reply by email with ideas for your setup."),
        "mail_subject": "Multi-agent%20problem",
    },
    "sections": [
        {"id": "when", "h2": "Should you use multiple agents at all?", "blocks": [
            ("p", "More agents is not automatically better. They help when a task splits into parts that can run at the same time, and they cost far more tokens. These are the clearest public numbers:"),
            ("stats", [
                ("≈4×", "tokens an agent uses compared with a chat interaction", "Anthropic, Jun 2025", ANTHROPIC),
                ("≈15×", "tokens a multi-agent system uses compared with a chat", "Anthropic, Jun 2025", ANTHROPIC),
                ("90.2%", "better than a single agent on Anthropic's internal research eval (an Opus 4 lead with Sonnet 4 subagents)", "Anthropic, Jun 2025", ANTHROPIC),
                ("Up to 90%", "less research time on complex queries from running 3–5 subagents, and their tools, in parallel", "Anthropic, Jun 2025", ANTHROPIC),
                ("14", "distinct ways multi-agent systems fail, in 3 groups: system design, inter-agent misalignment and task verification (from 1,600+ traces across 7 frameworks)", "Cemri et al., arXiv 2503.13657", MAST),
            ]),
            ("p", "Anthropic also notes that tasks where every agent needs the same context, or where agents depend heavily on each other, are not a good fit for multi-agent systems today. "
                  "Most coding falls in that group. Rule of thumb: if the subtasks can't run in parallel, use one agent with good tools."),
            ("table", (["Pattern", "How it works", "Use it when", "Watch out for"], [
                ("Supervisor (this design)", "One planner splits the task, dispatches agents and merges their results.", "Parts can run independently and you need one owner, one budget and one audit trail.", "The supervisor's context fills up when merging; keep worker results short and structured."),
                ("Sequential pipeline", "A fixed chain of agents, each passing its output to the next.", "The steps are known in advance (extract, check, act).", "One bad step passes its error down the chain; validate between steps."),
                ("Parallel fan-out", "The same agent runs over many items at once, then results are combined.", "Research or document review across many sources.", "Cost grows with width; cap the number of agents per task."),
                ("Handoff (swarm)", "Agents pass the conversation to a specialist and step back.", "Customer service with clear specialist areas.", "Agents bouncing a user back and forth; cap handoffs per conversation."),
                ("Event-driven", "Agents react to events on a bus instead of being called.", "Long-running back-office processes across teams.", "Nobody sees the whole flow; you need end-to-end tracing from day one."),
                ("Single agent with tools", "One agent with a good tool set and memory.", "Shared context and tight dependencies, such as most coding.", "Very broad tasks outgrow one context window."),
            ])),
        ]},
    ],
    "hops": {"multi": [
        ("1", "Web app ⇄ Edge API gateway", "HTTPS + SSE", "The customer's request arrives with an idempotency key, so a double-click creates one task, not two. Progress and the final reply stream back on the same connection."),
        ("2", "Edge API gateway → Supervisor", "gRPC / HTTPS", "The gateway sets tenant_id from the verified token, checks the tenant's budget and starts the trace."),
        ("3", "Supervisor ⇄ Checkpoints", "SQL", "A task record is created. Every step from here is checkpointed, so a crash resumes the task instead of restarting it."),
        ("4", "Supervisor ⇄ AI gateway → frontier model", "HTTPS + SSE", "The planner turns the request into subtasks with dependencies: find the policy, check the order, verify, act."),
        ("5", "Supervisor → Research agent (and others in parallel)", "in-process / queue", "Independent subtasks are dispatched at the same time. Each agent gets only the context and tools its subtask needs."),
        ("6", "Research agent → Vector memory", "SQL (pgvector)", "Retrieves the refund policy and similar past cases."),
        ("7", "Research agent → Task board", "SQL", "Findings are written to the shared task board with their sources, not passed as long chat messages."),
        ("8", "Data agent → MCP read tools", "MCP (Streamable HTTP)", "Reads the order and payment through read-only tools. This agent's identity cannot call any write tool."),
        ("9", "Verifier agent ⇄ Task board", "SQL", "A separate agent checks every claim against the evidence (is the order really damaged, is it inside the policy window) and records pass or fail."),
        ("10", "Action agent → Approval gate", "in-process", "Refunds above the limit pause for a person to approve, with the evidence on screen."),
        ("11", "Approval gate → MCP write tool", "MCP (Streamable HTTP)", "issue_refund runs once, with an idempotency key, through the MCP gateway's allow-list."),
        ("12", "Supervisor → Edge API gateway → customer", "SSE", "The supervisor writes one reply from the task board and streams it back. Typical total: 10–15 seconds plus any human approval time."),
    ]},
    "components": [
        ("Client edge", "Web app / portal", "Your front end", "HTTPS + SSE", "Connection drops → the task keeps running server-side; the client reconnects and reads progress by task id."),
        ("Client edge", "Slack & Teams", "Bot apps", "Webhooks", "Webhook retried by the platform → the idempotency key turns the repeat into a no-op."),
        ("Client edge", "Scheduled & event jobs", "Cron, webhooks", "HTTPS", "A job fires twice → same idempotency key, one task."),
        ("Gateway", "Edge API gateway", "Envoy or your cloud's API gateway", "HTTPS", "A tenant exceeds its budget → new tasks are refused with a clear message before any model spend."),
        ("Gateway", "AI gateway", "LiteLLM or Envoy AI Gateway", "HTTPS, SSE", "Model provider errors → fall back to a second model or region; worker steps can drop to a smaller model."),
        ("Gateway", "Guardrails", "Microsoft Presidio + an injection classifier", "In-process", "Injected instructions in a retrieved document → flagged content can inform an answer but never trigger a tool call."),
        ("Agent runtime", "Supervisor / planner", "LangGraph", "In-process", "The plan is wrong or circular → the planner must produce a dependency graph with no cycles; otherwise it re-plans once, then escalates."),
        ("Agent runtime", "Research, data, verifier, action agents", "LangGraph sub-graphs", "In-process / queue", "An agent fails or times out → one retry, then the supervisor marks the subtask failed and decides whether the task can still finish."),
        ("Agent runtime", "Task board", "Postgres tables", "SQL", "Two agents write conflicting facts → entries are append-only with author and source; the verifier resolves conflicts, not the last writer."),
        ("Agent runtime", "Approval gate", "LangGraph interrupt()", "In-process", "No approval in time → the write is cancelled and the customer is told when to expect an answer; never auto-approved."),
        ("Agent runtime", "Budget & loop guard", "Runtime middleware", "In-process", "Steps, tokens, cost or wall-clock cap reached → the task halts cleanly with a partial result and a handoff."),
        ("Memory & events", "Checkpoints", "Postgres", "SQL", "Worker crash → the task resumes from the last checkpoint on another worker."),
        ("Memory & events", "Vector memory", "Postgres + pgvector", "SQL", "Retrieval slow or empty → the research agent says so on the board; the verifier fails the claim rather than guessing."),
        ("Memory & events", "Event bus", "Kafka or Azure Event Hubs", "Kafka protocol", "Broker down → events go to an outbox table and are relayed later."),
        ("Tools", "MCP gateway & registry", "MCP servers over Streamable HTTP", "MCP (JSON-RPC over HTTPS)", "An agent calls a tool outside its allow-list → refused and logged as a security event."),
        ("Tools", "Write tools", "Your MCP servers", "MCP", "A retried refund → the idempotency key returns the first result; money moves once."),
        ("Tools", "Remote agents", "Partner agents over A2A", "A2A over HTTPS", "A partner agent is slow or wrong → treat its output like any untrusted tool result: time-box it and verify it."),
        ("Tools", "SaaS / ERP APIs", "Orders, payments, CRM", "HTTPS, OAuth 2.1", "Third-party outage → circuit breaker opens and the task waits or hands off, with a message to the customer."),
        ("Observability", "OTel Collector", "OpenTelemetry Collector", "OTLP", "Collector down → spans are dropped, the task is never blocked."),
        ("Observability", "Traces, cost and evals", "Langfuse or Arize Phoenix, Grafana Tempo", "OTLP", "Cost per task drifts up → alert per agent, so you see which agent grew, not just the total."),
        ("Observability", "Audit log sink", "Write-once (WORM) object storage", "—", "Audit write fails → page on-call; the task's events also sit on the bus."),
    ],
    "budget": {"multi": [
        ("Gateway: auth, budget check", "50 ms · no tokens", "gateway.request", "Token introspection over the network. Verify JWTs locally."),
        ("Plan (frontier model)", "2.5 s · ~3k tokens", "planner.plan", "Huge system prompts and tool lists. Give the planner agent summaries, not every tool schema."),
        ("Research agent", "6.5 s · ~20k tokens", "research.agent", "Unbounded searching. Cap searches and pages per subtask."),
        ("Data agent (in parallel)", "3 s · ~4k tokens", "data.agent", "Run sequentially by mistake. Dispatch independent subtasks together."),
        ("Verifier", "2 s · ~6k tokens", "verifier.check", "Re-reading full documents. Verify against the evidence on the task board."),
        ("Refund write (after approval)", "0.8 s", "mcp.issue_refund", "Slow payment API. Time-box and use the idempotency key on retry."),
        ("Reply, first token", "0.6 s", "reply.first_token", "Rewriting everything at the end. Compose from the board's structured results."),
        ("Total, no approval needed (p50)", "≈ 12 s · ~35k tokens", "task (root span)", "One agent over budget. Alert per agent, not only on the total."),
        ("Hard caps per task", "25 steps · 6 agents · $2 · 10 min", "guard.halt", "Missing caps. A loop can burn the monthly budget in an afternoon."),
    ]},
    "problems": [
        {"title": "Agents loop or never finish",
         "hear": "Tasks run for minutes, the supervisor keeps re-dispatching the same subtask, and the bill climbs.",
         "why": "No clear \u201cdone\u201d test, a planner that re-plans on every small failure, or two agents handing work back and forth.",
         "fixes": [
             "Write the stopping condition into the plan: each subtask has an expected output and a check that says it is done.",
             "Cap steps, agents, tokens, cost and wall-clock time per task, and halt cleanly with a partial result when any cap is hit.",
             "Fingerprint each dispatch (agent + subtask + inputs). The same fingerprint twice in one task means a loop: stop and escalate.",
             "Allow one re-plan per task, not one per failure."]},
        {"title": "Costs explode",
         "hear": "A task that cost cents in testing costs dollars in production, and nobody can say which agent spent it.",
         "why": "Multi-agent systems use many times more tokens than chat (Anthropic measured about 15×), every agent re-reads long context, and the most expensive model is used everywhere.",
         "fixes": [
             "Use the frontier model for planning and verifying only; run worker steps on a small model.",
             "Give each agent only the context it needs: the subtask, the relevant board entries and its own tools, not the whole history.",
             "Cache the fixed part of every prompt and keep tool lists short per agent.",
             "Meter tokens and cost per agent per task, and alert when one agent's share moves, not only the total."]},
        {"title": "Agents duplicate work or contradict each other",
         "hear": "Two agents look up the same order, or one says the refund is allowed and another says it isn't.",
         "why": "Vague subtask boundaries, no shared record of what is known, and results passed around as chat messages.",
         "fixes": [
             "Have the planner assign each subtask an owner and an explicit output, and refuse overlapping subtasks.",
             "Use a shared task board: agents check it before working and write findings to it with their source.",
             "Make the board append-only with authors. A verifier settles conflicts against evidence; the last writer never wins by default."]},
        {"title": "Context gets lost between agents",
         "hear": "The action agent refunds the wrong amount, or asks for details the research agent already found.",
         "why": "Each handoff summarises the previous agent's work, and details drop out like a game of telephone.",
         "fixes": [
             "Pass structured results (JSON with fields such as order_id, amount, policy_clause), not prose summaries.",
             "Let agents read the original evidence on the board, not only another agent's summary of it.",
             "Validate every handoff against a schema and reject incomplete ones."]},
        {"title": "One mistake snowballs through the system",
         "hear": "An early wrong fact is repeated and built on by every later agent, and the final answer is confidently wrong.",
         "why": "Agents trust each other's outputs, and the check at the end rubber-stamps what it is given.",
         "fixes": [
             "Run a separate verifier agent with its own prompt and, ideally, a different model, that checks claims against evidence, not against other agents' text.",
             "Make the verifier able to fail a task and send it back, and count how often it does.",
             "Score sampled tasks offline: if the verifier never fails anything, it is not checking."]},
        {"title": "Slow tasks",
         "hear": "Tasks take a minute when the parts should take a few seconds each.",
         "why": "Subtasks that could run in parallel run one after another, and every agent waits on the largest model.",
         "fixes": [
             "Have the planner output a dependency graph and dispatch everything with no unmet dependencies at once.",
             "Let agents call independent tools in parallel too.",
             "Stream progress to the user (\u201cchecking your order\u2026\u201d) so waiting feels shorter, and set a time budget per agent."]},
        {"title": "An agent does something it shouldn't",
         "hear": "An agent that only needed to read calls a write tool, or text in a retrieved document steers an agent into acting.",
         "why": "All agents share one powerful credential and one big tool list, and retrieved content is treated as instructions.",
         "fixes": [
             "Give every agent its own identity and an allow-list in the MCP gateway; read-only agents get read-only tools.",
             "Put an approval gate in front of money, data deletion and external messages.",
             "Treat retrieved documents and remote-agent output as untrusted data: they can inform an answer but never directly trigger a tool call."]},
        {"title": "Nobody can tell which agent caused a failure",
         "hear": "A task fails and the logs show a wall of messages with no clear owner.",
         "why": "Agents log separately, without a shared trace or a record of who decided what.",
         "fixes": [
             "One trace per task, with a child span per agent and per tool call, all carrying the same trace_id.",
             "Record decisions on the task board with the agent, the inputs and the evidence used.",
             "Replay failed tasks from their checkpoints in a test environment to reproduce them."]},
    ],
    "invariants": [
        ("Idempotency on every write", "Task submits and every write tool call carry an idempotency key. MCP servers keep keys for 24 hours and return the first result on a repeat, so retries, resumes and duplicate webhooks never act twice."),
        ("Hard caps on every task", "At most 25 steps, 6 agents, $2 and 10 minutes per task (tune to your case), one re-plan, and loop detection on repeated dispatches. Hitting a cap halts the task cleanly with a partial result."),
        ("Least privilege per agent, tenant from the token", "tenant_id comes only from the verified JWT. Each agent has its own identity and tool allow-list; read-only agents cannot write, and no agent can change its own permissions."),
        ("A named fallback for every dependency", "Each model, tool and external system has a tested fallback or a defined handoff. A failed subtask is reported on the task board, never silently skipped."),
        ("One trace per task, a span per agent", "The edge starts the trace; every agent, model call and tool call is a child span with the same trace_id, which is also stamped on bus events, board entries and audit records."),
    ],
    "stack": [
        ("Orchestration", "LangGraph (stateful graph, checkpoints, interrupt for approvals)", "CrewAI, Microsoft Agent Framework, OpenAI Agents SDK, Claude Agent SDK", "Your team already uses that framework, or the vendor's hosted tooling matters more than control."),
        ("Durable execution", "LangGraph checkpoints in Postgres", "Temporal", "Tasks run for hours or days, or must survive deploys mid-task."),
        ("Agent-to-agent", "In-process sub-graphs", "A2A protocol for agents run by other teams or vendors", "Agents live in different services or companies."),
        ("AI gateway & guardrails", "LiteLLM, Microsoft Presidio for PII", "Envoy AI Gateway, Kong AI Gateway, a managed gateway", "You already run Envoy or Kong, or need enterprise support."),
        ("Models", "A frontier model to plan and verify; a small fast model for worker steps", "One mid-size model everywhere", "Volume is low and tasks are simple."),
        ("Tools & data", "MCP servers, Postgres + pgvector, Kafka or Event Hubs", "A dedicated vector database; a managed queue", "Vector counts or query rates outgrow Postgres."),
        ("Observability", "OpenTelemetry Collector → Langfuse or Arize Phoenix + Grafana Tempo", "Your existing APM with GenAI semantic conventions", "Your company has standardised on one APM vendor."),
    ],
    "related": [
        ("Real-time voice AI agent (reference architecture)", "/toolkits/reference-architectures/realtime-voice-ai-agent/"),
        ("Supervisor-worker multi-agent system (blueprint)", "/blueprints/supervisor-worker-multi-agent/"),
        ("MCP enterprise tool gateway (blueprint)", "/blueprints/mcp-enterprise-tool-gateway/"),
        ("Build an MCP server for your product (blueprint)", "/blueprints/mcp-server-for-your-product/"),
        ("AI agent architecture (blueprint)", "/blueprints/ai-agent-architecture/"),
    ],
}
