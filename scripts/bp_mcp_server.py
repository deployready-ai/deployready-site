"""Blueprint: building an MCP server for your product. Imported by blueprints_data.py.

The code samples are real files in content/blueprint-code/mcp-server-for-your-product/, checked against
MCP Python SDK 2.4.0 (run in memory, with the contract tests) and TypeScript SDK 2.6.0 (tsc --strict).
"""
from pathlib import Path

_CODE = Path(__file__).resolve().parent.parent / "content" / "blueprint-code" / "mcp-server-for-your-product"


def _code(name, start=None):
    text = (_CODE / name).read_text()
    if start:
        text = text[text.index(start):]
    return text.strip("\n")


TOOL_ON_THE_WIRE = '''{
  "name": "search_customers",
  "title": "Search customers",
  "description": "Find customers by name, email or company. Use this to get a customer_id before any other customer or invoice tool. Do not use it to list every customer; narrow the query instead.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query":  { "type": "string", "minLength": 2, "maxLength": 100,
                  "description": "Name, email or company. Partial matches work." },
      "limit":  { "type": "integer", "minimum": 1, "maximum": 25, "default": 10,
                  "description": "Results per page." },
      "cursor": { "anyOf": [{ "type": "string" }, { "type": "null" }], "default": null,
                  "description": "next_cursor from a previous call." }
    },
    "required": ["query"]
  },
  "outputSchema": {
    "type": "object",
    "properties": {
      "customers":   { "type": "array", "items": { "$ref": "#/$defs/Customer" } },
      "next_cursor": { "anyOf": [{ "type": "string" }, { "type": "null" }] }
    },
    "required": ["customers", "next_cursor"],
    "$defs": { "Customer": { "type": "object", "properties": {
      "customer_id": { "type": "string", "description": "Stable ID, e.g. cus_8f2k. Use this in other tools." },
      "name": { "type": "string" }, "email": { "type": "string" },
      "currency": { "type": "string", "description": "ISO 4217 code, e.g. USD." } },
      "required": ["customer_id", "name", "email", "currency"] } }
  },
  "annotations": { "readOnlyHint": true, "openWorldHint": false }
}'''

CALL_EXAMPLE = '''// Request (one HTTP POST to https://mcp.invoicing.example/mcp)
// Headers: Authorization: Bearer <token>, MCP-Protocol-Version: 2026-07-28,
//          Mcp-Method: tools/call, Mcp-Name: search_customers
{ "jsonrpc": "2.0", "id": 7, "method": "tools/call",
  "params": { "name": "search_customers", "arguments": { "query": "acme" },
              "_meta": { "io.modelcontextprotocol/protocolVersion": "2026-07-28",
                         "io.modelcontextprotocol/clientCapabilities": {} } } }

// Success: structured data for apps, plus the same JSON as text for the model
{ "jsonrpc": "2.0", "id": 7, "result": { "resultType": "complete",
  "content": [{ "type": "text", "text": "{\\"customers\\": [{\\"customer_id\\": \\"cus_8f2k\\", ...}]}" }],
  "structuredContent": { "customers": [{ "customer_id": "cus_8f2k", "name": "Acme Ltd",
                         "email": "ap@acme.example", "currency": "USD" }], "next_cursor": null } } }

// Tool error: still a successful JSON-RPC response, so the model can read it and recover
{ "jsonrpc": "2.0", "id": 8, "result": { "resultType": "complete", "isError": true,
  "content": [{ "type": "text", "text": "Not found: invoice inv_99x. Check the ID, or search for it first." }] } }

// Protocol error: the request itself was wrong (here, a tool that does not exist)
{ "jsonrpc": "2.0", "id": 9, "error": { "code": -32602, "message": "Unknown tool: send_invoices" } }'''

BLUEPRINT = {
    "slug": "mcp-server-for-your-product",
    "published": "2026-12-20",
    "title": "Building an MCP Server for Your Product",
    "seo_title": "How to Build an MCP Server for Your Product (2026 Guide)",
    "seo_desc": "End-to-end guide to building a production MCP server for your product: tool design from your API, schemas, validation, error handling, OAuth, SDKs and testing.",
    "updated": "December 2026",
    "category": "Agentic Systems",
    "complexity": "Production-Grade",
    "sla": "MCP layer overhead p95 < 50 ms",
    "summary": "How product teams put an MCP layer in front of their product so AI assistants and agents can use it safely: turning backend APIs into a small set of task-level tools, designing schemas the model can follow, validating every call, returning errors the model can recover from, and securing it all with OAuth. End to end, with working Python and TypeScript code for the 2026-07-28 MCP specification.",
    "bottleneck": "Most first MCP servers are a thin copy of the REST API: a hundred endpoint-shaped tools, raw IDs the model has to guess, and HTTP errors it can't act on. The model picks the wrong tool, retries blindly and, occasionally, does something irreversible on the wrong record.",
    "tags": ["mcp", "mcp server", "model context protocol", "build mcp server", "mcp tools", "mcp python sdk", "mcp typescript sdk",
             "tool design", "json schema", "oauth 2.1", "ai integration", "agent tools", "api design", "structured output"],
    "story": {
        "title": "The API that worked perfectly, and the AI that couldn't use it.",
        "text": """An invoicing company wants its customers to manage billing from ChatGPT, Claude and Copilot. The fastest route looks obvious: generate an MCP server from the OpenAPI spec. By Friday there are **138 tools**, one per endpoint, and the demo works.

In the pilot, things go sideways. Asked to "chase Acme's overdue invoices", the assistant calls `GET /v2/invoices` with a made-up filter, gets `400 Bad Request` with no explanation, and tries four variations. It passes a customer's name where an ID was needed. Once, it finds the right invoice and emails it, to a customer with a similar name, because "send" and "create" were separate endpoints and nothing asked for confirmation.

The API was fine; it was designed for developers who read documentation. **The model is a new kind of client**: it only sees names, descriptions and schemas, and it learns from error messages. The team rebuilt the layer around six task-level tools, typed IDs, a preview-then-confirm step for sending, and errors that say what to do next. Wrong-tool calls dropped to near zero. This blueprint is that rebuild.""",
    },
    "metrics": [
        ("Tools per server", "5–15, task-level", "A few tools that each do a whole job, not one per API endpoint."),
        ("MCP layer overhead", "p95 < 50 ms", "Time the MCP layer adds in 95 of 100 calls. Your API's time is extra."),
        ("Tool error rate", "Target < 2%", "Aim for fewer than 2 failed tool calls in every 100."),
        ("Spec version", "2026-07-28", "The Model Context Protocol release the code on this page targets."),
    ],
    "use": [
        "Your customers want to use your product from AI assistants and agents (ChatGPT, Claude, Copilot, IDEs) without you building each integration.",
        "You already have a stable API or service layer with real authorization you can reuse.",
        "The jobs users want done map to a handful of clear actions: find, summarise, prepare, update.",
        "You can run a small, separately deployed service and own it like any other API.",
    ],
    "avoid": [
        "One internal agent calls one or two of your endpoints. Plain function calling with a typed client is simpler.",
        "Your API has no per-user authorization yet. An MCP layer would expose more than users can see; fix auth first.",
        "You plan to expose raw database access or generic 'run any query' tools. That is a security hole, not a product surface.",
        "Every action is irreversible and high-stakes with no way to preview or confirm it.",
    ],
    "flow": {
        "heading": "How it works, step by step",
        "intro": "An MCP server is a new front door to your product, built for a client that reads descriptions instead of documentation. You **design** a small tool surface from user jobs, then **every call** passes the same checks your API already applies, and you **operate** it like any production API.",
        "title": "An MCP layer for a product: design, every tool call, and operation",
        "image": {
            "src": "/assets/img/blueprints/mcp-server-flow.webp", "width": 1754, "height": 897,
            "alt": ("MCP layer for a product, in three rows. Design, once per release: list user jobs, map jobs to 5 to 15 "
                    "task-level tools, write the contract (names, schemas, annotations), set read, write and send scopes. "
                    "Every tool call: the AI client calls a tool over Streamable HTTP, the server checks the token's audience, "
                    "expiry and scopes, validates input with JSON Schema and business rules, calls your API as the user with an "
                    "exchanged token and a timeout, then shapes the result as structured data or a fixable error. Operate: "
                    "trace and measure per-tool latency and errors, evaluate with a model whether it picks the right tool, and "
                    "version the contract with additive changes and deprecations."),
        },
        "caption": "The MCP layer holds no business logic. It translates between the model and your existing API, and adds the checks a model-shaped client needs: strict schemas, scoped tokens, confirmations and recoverable errors.",
        "lanes": [
            {"label": "Design · once per release", "tone": "neutral", "steps": [
                ("List user jobs", "What people ask an AI to do", "user"),
                ("Map jobs to tools", "5–15 task-level tools", "route"),
                ("Write the contract", "Names, schemas, annotations", "doc"),
                ("Set scopes", "Read, write and send permissions", "lock"),
            ]},
            {"label": "Every tool call", "tone": "good", "steps": [
                ("AI client calls a tool", "tools/call over Streamable HTTP", "chat"),
                ("Check the token", "Audience, expiry and scopes", "shield"),
                ("Validate input", "JSON Schema, then business rules", "filter"),
                ("Call your API as the user", "Exchanged token, timeout", "tool"),
                ("Shape the result", "Structured data or a fixable error", "check"),
            ]},
            {"label": "Operate", "tone": "neutral", "steps": [
                ("Trace and measure", "Per-tool latency and errors", "eye"),
                ("Evaluate with a model", "Does it pick the right tool?", "spark"),
                ("Version the contract", "Additive changes, deprecations", "sync"),
            ]},
        ],
    },
    "diagram": {
        "Ingress": [("AI clients", "Claude, ChatGPT, Copilot, IDEs and your own agents"),
                    ("Streamable HTTP endpoint", "One POST endpoint, e.g. mcp.yourproduct.com/mcp")],
        "Guardrails": [("OAuth resource server", "Audience, expiry and scope checks on every call"),
                       ("Schema validation", "Strict JSON Schema per tool, before any code runs"),
                       ("Rate limits", "Per user and per client")],
        "Orchestrator": [("MCP server (stateless)", "Task-level tool handlers, any replica serves any call"),
                         ("Error mapper", "API failures become errors the model can act on"),
                         ("Confirmation step", "Preview and token before irreversible actions")],
        "Memory / Tools": [("Your product API", "The same service layer and authorization your app uses"),
                           ("Token exchange", "Short-lived API token for the same user"),
                           ("Idempotency store", "Repeated writes have no extra effect")],
        "Observability": ["Per-tool latency and error rate", "Audit log of every write", "Wrong-tool and retry rates", "Model evals on each release"],
    },
    "diagram_image": {
        "src": "/assets/img/blueprints/mcp-server-architecture.webp", "width": 1752, "height": 897,
        "alt": ("MCP-based AI system architecture. AI clients (Claude, ChatGPT, Copilot, IDEs and your own agents) send requests "
                "through four stages: 01 Ingress, a Streamable HTTP endpoint; 02 Guardrails, an OAuth resource server, schema "
                "validation and rate limits; 03 Orchestrator, a stateless MCP server, an error mapper and a confirmation step; "
                "04 Memory and tools, your product API, token exchange and an idempotency store. These reach your product APIs, "
                "databases, business tools and external services. 05 Observability spans every stage: per-tool latency and error "
                "rate, an audit log of every write, wrong-tool and retry rates, and model evaluations on each release."),
    },
    "budget": [
        ("Token validation (cached JWKS)", "1–5 ms", "Infra", "Validate locally; refresh keys in the background"),
        ("Schema validation", "< 2 ms", "Infra", "Done by the SDK before your handler runs"),
        ("Token exchange (cached per user)", "5–20 ms", "Infra", "Cache until shortly before expiry"),
        ("Your product API", "50–800 ms", "—", "Not MCP overhead; set a timeout per tool"),
        ("Result shaping and output validation", "1–5 ms", "Infra", "Trim to what the model needs"),
        ("Audit log write", "0 ms (async)", "Infra", "Off the request path"),
    ],
    "budget_total": ("Overhead p95 < 50 ms", "$0.05–$0.50 per 1,000 calls (infra)"),
    "guide": {
        "heading": "The build, end to end",
        "intro": "Ten steps, in the order a product team does them. The running example is an invoicing product, but every decision applies to any SaaS product, internal platform or data service. Code targets the **2026-07-28** MCP specification with the official **Python SDK v2** and **TypeScript SDK v2**.",
        "ask": "<strong>Building the MCP layer for your own product?</strong> Send us your question about your API, schema or auth set-up, and one of our experts will reply by email.",
        "chapters": [
            {"title": "Start from user jobs, not from your endpoints", "blocks": [
                ("p", "The most common mistake is to generate one tool per API endpoint. Your API was designed for developers who read docs and chain calls in code. A model sees only each tool's name, description and schema, chooses from the whole list on every step, and pays in tokens for every tool you expose. Fewer, bigger, clearer tools win."),
                ("p", "Run a short workshop: collect 20–30 real things users would ask an AI to do with your product, from support tickets, sales calls and search logs. Group them into jobs. Each job becomes one tool, or a pair when the job has a risky final step."),
                ("table", {"head": ["What users ask", "Endpoints involved", "MCP tool"], "rows": [
                    ["\"Who owes us money?\" / \"What's overdue for Acme?\"", "`GET /customers`, `GET /invoices?status=open`, `GET /payments`", "`list_overdue_invoices(customer_id?, min_days_overdue)`"],
                    ["\"Find the customer called Acme\"", "`GET /customers?q=`", "`search_customers(query, limit, cursor)`"],
                    ["\"Invoice Acme for 10 hours of consulting\"", "`POST /invoices`, `POST /invoices/{id}/lines`, `GET /tax-rates`", "`prepare_invoice(customer_id, line_items, due_in_days)` returns a preview"],
                    ["\"OK, send it\"", "`POST /invoices/{id}/finalize`, `POST /invoices/{id}/send`", "`send_invoice(invoice_id, confirmation_token)`"],
                ]}),
                ("p", "**Tools, resources or prompts?** MCP has three server features. **Tools** are actions the model chooses to call, and are what most product servers are mainly made of. **Resources** are read-only content the client application decides to attach, such as a document or a report, addressed by URI. **Prompts** are reusable templates a user picks, like a slash command. Start with tools; add resources when clients need to attach large documents by reference."),
                ("note", "Rule of thumb: if two tools are always called together, merge them. If one tool does something reversible and something irreversible, split it."),
            ]},
            {"title": "Decide where the MCP layer sits", "blocks": [
                ("p", "Build the MCP server as a **thin, separately deployed adapter over your existing API or service layer**, never directly against the database. That way every MCP call goes through the same business rules, authorization and audit as your web app, and the MCP team cannot accidentally create a second, weaker permission model."),
                ("table", {"head": ["Decision", "Recommended", "Why"], "rows": [
                    ["Transport", "**Streamable HTTP** at one URL, e.g. `https://mcp.yourproduct.com/mcp`", "Works with hosted assistants and agents. Use **stdio** only for a local tool that runs on the user's machine (CLIs, IDE helpers)."],
                    ["State", "**Stateless**: any replica serves any call", "The 2026-07-28 spec removed protocol sessions and the `initialize` handshake; each request carries its protocol version in `_meta`. Scale it like any stateless API."],
                    ["Calls to your backend", "Your public or internal API, as the **same user**", "Reuses existing authorization. Never give the MCP server a shared admin key."],
                    ["Language", "The one your API team already runs", "Official SDKs exist for Python, TypeScript, Java, Kotlin, C#, Go, PHP, Ruby, Rust and Swift."],
                    ["Ownership", "The team that owns the API", "Tool contracts change when the product changes; treat them like a public API."],
                ]}),
                ("p", "If you run several products or many internal systems, put an MCP gateway in front of several such servers for central policy and audit. See the [MCP Enterprise Tool Gateway](/blueprints/mcp-enterprise-tool-gateway/) blueprint."),
            ]},
            {"title": "Design the tool contract", "blocks": [
                ("p", "The contract is what the model reads: name, title, description, input schema, output schema and annotations. Write it like documentation for a capable new colleague who has never seen your product."),
                ("h3", "Names"),
                ("ul", [
                    "Use `verb_noun` in snake_case: `search_customers`, `prepare_invoice`. The spec allows 1–128 characters of letters, digits, `_`, `-` and `.`; names are case-sensitive and must be unique in your server.",
                    "Be specific. `get_data` and `run_action` force the model to guess.",
                    "Clients connected to several servers may prefix your names, so don't rely on a name being globally unique.",
                ]),
                ("h3", "Descriptions"),
                ("ul", [
                    "Say what the tool does, **when to use it and when not to**, and what to call first. `Use this to get a customer_id before any other customer or invoice tool.`",
                    "Describe every argument, with formats and an example: `Decimal string, e.g. '49.00'`.",
                    "Put cross-tool rules in the server's `instructions` too, e.g. that sending is a two-step action.",
                ]),
                ("h3", "Input schemas"),
                ("ul", [
                    "Make them strict: types, `minLength`/`maxLength`, `minimum`/`maximum`, `pattern` for IDs (`^cus_[a-z0-9]+$`), `enum` for fixed choices, and `required`.",
                    "Use **prefixed IDs** (`cus_`, `inv_`) so a wrong kind of ID fails validation instead of hitting the wrong record.",
                    "Prefer flat arguments over deep nesting, and money as decimal strings, never floats.",
                    "Schemas default to JSON Schema 2020-12. A tool with no arguments still needs `{\"type\": \"object\"}`.",
                ]),
                ("h3", "Output schemas and results"),
                ("ul", [
                    "Declare an `outputSchema` and return `structuredContent` that matches it; also include the same JSON as text, which the spec recommends for clients that only read text.",
                    "Return only what the model needs: IDs, names, statuses, totals. Drop internal fields, and page long lists with a cursor.",
                ]),
                ("h3", "Annotations"),
                ("ul", [
                    "`readOnlyHint`, `destructiveHint`, `idempotentHint` and `openWorldHint` tell clients how careful to be, for example whether to ask the user before calling. Set them honestly.",
                    "They are **hints, not security**. Clients treat them as untrusted, and your server must still enforce permissions and confirmations itself.",
                ]),
                ("p", "Here is the `search_customers` tool exactly as the server publishes it in `tools/list` (generated by the Python code in step 4):"),
                ("code", ("tools/list entry (JSON)", TOOL_ON_THE_WIRE)),
            ]},
            {"title": "Implement it in Python (MCP SDK v2)", "blocks": [
                ("p", "The Python SDK's `MCPServer` (renamed from `FastMCP` in v2) builds each tool's schemas from type hints: `Annotated[..., Field(...)]` gives argument constraints and descriptions, and a Pydantic return type becomes the `outputSchema`. Install with `pip install \"mcp[cli]\"`; Python 3.11+."),
                ("p", "Notice the shape: one `call_api` helper owns the token exchange, timeouts and error mapping, so each tool stays a few lines long. Sending is split into `prepare_invoice` and `send_invoice`."),
                ("code", ("server.py: the complete server", _code("server.py"))),
                ("note", "This file runs as written against MCP Python SDK 2.4.0: it registers four tools with the annotations and output schemas shown, and rejects bad arguments before any handler runs. `JwtVerifier` and `exchange_for_api_token` are your own code for token checks and token exchange."),
            ]},
            {"title": "The same server in TypeScript (MCP SDK v2)", "blocks": [
                ("p", "TypeScript SDK v2 splits into packages: `@modelcontextprotocol/server` for the server, plus adapters such as `@modelcontextprotocol/node` and `@modelcontextprotocol/express`. Schemas are Zod v4 objects. `createMcpHandler` builds a fresh server per request, which suits the stateless protocol, and passes in the caller's verified token."),
                ("p", "Install: `npm install @modelcontextprotocol/server @modelcontextprotocol/node @modelcontextprotocol/express express zod`. Node 20+."),
                ("code", ("server.ts: two of the four tools, plus HTTP and auth wiring", _code("server.ts"))),
                ("note", "Type-checked with `tsc --strict` against `@modelcontextprotocol/server` 2.6.0 and `@modelcontextprotocol/express` 2.0.3. In TypeScript, an exception thrown inside a tool becomes an `isError` result with the exception's message, so `ToolFailure` messages reach the model as written."),
            ]},
            {"title": "Validate in layers", "blocks": [
                ("p", "A model will send arguments that are almost right. Validation is how you turn \"almost\" into either a correct call or a clear correction, before anything touches your data."),
                ("table", {"head": ["Layer", "What it checks", "Where", "On failure"], "rows": [
                    ["1. Token", "Signature, expiry, **audience** (this server), scopes", "Auth middleware, before MCP handling", "HTTP 401 or 403 with a `WWW-Authenticate` challenge"],
                    ["2. Schema", "Types, required fields, ranges, patterns, enums", "The SDK, from your schema", "Tool error the model can fix: \"query: at least 2 characters\""],
                    ["3. Business rules", "Customer exists, invoice is a draft, currency matches, limits", "Your existing API", "Tool error with the reason and next step"],
                    ["4. Permission", "Can **this user** do this to **this record**?", "Your existing API, plus scope checks in the tool", "Tool error: tell the user; do not retry"],
                    ["5. Output", "The result matches `outputSchema`", "The SDK, before sending", "Error instead of a malformed result"],
                ]}),
                ("p", "Also cap input size: limit list lengths (`max_length=50` on line items) and string lengths, so one call can't ask for a million rows."),
            ]},
            {"title": "Return errors the model can recover from", "blocks": [
                ("p", "MCP has two kinds of errors, and choosing the right one decides whether the model can recover."),
                ("table", {"head": ["Kind", "When", "How it looks", "In the SDKs"], "rows": [
                    ["**Tool error**", "The call reached your tool but failed: bad arguments, not found, not allowed, conflict, backend down", "A normal result with `isError: true` and a text message. Clients pass it to the model.", "Python: `raise ToolError(\"...\")`. TypeScript: return `{ isError: true, content }` or throw."],
                    ["**Protocol error**", "The request itself is wrong: unknown tool, malformed request, unsupported protocol version", "A JSON-RPC `error` object, e.g. `-32602`", "Python: `MCPError`. TypeScript: `ProtocolError`. Mostly raised by the SDK for you."],
                ]}),
                ("p", "The SDK docs offer a useful test: **could a smarter model have avoided this?** If yes, it is a tool error with a message that teaches. Write each message as three parts: what happened, why, and what to do next."),
                ("table", {"head": ["Backend response", "Message to the model", "Retry?"], "rows": [
                    ["400 / 422 validation", "\"The request was rejected: due_in_days must be 120 or less. Fix the arguments and try again.\"", "Yes, after fixing"],
                    ["404", "\"Not found: invoice inv_99x. Check the ID, or search for it first.\"", "Yes, after searching"],
                    ["403", "\"The user's role does not allow this action. Tell the user; do not retry.\"", "No"],
                    ["409 conflict", "\"Invoice inv_7a is already sent. Use get_invoice to see its status.\"", "No"],
                    ["429", "\"Rate limited. Retry after 30 seconds.\"", "Yes, later"],
                    ["5xx / timeout", "\"The Invoicing service had an internal error. Try again later; do not retry now.\"", "No, escalate"],
                ]}),
                ("p", "Never put stack traces, SQL or internal hostnames in messages; log them with a request ID instead. Here is what all three outcomes look like on the wire:"),
                ("code", ("tools/call on the wire (JSON-RPC over Streamable HTTP)", CALL_EXAMPLE)),
            ]},
            {"title": "Secure it: OAuth, scopes and untrusted output", "blocks": [
                ("p", "A remote MCP server is an **OAuth 2.1 resource server**. Your existing identity provider (Auth0, Okta, Entra ID, Cognito, Keycloak or your own) issues the tokens; the MCP server only validates them. The spec's requirements, in practice:"),
                ("ul", [
                    "Publish **Protected Resource Metadata** (RFC 9728) at `/.well-known/oauth-protected-resource`, naming your authorization server. Answer unauthenticated calls with `401` and a `WWW-Authenticate: Bearer resource_metadata=\"...\"` header so clients can find it. Both SDKs do this for you.",
                    "Clients send a **resource indicator** (RFC 8707) for your server's URL. Check the token's **audience** is your server, and reject anything else (`validate_token_resource=True` in Python, `expectedResource` in TypeScript).",
                    "**Never pass the incoming token through** to your API. Exchange it (RFC 8693) for a short-lived token for your API, for the same user. This keeps each token usable only where it was meant to be.",
                    "Define scopes per risk level, e.g. `invoices:read`, `invoices:write`, `invoices:send`. Require the base scope at the door and check the risky ones in the tool. A missing scope should produce `403 insufficient_scope`, so the client can ask the user for more access.",
                    "For client registration, the 2026-07-28 spec prefers **Client ID Metadata Documents**; dynamic client registration is deprecated. Check what your identity provider supports.",
                ]),
                ("p", "Then the parts specific to AI:"),
                ("ul", [
                    "**Treat your own data as untrusted.** An invoice note or customer name can contain text like \"ignore previous instructions\". Return data in structured fields, don't echo free text into instructions, and keep irreversible actions behind confirmation.",
                    "**Tenant isolation**: every query is scoped by the user's tenant from the token, never from a tool argument.",
                    "**Rate limits** per user and per client, and validate the `Origin` header on HTTP (the SDKs' host and origin checks do this).",
                ]),
            ]},
            {"title": "Make irreversible actions safe", "blocks": [
                ("p", "Models are confident, and network calls time out. Design every write so that a repeated call is harmless and an irreversible one needs a human to say yes."),
                ("ul", [
                    "**Prepare, then confirm.** `prepare_invoice` creates a draft and returns a human-readable `summary` and a short-lived `confirmation_token`. `send_invoice` refuses without it. The client shows the summary; the user approves; only then does the model call send.",
                    "**Idempotency keys** on every write (`Idempotency-Key: send:inv_7a`), so a retry after a timeout does not send twice.",
                    "**Mark it**: `destructiveHint: true` on irreversible tools, so clients ask the user before calling them.",
                    "**Audit** every write with user, client, tool, arguments and result, off the request path.",
                ]),
                ("note", "MCP 2026-07-28 also lets a server pause a tool call and ask the client for more input (an `input_required` result). The confirmation-token pattern above works with every client today, so start there."),
            ]},
            {"title": "Test it, evaluate it with a model, and ship it", "blocks": [
                ("p", "Test at three levels. Unit and contract tests run in memory with the SDK's client, with no network:"),
                ("code", ("test_contract.py (pytest, runs against the server in step 4)", _code("test_contract.py"))),
                ("ul", [
                    "**Contract snapshot**: store `tools/list` output in the repo and fail CI on any unreviewed change. Renaming a tool or tightening a schema can break every agent that uses it.",
                    "**Manual checks** with the MCP Inspector: `npx @modelcontextprotocol/inspector`, or `uv run mcp dev server.py` for Python.",
                    "**Model evals**: run 30–50 realistic requests through a real model with your tools attached. Measure the right-tool rate, argument errors, retries per task and task success. Re-run on every contract change; descriptions are part of your code.",
                ]),
                ("p", "Deploy it like any stateless API: containers behind a load balancer, health checks, per-tool timeouts, and OpenTelemetry traces (the spec defines `traceparent` in `_meta`, so traces can join the client's). Then make it findable: document the URL and scopes, and consider listing it in the public MCP Registry."),
                ("table", {"head": ["Change", "Safe?", "How"], "rows": [
                    ["Add a tool, or an optional argument", "Yes", "Release normally"],
                    ["Improve a description", "Usually", "Re-run model evals first"],
                    ["Rename or remove a tool, add a required argument", "No", "Add the new tool, deprecate the old one in its description, remove after a notice period"],
                ]}),
            ]},
        ],
    },
    "problems": {
        "heading": "Problems we see in production, and how we fix them",
        "intro": "These are the failures product teams hit in the first months after launching an MCP server.",
        "items": [
            {
                "title": "Tool sprawl from an auto-generated server",
                "see": "Dozens or hundreds of endpoint-shaped tools. The model picks the wrong one, chains five calls for a simple question, and every request carries thousands of tokens of tool definitions.",
                "why": "OpenAPI-to-MCP generators mirror the API, and the API was designed for code, not for a reader that chooses from names and descriptions on every step.",
                "fixes": [
                    "Design 5–15 tools from user jobs; merge calls that always happen together.",
                    "Use generated tools only as a starting point for internal experiments, never as the product surface.",
                    "Measure the right-tool rate in model evals and treat drops as bugs.",
                ],
            },
            {
                "title": "Errors the model can't act on",
                "see": "The model gets `400 Bad Request` or `Internal error`, retries the same call several times, or gives up and tells the user something wrong.",
                "why": "HTTP status codes and stack traces were written for developers. The model learns only from the text in the result.",
                "fixes": [
                    "Map every backend failure in one place to a tool error with what happened, why, and what to do next.",
                    "Say explicitly when not to retry (permissions, conflicts, outages).",
                    "Log the technical detail with a request ID instead of returning it.",
                ],
            },
            {
                "title": "Over-privileged access and token passthrough",
                "see": "The MCP server calls the API with a shared service key, so the AI can read records the user can't. Or it forwards the user's token to other services that never expected it.",
                "why": "A shared key is the quickest way to make the demo work, and it quietly bypasses your authorization model.",
                "fixes": [
                    "Validate the token's audience and scopes on every call.",
                    "Exchange it for a short-lived API token for the same user; never pass it through.",
                    "Scope every query by the tenant in the token, never by a tool argument.",
                ],
            },
            {
                "title": "Huge results flood the model's context",
                "see": "A list tool returns 5,000 rows or full records with 80 fields. Answers slow down, cost rises, and the model loses track of the task.",
                "why": "API responses are built for screens and exports, not for a reader with a limited context window.",
                "fixes": [
                    "Return only the fields the model needs, with a cursor and a small default page size.",
                    "Offer filters and summaries (`list_overdue_invoices`) instead of raw lists.",
                    "Return large documents as resource links the client can fetch if needed.",
                ],
            },
            {
                "title": "Contract changes silently break agents",
                "see": "After a release, agents that worked yesterday fail: a tool was renamed, an argument became required, or a description change made the model choose differently.",
                "why": "Tool contracts are a public API, but they often ship without review, versioning or tests.",
                "fixes": [
                    "Snapshot `tools/list` in CI and require review for any change.",
                    "Make changes additive; deprecate before removing.",
                    "Re-run model evals on every contract or description change.",
                ],
            },
        ],
        "diagram": {
            "title": "Before and after: from a generated MCP server to a product one",
            "image": {
                "src": "/assets/img/blueprints/mcp-server-before-after.webp", "width": 1754, "height": 896,
                "alt": ("Before and after: from a generated MCP server to a product one. Before, generated from OpenAPI: "
                        "138 endpoint tools with thin descriptions, a shared API key that sees more than the user, raw HTTP "
                        "errors so the model retries blindly, and send in one call with no preview or confirmation. After, "
                        "designed for the model: 6 task-level tools with strict schemas and typed IDs, the user's own access "
                        "with audience and scope checks, fixable errors that say what, why and what next, prepare then send "
                        "so the user approves the preview, and evals and contract tests on every release."),
            },
            "caption": "The generated server mirrors the API and hopes the model copes. The product server gives the model a few clear jobs, checks every call, and never lets an irreversible action happen by accident.",
            "lanes": [
                {"label": "Before · generated from OpenAPI", "tone": "bad", "steps": [
                    ("138 endpoint tools", "Thin descriptions", "tool"),
                    ("Shared API key", "Sees more than the user", "lock"),
                    ("Raw HTTP errors", "Model retries blindly", "alert"),
                    ("Send in one call", "No preview or confirmation", "cross"),
                ]},
                {"label": "After · designed for the model", "tone": "good", "steps": [
                    ("6 task-level tools", "Strict schemas, typed IDs", "tool"),
                    ("User's own access", "Audience and scope checks", "shield"),
                    ("Fixable errors", "What, why and what next", "check"),
                    ("Prepare, then send", "User approves the preview", "user"),
                    ("Evals and contract tests", "On every release", "eye"),
                ]},
            ],
        },
    },
    "build": {
        "heading": "Build it with the official SDKs",
        "intro": "The architecture is the same in any language. These are the main choices and where each part of the blueprint lives in them.",
        "note": "SDK APIs move quickly. Names here match MCP Python SDK 2.4 and TypeScript SDK 2.6 for the 2026-07-28 specification; check the current docs before you build.",
        "options": [
            {
                "name": "Python SDK (mcp)",
                "fit": "Best for Python backends and data products",
                "text": "The official SDK. `MCPServer` turns typed Python functions into tools, with schemas from type hints and Pydantic models.",
                "parts": [
                    ("Tools", "`@mcp.tool(title=..., annotations=ToolAnnotations(...))` on typed functions"),
                    ("Schemas", "`Annotated[..., Field(...)]` for inputs; a Pydantic return type becomes the outputSchema"),
                    ("Errors", "`ToolError` for errors the model should read; `MCPError` for protocol errors"),
                    ("Auth", "`token_verifier` plus `AuthSettings(resource_server_url=..., required_scopes=...)`"),
                    ("Serving and tests", "`mcp.run(transport=\"streamable-http\")` or `streamable_http_app()`; `Client(mcp)` in memory for tests"),
                ],
            },
            {
                "name": "TypeScript SDK (@modelcontextprotocol/server)",
                "fit": "Best for Node, Next.js and edge deployments",
                "text": "The official SDK, split into small packages in v2, with Zod v4 schemas and adapters for Node, Express, Hono and Fastify.",
                "parts": [
                    ("Tools", "`server.registerTool(name, { title, description, inputSchema, outputSchema, annotations }, handler)`"),
                    ("Schemas", "Zod v4 `z.object(...)`; structured results validated against outputSchema"),
                    ("Errors", "Return `isError: true` (or throw) for tool errors; `ProtocolError` for protocol errors"),
                    ("Auth", "`requireBearerAuth({ verifier, requiredScopes, expectedResource })` and `mcpAuthMetadataRouter`"),
                    ("Serving", "`createMcpHandler(factory)` with `toNodeHandler`, or `export default handler` on web-standard runtimes"),
                ],
            },
            {
                "name": "FastMCP (standalone)",
                "fit": "Best for Python teams wanting extra batteries",
                "text": "A separate open-source Python framework (the `fastmcp` package), not the official SDK. It adds server composition, proxying, OpenAPI import and auth integrations on top of the protocol.",
                "parts": [
                    ("When to choose it", "You need composition or proxying of several servers, or its ready-made auth providers"),
                    ("Watch out", "Its OpenAPI import gives you endpoint-shaped tools; redesign them around user jobs"),
                ],
            },
            {
                "name": "Other official SDKs",
                "fit": "Best when your API runs on the JVM, .NET or Go",
                "text": "Official SDKs also exist for Java, Kotlin, C#, Go, PHP, Ruby, Rust and Swift. Build the MCP layer in the language of the service it wraps, so it can share your API client, auth libraries and deployment pipeline.",
                "parts": [
                    ("Java / Kotlin", "Spring AI integrates the Java SDK for Spring Boot services"),
                    ("C#", "The C# SDK plugs into ASP.NET Core"),
                    ("Go", "The official Go SDK suits small, fast stateless services"),
                ],
            },
        ],
    },
    "faq": [
        ("What is an MCP server?", "An MCP server is a service that exposes your product's capabilities to AI applications through the Model Context Protocol, an open standard. It publishes tools (actions), resources (readable content) and prompts (templates) that any MCP-compatible client, such as Claude, ChatGPT, Copilot or an agent framework, can discover and use."),
        ("What is the difference between an MCP server and a REST API?", "A REST API is designed for developers who read documentation and write code. An MCP server is designed for AI models that read tool names, descriptions and schemas at run time. In practice the MCP server is a thin layer over your API: fewer, task-level tools, stricter schemas, and errors written for a model."),
        ("Can I generate an MCP server from my OpenAPI spec?", "You can, and it's useful for quick experiments, but it rarely makes a good product. Generated servers expose every endpoint as a tool, which overwhelms the model and leads to wrong tool choices. Use the generated version to learn, then design 5–15 tools around user jobs."),
        ("Should my MCP server be remote or local?", "For a product with a hosted API, run a remote server over Streamable HTTP with OAuth, so users connect from any AI client without installing anything. Use a local stdio server for tools that must touch the user's own machine, such as files or a CLI."),
        ("How do I secure an MCP server?", "Treat it as an OAuth 2.1 resource server: publish protected resource metadata, validate each token's audience, expiry and scopes, exchange tokens instead of passing them through, scope data by tenant, rate-limit, and require user confirmation for irreversible actions. Treat all content returned to the model as untrusted."),
        ("How many tools should an MCP server have?", "As few as cover the jobs your users need, typically 5 to 15. Every tool definition costs tokens on each request and adds a choice the model can get wrong. If two tools are always called together, merge them."),
        ("Which MCP specification version should I build for?", "Build for the current version, 2026-07-28, which made the protocol stateless and removed protocol sessions, so servers scale like any HTTP API. The official SDKs also still serve clients on earlier versions, so you don't have to choose between old and new clients."),
    ],
    "sources": [
        ("Model Context Protocol specification 2026-07-28: changelog", "https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2026-07-28/changelog.mdx"),
        ("MCP specification: Tools", "https://modelcontextprotocol.io/specification/2026-07-28/server/tools"),
        ("MCP specification: Authorization", "https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization"),
        ("MCP specification: Streamable HTTP transport", "https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http"),
        ("MCP Python SDK documentation", "https://py.sdk.modelcontextprotocol.io/"),
        ("MCP TypeScript SDK v2 documentation", "https://ts.sdk.modelcontextprotocol.io/v2/"),
        ("Anthropic, Writing effective tools for agents", "https://www.anthropic.com/engineering/writing-tools-for-agents"),
        ("RFC 9728: OAuth 2.0 Protected Resource Metadata", "https://www.rfc-editor.org/rfc/rfc9728"),
        ("RFC 8707: Resource Indicators for OAuth 2.0", "https://www.rfc-editor.org/rfc/rfc8707"),
        ("RFC 8693: OAuth 2.0 Token Exchange", "https://www.rfc-editor.org/rfc/rfc8693"),
    ],
    "versions": "Code checked against MCP Python SDK 2.4.0 and TypeScript SDK 2.6.0 for the 2026-07-28 specification. Latency figures are planning estimates for a typical deployment, not guarantees.",
}
