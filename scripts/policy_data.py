"""Content for /toolkits/governance/enterprise-ai-policy/ (built by build_toolkit.py).

Facts checked 25 Dec 2026 against the primary pages listed in SOURCES. Only add a framework
date or number here after checking it on the publisher's own page.
"""

PATH = "/toolkits/governance/enterprise-ai-policy/"

FLOW = [
    ("1", "Approved policy", "8–10 pages, plain language. Principles, roles, rules and risk tiers. Approved once a year."),
    ("2", "Control catalogue", "Every \u201cmust\u201d gets a control ID, an owner, an enforcement point and the evidence it leaves."),
    ("3", "Registers", "Approved models, data classes, tool catalogue, risk tiers. Change monthly without re-approving the policy."),
    ("4", "Policy as code", "Gateway and tool-layer rules in git, reviewed like code and tested in CI before they ship."),
    ("5", "Decision logs", "Every allow, block, redact or approval logged with the control ID and policy version: your audit evidence."),
]

LAYERS = [
    ("Policy", "Scope, principles, roles, the rules (must / must not), risk tiers, exceptions", "Executive risk committee or board", "Yearly"),
    ("Standards and registers", "Approved model register, data-class matrix, tool catalogue with impact levels, tier criteria", "AI governance board, CISO, DPO", "Monthly or as needed"),
    ("Runtime controls", "Gateway and tool-layer rules, thresholds, tests, alerting", "Platform and security owners, through code review", "Weekly or as needed"),
]

SECTIONS = [
    ("1", "Purpose and scope", "Which systems, people and vendors are covered. Include AI features inside SaaS tools and AI tools staff use themselves.", "½ page", "\u2014"),
    ("2", "Definitions", "AI system, agent, high-impact action, data classes, human approval. Five to ten terms, no more.", "½ page", "\u2014"),
    ("3", "Roles and accountability", "Accountable executive, AI governance board, use-case owner, platform owner, security, privacy and legal. Who approves what.", "1 page", "GOV-01, GOV-02"),
    ("4", "Acceptable and prohibited use", "What staff may use AI for, what needs approval, and what is never allowed (including anything the law prohibits).", "1 page", "USE-01 to USE-03"),
    ("5", "Risk tiers and approval", "The criteria for each tier and the reviews each tier must pass before launch.", "1 page", "RISK-01 to RISK-03"),
    ("6", "Data protection", "Which data classes may go to which models, residency, retention, no training on company data, personal data handling.", "1 page", "DATA-01 to DATA-04"),
    ("7", "Approved models and vendors", "Access only through approved routes. Vendor due diligence and change notices.", "½ page", "MODEL-01, MODEL-02"),
    ("8", "Agents and tool use", "Allow-listed tools, least-privilege credentials, argument limits, human approval for high-impact actions, step and spend limits.", "1 page", "TOOL-01 to TOOL-06"),
    ("9", "Security", "Prompt-injection defences, safe output handling, secrets, red-teaming before launch.", "½ page", "SEC-01 to SEC-03"),
    ("10", "Transparency and human oversight", "Tell people when they are dealing with AI, label AI-generated content, and keep meaningful human review for decisions about people.", "½ page", "TRN-01, TRN-02"),
    ("11", "Monitoring, incidents and records", "What is logged, how quality is evaluated, how incidents are reported and how long records are kept.", "½ page", "MON-01 to MON-03"),
    ("12", "Exceptions, training and review", "Time-boxed exceptions with an owner, AI literacy training, annual review of the policy.", "½ page", "EXC-01, TRN-03"),
]

CLAUSES = [
    ("Employees should use AI responsibly and protect sensitive data.",
     "DATA-01. Confidential and Restricted data must only be sent to models approved for that data class in the Approved Model Register. Owner: CISO.",
     "AI gateway"),
    ("Only approved AI tools may be used.",
     "MODEL-01. Applications must reach AI models only through the company AI gateway. Direct provider API keys are not issued to applications. Owner: Platform lead.",
     "AI gateway and network egress"),
    ("Agents should have appropriate human oversight.",
     "TOOL-03. An agent must get a recorded human approval before any action marked high-impact in the Tool Catalogue (moving money above the auto-limit, deleting records, external communications). Owner: Use-case owner.",
     "Tool layer"),
    ("AI costs should be monitored.",
     "MON-02. Every application must have a monthly usage budget. The gateway alerts the owner at 80% and blocks new requests at 100% until the budget is raised. Owner: Use-case owner.",
     "AI gateway"),
    ("Customers should know when AI is used.",
     "TRN-01. Any interface where a person interacts with an AI system must say so before or at the start of the interaction. Owner: Product owner.",
     "Application UI, tested in CI"),
]

CONTROLS = [
    # (id, rule, enforcement point, how it's enforced, evidence)
    ("MODEL-01", "Only approved routes to models", "AI gateway + egress", "Per-app model allow-list; egress firewall blocks direct calls to provider endpoints", "Gateway config in git; blocked-egress logs"),
    ("DATA-01", "Data class decides which models", "AI gateway", "Each app registers its data class; the gateway routes only to models approved for that class and rejects the rest", "Decision log: app, data class, model, policy version"),
    ("DATA-02", "Minimise personal data in prompts", "AI gateway (input)", "PII detection; mask or tokenise before the prompt leaves your network, per data class", "Redaction counts per app; sampled audits"),
    ("DATA-03", "Data residency", "AI gateway", "Region-pinned endpoints per data class; requests that would leave the allowed region are refused", "Routing logs"),
    ("DATA-04", "No training on company data, limited retention", "Vendor contract + gateway", "Use only endpoints whose terms exclude training; set provider retention options where offered", "Contract register; endpoint config"),
    ("SEC-01", "Defend against prompt injection", "AI gateway (input and retrieved content)", "Injection classifier on user input and on retrieved documents and tool results; retrieved text is treated as data, never as instructions", "Detection and block logs"),
    ("SEC-02", "Handle model output safely", "AI gateway (output) + app", "Filters for personal data leakage, secrets and unsafe content; model output is never executed or rendered as HTML without validation", "Filter logs"),
    ("MON-01", "Log every AI call", "AI gateway + tracing", "Metadata for every call; prompt and response content redacted and kept per the records schedule", "Log retention settings"),
    ("MON-02", "Usage budgets", "AI gateway", "Per-app quotas: alert at 80%, block at 100%", "Usage reports; block events"),
    ("TOOL-01", "Allow-listed tools only", "Tool gateway / MCP gateway", "Each agent has a tool allow-list; unknown tools and MCP servers are refused", "Tool catalogue; deny logs"),
    ("TOOL-02", "Least-privilege credentials", "Tool layer + identity provider", "Short-lived, scoped tokens issued on behalf of the user; no shared admin keys in agents", "Token issuance logs"),
    ("TOOL-03", "Human approval for high-impact actions", "Tool layer + policy engine", "The policy engine returns needs_approval; the action waits until an authorised person approves", "Approval record linked to the trace"),
    ("TOOL-04", "Validate tool arguments", "Tool layer", "Schema checks and value limits (refund ≤ limit, recipients on an allow-list)", "Rejection logs"),
    ("TOOL-05", "Step and spend limits", "Agent runtime", "Maximum steps, tool calls and spend per task; loop detection halts the run", "Halt events"),
    ("TOOL-06", "Sandboxed code execution", "Agent runtime", "Generated code runs in an isolated sandbox with no network unless allowed", "Sandbox configuration"),
    ("RISK-02", "Tiered review before launch", "CI/CD + use-case register", "Deployment is blocked unless the use case is approved for its tier", "Approval in the register"),
    ("SEC-03", "Red-team before launch (Tier 2+)", "CI/CD", "Evaluation suite, including injection tests, must pass the agreed threshold", "Evaluation report per release"),
    ("TRN-01", "Disclose AI interactions", "Application UI", "A standard disclosure component, checked by a UI test", "CI test results"),
]

TIERS = [
    ("Tier 1: low", "Drafting and summarising internal or public information, coding assistants with review", "Register the use case; owner sign-off", "Gateway defaults: approved models, data-class routing, logging, budgets"),
    ("Tier 2: medium", "Customer-facing assistants, search over internal data, content published under your name", "Use-case dossier, privacy review, evaluation and injection tests, AI disclosure", "Tier 1 plus output filters, sampled human review, monthly evaluation"),
    ("Tier 3: high", "Decisions about people (hiring, credit, insurance, access to services), agents that move money or change records, regulated domains", "Governance board approval, impact assessment, red-team, legal review, rollback plan", "Tier 2 plus human approval for decisions and high-impact actions, full audit trail, quarterly review"),
    ("Prohibited", "Uses the law prohibits (for example, the EU AI Act's prohibited practices) and uses your policy rules out", "Not approvable", "Blocked at the gateway where detectable; covered in training"),
]

GATEWAY_YAML = """# ai-policy/gateway.yaml   illustrative: map these keys to your gateway's config
policy_version: "2027.1"

data_classes:                       # DATA-01: data class decides which models
  public:       { models: [approved-any] }
  internal:     { models: [model-a, model-b], pii: mask }
  confidential: { models: [model-a-private], pii: mask, regions: [india, eu] }   # DATA-03
  restricted:   { models: [], action: block }

apps:
  support-assistant:
    owner: support-platform-lead
    tier: 2
    data_class: confidential
    budget_monthly_usd: 4000        # MON-02: alert at 80%, block at 100%
    input_checks:  [pii_mask, prompt_injection]          # DATA-02, SEC-01
    output_checks: [pii_leak, secrets, unsafe_content]   # SEC-02
    log: { metadata: true, content: redacted, retain_days: 180 }   # MON-01
"""

REGO = """package ai.tools

# Registers loaded as data: data.tools (tool catalogue), data.agents (allow-lists).
# Input: {"agent": {"id": ...}, "tool": {"name": ..., "args": {...}}}

default decision := {"result": "deny", "controls": ["TOOL-01"]}

tool := data.tools[input.tool.name]

allowed if {
	input.tool.name in data.agents[input.agent.id].tools
	tool
}

# TOOL-03: a high-impact call needs a person unless it is clearly within its
# auto-approval limit (no limit, or no amount, means it is not)
within_limit if input.tool.args.amount <= tool.auto_limit

needs_approval if {
	tool.impact == "high"
	not within_limit
}

decision := {"result": "needs_approval", "controls": ["TOOL-01", "TOOL-03"]} if {
	allowed
	needs_approval
}

decision := {"result": "allow", "controls": ["TOOL-01", "TOOL-03"]} if {
	allowed
	not needs_approval
}
"""

RUNTIME_STEPS = [
    ("1", "Request arrives", "The gateway or tool layer identifies the app, the agent and the user."),
    ("2", "Context attached", "It adds the data class, risk tier and tool impact level from the registers."),
    ("3", "Policy decides", "The policy engine returns allow, redact, block or needs_approval, with the control IDs that applied."),
    ("4", "Enforced", "The gateway masks, routes or refuses; the tool layer runs the call, parks it for approval or rejects it."),
    ("5", "Logged", "The decision, control IDs and policy version go to the trace and the audit log."),
]

FW_GOVERNANCE = [
    ("NIST AI Risk Management Framework (AI RMF 1.0)", "NIST, US · 2023", "Voluntary framework built on four functions: Govern, Map, Measure, Manage", "The backbone for roles, risk process and review cadence; widely referenced by US enterprises"),
    ("NIST AI 600-1: Generative AI Profile", "NIST, US · 2024", "Applies the AI RMF to risks specific to generative AI", "A checklist of generative AI risks and suggested actions for your risk tiers"),
    ("ISO/IEC 42001:2023", "ISO/IEC", "Certifiable management-system standard for AI", "When customers or regulators expect certification; your policy and control catalogue become its core evidence"),
    ("ISO/IEC 23894:2023", "ISO/IEC", "Guidance on AI risk management", "The risk assessment method behind your tiers"),
    ("EU AI Act (Regulation (EU) 2024/1689, amended by the 2026 AI Omnibus)", "European Union · law",
     "Prohibited practices and AI literacy apply since 2 Feb 2025; general-purpose AI rules since 2 Aug 2025; transparency rules since 2 Aug 2026. High-risk rules for Annex III areas apply from 2 Dec 2027, and for AI built into regulated products from 2 Aug 2028",
     "Prohibited-use list, transparency clauses and Tier 3 requirements if you place AI on the EU market or its output is used there"),
    ("India AI Governance Guidelines", "MeitY, India · Nov 2025", "Principle-based guidelines built on seven \u201csutras\u201d; they rely on existing laws and sector regulators rather than a new AI law", "Indian operations, alongside the DPDP Act and sector rules from regulators such as RBI and SEBI"),
    ("Model AI Governance Framework for Agentic AI", "IMDA, Singapore · Jan 2026", "One of the first government frameworks focused on agents: bound the risks upfront, keep humans meaningfully accountable, with oversight that can intercept or review agent actions", "Your agent and tool-use clauses (TOOL-01 to TOOL-06)"),
]

FW_SECURITY = [
    ("OWASP Top 10 for LLM Applications (2025)", "OWASP", "LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM03 Supply Chain, LLM04 Data and Model Poisoning, LLM05 Improper Output Handling, LLM06 Excessive Agency, LLM07 System Prompt Leakage, LLM08 Vector and Embedding Weaknesses, LLM09 Misinformation, LLM10 Unbounded Consumption", "Map each item to a gateway control (SEC, DATA, MON) and test for it before launch"),
    ("OWASP Top 10 for Agentic Applications (Dec 2025)", "OWASP", "ASI01 Agent Goal Hijack, ASI02 Tool Misuse, ASI03 Identity and Privilege Abuse, ASI04 Agentic Supply Chain Vulnerabilities, ASI05 Unexpected Code Execution, ASI06 Memory and Context Poisoning, ASI07 Insecure Inter-Agent Communication, ASI08 Cascading Failures, ASI09 Human-Agent Trust Exploitation, ASI10 Rogue Agents", "Map each item to a tool-layer control (TOOL-01 to TOOL-06)"),
    ("MITRE ATLAS", "MITRE", "Knowledge base of adversary tactics and techniques used against AI systems, with case studies", "Threat modelling and red-team plans for Tier 2 and Tier 3 systems"),
    ("CSA AI Controls Matrix (AICM)", "Cloud Security Alliance · Jul 2025", "243 control objectives across 18 domains at launch (v1.1 lists 247), mapped to ISO/IEC 42001 and ISO/IEC 27001", "A ready control catalogue to check yours against, and a vendor questionnaire"),
    ("Secure AI Framework (SAIF)", "Google", "Security principles for building and deploying AI systems", "Security section of the policy and platform design reviews"),
]

FW_DATA = [
    ("ISO/IEC 27001:2022", "ISO/IEC", "Information security management system", "AI systems sit inside your existing ISMS: access control, logging, supplier management"),
    ("ISO/IEC 27701", "ISO/IEC", "Privacy extension to ISO/IEC 27001", "Personal data handling in prompts, logs and training data"),
    ("GDPR", "European Union · law", "Personal data protection, including impact assessments for high-risk processing and rules on solely automated decisions (Article 22)", "DATA controls, Tier 3 decisions about people, records of processing"),
    ("Digital Personal Data Protection Act, 2023 and DPDP Rules, 2025", "India · law", "Consent, notice, purpose limitation, security safeguards and breach notification for digital personal data", "DATA controls, consent and notice for AI features that use personal data"),
    ("NIST Privacy Framework", "NIST, US", "Voluntary framework for managing privacy risk", "Privacy risk method alongside the AI RMF"),
]

FW_ETHICS = [
    ("OECD AI Principles", "OECD · 2019, updated 2024", "Values-based principles: human rights and fairness, transparency, robustness and safety, accountability", "The principles section of your policy, in a form most governments recognise"),
    ("UNESCO Recommendation on the Ethics of AI", "UNESCO · 2021", "Global standard on AI ethics adopted by UNESCO member states", "Ethics commitments and impact-assessment expectations"),
    ("Fairness toolkits: Fairlearn, AI Fairness 360", "Open source", "Metrics and mitigation methods for bias in models and decisions", "Testing Tier 3 systems that make or support decisions about people"),
]

TOOLING = [
    ("AI gateway", "LiteLLM, Envoy AI Gateway, Kong AI Gateway", "Cloudflare AI Gateway, Azure API Management, Portkey"),
    ("Programmable guardrails", "NVIDIA NeMo Guardrails, Guardrails AI", "Amazon Bedrock Guardrails, Azure AI Content Safety, Google Cloud Model Armor"),
    ("Safety and injection classifiers", "Llama Guard and Prompt Guard (Meta)", "Azure Prompt Shields, Bedrock Guardrails prompt attack filter"),
    ("Personal data detection", "Microsoft Presidio", "Google Sensitive Data Protection, Amazon Comprehend PII detection"),
    ("Policy engine", "Open Policy Agent (Rego), Cedar", "Amazon Verified Permissions, Styra"),
    ("Evaluation and red-teaming", "promptfoo, garak, PyRIT", "Managed evaluation in your cloud AI platform"),
]

CROSSWALK = [
    ("GOV: roles and accountability", "NIST AI RMF Govern · ISO/IEC 42001 leadership and planning clauses · India guidelines (accountability)"),
    ("RISK: tiers and approval", "NIST AI RMF Map · ISO/IEC 23894 · EU AI Act risk categories · Singapore agentic framework (bound risks upfront)"),
    ("DATA: data protection", "GDPR · DPDP Act and Rules · ISO/IEC 27701 · OWASP LLM02"),
    ("SEC: security", "OWASP LLM01, LLM05, LLM07 · OWASP ASI01 · MITRE ATLAS · SAIF · CSA AICM"),
    ("TOOL: agents and tools", "OWASP LLM06 Excessive Agency · OWASP ASI02, ASI03, ASI05, ASI08, ASI10 · Singapore agentic framework (human accountability)"),
    ("MON: monitoring and records", "NIST AI RMF Measure and Manage · ISO/IEC 42001 performance evaluation · OWASP LLM10"),
    ("TRN: transparency and oversight", "EU AI Act transparency rules · OECD AI Principles · UNESCO Recommendation"),
]

INVARIANTS = [
    ("Every must has a control", "Each mandatory statement has a control ID, an owner, an enforcement point and the evidence it leaves. A rule with no control is advice, so write it as advice."),
    ("Specifics live in registers, not the policy", "Model names, data-class matrices and tool limits change monthly. Keep them in registers the policy points to, so the policy does not need re-approval for every change."),
    ("Fail closed on high-impact actions", "If the policy engine or approval service is unreachable, high-impact tools are denied and the gateway keeps routing only to the last approved model list."),
    ("Every decision is logged with its control ID and policy version", "That one habit turns runtime enforcement into audit evidence, and lets you answer \u201cwhich rule blocked this?\u201d in seconds."),
    ("Exceptions are time-boxed and visible", "An exception has an owner, an expiry date and an entry in the same decision log. Expired exceptions switch off automatically."),
]

PROBLEMS = [
    {"title": "Staff paste company data into personal AI tools",
     "hear": "People use free chatbots on their own accounts because the approved route is slower or not offered at all.",
     "why": "The policy says no, but there is no approved alternative that is just as easy.",
     "fixes": ["Offer an approved enterprise assistant first, then restrict the alternatives",
               "Use the web proxy to show a warning page that links to the approved tool, rather than a silent block",
               "Short, scenario-based training: what counts as Confidential, with three real examples"]},
    {"title": "Guardrails block too much and teams work around them",
     "hear": "Product teams complain about false positives, and someone quietly calls a provider API directly.",
     "why": "Filters went live in blocking mode with default thresholds and no feedback loop.",
     "fixes": ["Run new filters in shadow mode (log only) for two weeks and review what they would have blocked",
               "Track block rate and false-positive rate per control, and tune thresholds per data class",
               "Give teams a fast exception path with an expiry date, so the honest route is quicker than the workaround",
               "Close direct egress to providers (MODEL-01) so the gateway is the only route"]},
    {"title": "Agents hold credentials that bypass the tool layer",
     "hear": "An agent can call a production API directly with a long-lived key, so TOOL controls never see the call.",
     "why": "Credentials were issued to the agent rather than to the tool gateway.",
     "fixes": ["Issue tool credentials only to the tool gateway; agents get scoped, short-lived tokens through it",
               "Scan agent repositories and configs for provider and API keys in CI",
               "Alert on API calls from agent hosts that did not pass through the gateway"]},
    {"title": "The registers and the code drift apart",
     "hear": "The approved model register lists one set of models, the gateway config allows another.",
     "why": "Registers live in spreadsheets and the gateway config is edited by hand.",
     "fixes": ["Keep registers in git as data the policy engine reads directly",
               "Add a CI test that fails if any routable model is missing from the register",
               "Publish a read-only view of the registers for staff, generated from the same files"]},
    {"title": "AI features switch on inside SaaS tools you already pay for",
     "hear": "A vendor enables an AI assistant in your CRM or office suite, and company data flows to a new processor.",
     "why": "Procurement and admin reviews predate AI features.",
     "fixes": ["Add an AI clause to vendor contracts: notice before enabling AI features, no training on your data, processor list",
               "Review admin settings for AI features each quarter and record the decision in the model register",
               "Treat a newly enabled AI feature as a new use case and tier it"]},
]

SOURCES = [
    ("European Commission: AI Act, regulatory framework and timeline", "https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai"),
    ("NIST AI Risk Management Framework", "https://www.nist.gov/itl/ai-risk-management-framework"),
    ("ISO/IEC 42001:2023 AI management systems", "https://www.iso.org/standard/81230.html"),
    ("OWASP Top 10 for LLM Applications (2025)", "https://genai.owasp.org/llm-top-10/"),
    ("OWASP Top 10 for Agentic Applications (Dec 2025)", "https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/"),
    ("IMDA: Model AI Governance Framework for Agentic AI", "https://www.imda.gov.sg/-/media/imda/files/about/emerging-tech-and-research/artificial-intelligence/mgf-for-agentic-ai.pdf"),
    ("Cloud Security Alliance: AI Controls Matrix", "https://cloudsecurityalliance.org/artifacts/ai-controls-matrix-v1-1"),
    ("MITRE ATLAS", "https://atlas.mitre.org/"),
    ("Open Policy Agent: policy language", "https://www.openpolicyagent.org/docs/policy-language"),
    ("OECD AI Principles", "https://oecd.ai/en/ai-principles"),
    ("UNESCO Recommendation on the Ethics of Artificial Intelligence", "https://www.unesco.org/en/artificial-intelligence/recommendation-ethics"),
]

RELATED = [
    ("Multi-agent orchestration (reference architecture): approval gates and tool allow-lists in context", "/toolkits/reference-architectures/multi-agent-orchestration/"),
    ("Blueprint: MCP enterprise tool gateway", "/blueprints/mcp-enterprise-tool-gateway/"),
    ("Blueprint: AI gateway, semantic caching and policy-as-code guardrails", "/blueprints/ai-gateway-semantic-cache-guardrails/"),
    ("AI data security: how to stop company data leaking into LLMs", "/thoughts/ai-data-security-protect-company-data/"),
    ("Securing your agent's internal records against prompt injection", "/thoughts/prompt-injection-agent-internal-records/"),
    ("Is it safe to use ChatGPT or other AI tools at work? (for staff)", "/answers/use-ai-at-work-safely/"),
]

POLICY = {
    "path": PATH,
    "seo_title": "Enterprise AI Policy Template with Runtime Controls (2027)",
    "seo_desc": ("How to write a short, approvable enterprise AI policy where every rule maps to a control enforced at the AI "
                 "gateway and tool-calling layer: 12-section structure, sample clauses, control map, policy-as-code, and "
                 "NIST, ISO 42001, EU AI Act, OWASP and other frameworks."),
    "checked": "25 Dec 2026",
    "modified": "2026-12-25",
}
