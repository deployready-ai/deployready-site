#!/usr/bin/env python3
"""Builds the Toolkit reference-architecture pages from scripts/refarch_data.py.

    python3 scripts/build_toolkit.py

Each architecture gets /toolkits/reference-architectures/<slug>/ with an
interactive 1920x1080 SVG (one per mode, e.g. voice and text-only), the hop
table, component table with failure modes, latency budget, design invariants
and stack choices. Run it after build_pages.py; stamp_assets.py runs at the end.
"""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build_pages import SITE, footer, head, nav, write  # noqa: E402
import refarch_data as D  # noqa: E402
import refarch_svg as R  # noqa: E402

e = html.escape
FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700'
         '&family=JetBrains+Mono:wght@500;700&display=swap"/>\n<link rel="stylesheet" href="/assets/css/refarch.css"/>\n')


def table(head_cells, rows, cls=""):
    th = "".join(f'<th scope="col">{e(h)}</th>' for h in head_cells)
    body = []
    for r in rows:
        cells = f'<th scope="row">{e(r[0])}</th>' + "".join(
            f'<td data-label="{e(h)}">{e(c)}</td>' for h, c in zip(head_cells[1:], r[1:]))
        body.append(f"<tr>{cells}</tr>")
    return f'<div class="ans-table-wrap"><table class="ans-table {cls}"><thead><tr>{th}</tr></thead><tbody>{"".join(body)}</tbody></table></div>'


COPY_DEFAULT = {
    "play": "Play one turn",
    "hops_h2": "One turn, hop by hop",
    "hops_intro": "The numbered badges in the diagram follow a single user turn. Use the tabs above to switch between the voice and text-only paths.",
    "budget_h2": "End-to-end latency budget",
    "budget_intro": ("Budgets to design against, not vendor benchmarks: measure every hop as its own span in your traces "
                     "and alert on the hop that drifts, not only on the total."),
    "problems_intro": ("The issues voice agent teams run into most once real callers arrive: misheard names and email addresses, "
                       "long pauses while the agent thinks, cut-offs and made-up details. Each one lists what you notice, why it happens and the fixes that work."),
    "problems_cta": ("Every deployment has its own edge cases: an unusual accent mix, a legacy phone system, a strict compliance rule. "
                     "Describe what you're seeing and DeployReady practitioners will reply by email with ideas for your setup."),
    "mail_subject": "Voice%20agent%20problem",
}


def section(x):
    """An extra prose section: blocks of ("p", text), ("table", (head, rows)), ("stats", [(num, label, source, url)])."""
    out = [f'    <section id="{x["id"]}">\n      <h2>{e(x["h2"])}</h2>']
    for kind, v in x["blocks"]:
        if kind == "p":
            out.append(f"      <p>{e(v)}</p>")
        elif kind == "table":
            out.append("      " + table(v[0], v[1], "ra-x-table"))
        elif kind == "stats":
            out.append('      <div class="ra-stats">' + "".join(
                f'<div class="ra-stat"><strong>{e(n)}</strong><span>{e(l)}</span><a href="{u}" rel="noopener">{e(src)}</a></div>'
                for n, l, src, u in v) + "</div>")
    out.append("    </section>\n")
    return "\n".join(out)


def page(a):
    R.check(a)
    modes = list(a["modes"])
    tabs = "".join(
        f'<button type="button" role="tab" class="ra-tab" data-mode="{m}" aria-selected="{"true" if i == 0 else "false"}">{e(a["modes"][m]["label"])}</button>'
        for i, m in enumerate(modes))
    figs = "".join(
        f'<div class="ra-canvas" data-mode="{m}"{"" if i == 0 else " hidden"}>{R.render(a, m)}</div>' for i, m in enumerate(modes))

    hop_tables = "".join(
        f'<div class="ra-hops" data-mode="{m}"{"" if i == 0 else " hidden"}>'
        + table(["#", "From → to", "Protocol", "What happens"], a["hops"][m], "ra-hop-table") + "</div>"
        for i, m in enumerate(modes))
    budget_tables = "".join(
        f'<div class="ra-budget" data-mode="{m}"{"" if i == 0 else " hidden"}>'
        + table(["Hop", "Budget", "Span to watch", "What usually breaks it"], a["budget"][m], "ra-budget-table") + "</div>"
        for i, m in enumerate(modes))
    probs = "".join(
        f'<details class="ra-prob"{" open" if i < 2 else ""}><summary>{e(p["title"])}</summary>'
        f'<p><strong>What you notice:</strong> {e(p["hear"])}</p><p><strong>Why it happens:</strong> {e(p["why"])}</p>'
        f'<p class="ra-fix-h">How to fix it</p><ul>' + "".join(f"<li>{e(f)}</li>" for f in p["fixes"]) + "</ul></details>"
        for i, p in enumerate(a.get("problems", [])))
    c = dict(COPY_DEFAULT, **a.get("copy", {}))
    if len(modes) < 2:
        tabs = ""
    extra = "".join(section(x) for x in a.get("sections", []))
    inv = "".join(f'<li><strong>{e(t)}.</strong> {e(d)}</li>' for t, d in a["invariants"])
    related = "".join(f'<li><a href="{h}">{e(t)}</a></li>' for t, h in a["related"])

    schema = {"@context": "https://schema.org", "@type": "TechArticle", "headline": a["seo_title"],
              "description": a["seo_desc"], "url": SITE + a["path"], "dateModified": a.get("modified", "2026-12-21"),
              "proficiencyLevel": "Expert", "publisher": {"@type": "Organization", "name": "DeployReady", "url": SITE},
              "isPartOf": {"@type": "WebPage", "name": "DeployReady AI Toolkit", "url": SITE + "/toolkits/"}}
    body = f"""<header class="page-hero ra-hero">
  <div class="container">
    <p class="crumbs"><a href="/toolkits/">Toolkit</a> · Reference architectures</p>
    <span class="eyebrow">Reference architecture · v1.0</span>
    <h1>{a["h1"]}</h1>
    <p class="lede">{e(a["lede"])}</p>
    <p class="meta">Checked {a.get("checked", "21 Dec 2026")} · vendor-neutral: every product named has an alternative in the stack table</p>
  </div>
</header>
<main class="ra-main">
  <section class="ra-stage" aria-label="Architecture diagram">
    <div class="ra-toolbar">
      <div class="ra-tabs" role="tablist" aria-label="Diagram mode">{tabs}</div>
      <div class="ra-actions">
        <button type="button" class="ra-btn" data-play data-label="▶ {c["play"]}">▶ {c["play"]}</button>
        <button type="button" class="ra-btn ghost" data-download>Download SVG</button>
      </div>
    </div>
    <p class="ra-hint">Hover or tap any component to trace its connections. On a phone, scroll the diagram sideways or pinch to zoom.</p>
    <div class="ra-scroll">{figs}</div>
    <p class="ra-step" aria-live="polite"></p>
  </section>

  <div class="container ra-doc">
    <section id="hops">
      <h2>{c["hops_h2"]}</h2>
      <p>{c["hops_intro"]}</p>
      {hop_tables}
    </section>
{extra}

    <section id="components">
      <h2>Components, protocols and what happens when each one fails</h2>
      <p>A design review should be able to point at any box and ask "what if this is down?". This table is the answer for every box.</p>
      {table(["Layer", "Component", "Technology", "Protocol", "Failure mode → fallback"], a["components"], "ra-comp-table")}
    </section>

    <section id="latency">
      <h2>{c["budget_h2"]}</h2>
      <p>{c["budget_intro"]}</p>
      {budget_tables}
    </section>

    <section id="problems">
      <h2>Common problems in production, and how to fix them</h2>
      <p>{c["problems_intro"]}</p>
      <div class="ra-probs">{probs}</div>
      <div class="ra-cta ra-cta-prob">
        <div>
          <h3>Seeing a problem that isn't on this list?</h3>
          <p>{c["problems_cta"]}</p>
        </div>
        <div class="ra-cta-btns">
          <a class="btn-primary" href="/ask/">Ask DeployReady</a>
          <a class="ra-mail" href="mailto:info@deployready.ai?subject={c["mail_subject"]}">or email info@deployready.ai</a>
        </div>
      </div>
    </section>

    <section id="invariants">
      <h2>Five production design invariants</h2>
      <p>Rules that hold in every layer. If a change breaks one of these, it does not ship.</p>
      <ol class="ra-inv">{inv}</ol>
    </section>

    <section id="stack">
      <h2>Technology slots: the default and when to swap it</h2>
      {table(["Slot", "Default in this design", "Alternatives", "Pick the alternative when"], a["stack"], "ra-stack-table")}
    </section>

    <section class="ra-cta">
      <div>
        <h2>Reviewing a design like this?</h2>
        <p>Send us your diagram or your question about any layer, from barge-in handling to tenant isolation. Practitioners reply by email.</p>
      </div>
      <a class="btn-primary" href="/ask/">Ask an expert</a>
    </section>

    <section id="related">
      <h2>Go deeper</h2>
      <ul class="ra-related">{related}</ul>
    </section>
  </div>
</main>
"""
    html_out = head(a["seo_title"], a["seo_desc"], a["path"], schema=schema, og_type="article", extra=FONTS)
    html_out += nav("toolkits") + body + footer('<script src="/assets/js/refarch.js" defer></script>\n')
    write(a["path"].strip("/") + "/index.html", html_out)


def steps(items, cls):
    return f'<ol class="{cls}">' + "".join(
        f'<li><span class="n">{e(n)}</span><strong>{e(t)}</strong><span>{e(d)}</span></li>' for n, t, d in items) + "</ol>"


def policy_page():
    import policy_data as P
    p = P.POLICY
    clauses = "".join(
        f'<div class="pol-clause"><p class="pol-bad"><span>Vague</span>{e(v)}</p>'
        f'<p class="pol-good"><span>Enforceable</span>{e(g)}</p><p class="pol-where">Enforced at: {e(w)}</p></div>'
        for v, g, w in P.CLAUSES)
    probs = "".join(
        f'<details class="ra-prob"{" open" if i < 2 else ""}><summary>{e(x["title"])}</summary>'
        f'<p><strong>What you notice:</strong> {e(x["hear"])}</p><p><strong>Why it happens:</strong> {e(x["why"])}</p>'
        f'<p class="ra-fix-h">How to fix it</p><ul>' + "".join(f"<li>{e(f)}</li>" for f in x["fixes"]) + "</ul></details>"
        for i, x in enumerate(P.PROBLEMS))
    inv = "".join(f'<li><strong>{e(t)}.</strong> {e(d)}</li>' for t, d in P.INVARIANTS)
    related = "".join(f'<li><a href="{h}">{e(t)}</a></li>' for t, h in P.RELATED)
    sources = "".join(f'<li><a href="{e(u)}" rel="noopener" target="_blank">{e(t)}</a></li>' for t, u in P.SOURCES)
    fw_head = ["Framework", "From", "What it covers", "Use it in your policy for"]
    toc = [("structure", "Policy structure"), ("clauses", "Enforceable clauses"), ("controls", "Clause-to-control map"),
           ("code", "Policy as code"), ("tiers", "Risk tiers"), ("frameworks", "Frameworks"), ("tooling", "Guardrail tooling"),
           ("problems", "Common problems")]
    toc_html = "".join(f'<a href="#{i}">{e(t)}</a>' for i, t in toc)

    schema = {"@context": "https://schema.org", "@type": "TechArticle", "headline": p["seo_title"],
              "description": p["seo_desc"], "url": SITE + p["path"], "dateModified": p["modified"],
              "proficiencyLevel": "Expert", "publisher": {"@type": "Organization", "name": "DeployReady", "url": SITE},
              "isPartOf": {"@type": "WebPage", "name": "DeployReady AI Toolkit", "url": SITE + "/toolkits/"}}
    body = f"""<header class="page-hero ra-hero">
  <div class="container">
    <p class="crumbs"><a href="/toolkits/">Toolkit</a> · AI governance</p>
    <span class="eyebrow">Governance template · free preview</span>
    <h1>Enterprise AI policy, <em>enforced at runtime.</em></h1>
    <p class="lede">A short policy leadership can approve in one meeting, where every \u201cmust\u201d maps to a control your AI gateway or tool-calling layer enforces and logs. Below: the 12-section structure, enforceable sample clauses, the clause-to-control map, a policy-as-code example, risk tiers, and the frameworks it lines up with for guardrails, data security and ethical AI.</p>
    <p class="meta">Checked {p["checked"]} · vendor-neutral · not legal advice: have your legal and compliance teams review anything you adopt</p>
  </div>
</header>
<main class="ra-main">
  <div class="container ra-doc">
    <div class="pol-toc" role="navigation" aria-label="On this page">{toc_html}</div>

    <section id="why">
      <h2>Why most AI policies fail, and the fix</h2>
      <p>Most enterprise AI policies are long documents of principles that nobody can test. Staff can't tell what is allowed, engineers can't build to them, and auditors get no evidence. The fix is one design rule: keep the policy short and plain, and give every mandatory statement a control ID, an owner, an enforcement point and the evidence it leaves.</p>
      <p>Principles and rules go in the policy. The specifics that change often (which models, which data classes, which tools and limits) live in registers and policy-as-code that the gateway and tool layer read, so they can change without re-approving the policy.</p>
      {steps(P.FLOW, "pol-flow")}
      {table(["Layer", "What it holds", "Who approves", "How often it changes"], P.LAYERS, "ra-x-table")}
    </section>

    <section id="structure">
      <h2>The policy document: 12 sections, about 8 to 10 pages</h2>
      <p>The structure below fits on a single table of contents. The control IDs in the last column are the hooks to the control catalogue; the rest of this page shows how each one is enforced.</p>
      {table(["#", "Section", "What it says", "Length", "Control IDs"], P.SECTIONS, "pol-sec-table")}
    </section>

    <section id="clauses">
      <h2>Writing clauses that can be enforced</h2>
      <p>Each clause states one obligation, uses <strong>must</strong> or <strong>must not</strong>, names an owner, points to a register for the specifics, and carries a control ID. If a rule can't be checked by a system or an audit, write it as guidance instead.</p>
      <div class="pol-clauses">{clauses}</div>
    </section>

    <section id="controls">
      <h2>Clause-to-control map: gateway, tool layer and pipeline</h2>
      <p>The AI gateway sees every model call, so it enforces data, model, security and cost rules. The tool layer (a tool or MCP gateway in front of your APIs) sees every action an agent takes, so it enforces permissions, limits and approvals. The delivery pipeline enforces the review rules before anything ships.</p>
      {table(["Control", "Policy rule", "Enforcement point", "How it is enforced at runtime", "Evidence it leaves"], P.CONTROLS, "pol-ctl-table")}
    </section>

    <section id="code">
      <h2>Policy as code: what runs at the gateway and tool layer</h2>
      <p>At runtime, the gateway or tool layer asks a policy engine for a decision on every call and enforces the answer. Rules live in git, are reviewed like code and are tested in CI, and every decision records which control applied and which policy version was live.</p>
      {steps(P.RUNTIME_STEPS, "pol-flow pol-flow-run")}
      <h3>Gateway policy (illustrative configuration)</h3>
      <p>Map these keys to your gateway's own configuration format. The comments carry the control IDs, which is what links a line of config to a clause in the approved policy.</p>
      <pre class="pol-code"><code>{e(P.GATEWAY_YAML)}</code></pre>
      <h3>Tool-call decision in Rego (Open Policy Agent)</h3>
      <p>The tool layer sends the agent, tool and arguments; the policy returns <code>allow</code>, <code>needs_approval</code> or <code>deny</code> with the control IDs. The tool catalogue and agent allow-lists are loaded as data, so changing a limit is a register change, not a code change. Cedar is a good alternative if you prefer a policy language built for authorisation.</p>
      <pre class="pol-code"><code>{e(P.REGO)}</code></pre>
    </section>

    <section id="tiers">
      <h2>Risk tiers: what each tier must pass before launch</h2>
      <p>Tiers keep low-risk use fast and put the effort where harm is possible. The runtime column is cumulative.</p>
      {table(["Tier", "Typical examples", "Before launch", "Runtime controls"], P.TIERS, "ra-x-table")}
    </section>

    <section id="frameworks">
      <h2>Frameworks the policy lines up with</h2>
      <p>No single framework covers everything. Most enterprises anchor governance on the NIST AI RMF or ISO/IEC 42001, use the OWASP lists for security controls, and add the laws that apply where they operate. Use the crosswalk at the end to show auditors which framework each control family answers.</p>
      <h3>Governance, risk and regulation</h3>
      {table(fw_head, P.FW_GOVERNANCE, "ra-x-table")}
      <h3>Security and guardrails</h3>
      {table(fw_head, P.FW_SECURITY, "ra-x-table")}
      <h3>Data security and privacy</h3>
      {table(fw_head, P.FW_DATA, "ra-x-table")}
      <h3>Ethical and responsible AI</h3>
      {table(fw_head, P.FW_ETHICS, "ra-x-table")}
      <h3>Crosswalk: control family to frameworks</h3>
      {table(["Control family", "Frameworks it answers"], P.CROSSWALK, "ra-x-table")}
    </section>

    <section id="tooling">
      <h2>Guardrail tooling: what to enforce the controls with</h2>
      <p>Each slot has open-source and managed options. Pick by where your models run and what your security team already operates; the policy and control IDs stay the same whichever you choose.</p>
      {table(["Slot", "Open source", "Managed"], P.TOOLING, "ra-x-table")}
    </section>

    <section id="invariants">
      <h2>Five rules that keep the policy and the controls in sync</h2>
      <ol class="ra-inv">{inv}</ol>
    </section>

    <section id="problems">
      <h2>Common problems when the policy goes live, and how to fix them</h2>
      <div class="ra-probs">{probs}</div>
      <div class="ra-cta ra-cta-prob">
        <div>
          <h3>Working on a policy or a control we haven't covered?</h3>
          <p>Every organisation has its own mix of regulators, vendors and legacy systems. Describe what you're working on and DeployReady practitioners will reply by email with ideas for your setup.</p>
        </div>
        <div class="ra-cta-btns">
          <a class="btn-primary" href="/ask/">Ask DeployReady</a>
          <a class="ra-mail" href="mailto:info@deployready.ai?subject=AI%20policy%20question">or email info@deployready.ai</a>
        </div>
      </div>
    </section>

    <section class="ra-cta">
      <div>
        <h2>The full template is coming to the Toolkit</h2>
        <p>The editable policy, control catalogue, registers and risk-tiering worksheet are part of the AI Governance Policy Templates. Join the launch list to hear first.</p>
      </div>
      <a class="btn-primary" href="/toolkits/#waitlist">Join the launch list</a>
    </section>

    <section id="sources">
      <h2>Sources</h2>
      <p>Framework details were checked on each publisher's own page on {p["checked"]}. Laws and frameworks change: check the current text before you rely on a date.</p>
      <ul class="ra-related">{sources}</ul>
    </section>

    <section id="related">
      <h2>Go deeper</h2>
      <ul class="ra-related">{related}</ul>
    </section>
  </div>
</main>
"""
    html_out = head(p["seo_title"], p["seo_desc"], p["path"], schema=schema, og_type="article", extra=FONTS)
    html_out += nav("toolkits") + body + footer()
    write(p["path"].strip("/") + "/index.html", html_out)


def main():
    for a in D.ARCHITECTURES:
        page(a)
    policy_page()
    from stamp_assets import stamp
    print(f"  stamped asset versions in {stamp()} pages")


if __name__ == "__main__":
    main()
