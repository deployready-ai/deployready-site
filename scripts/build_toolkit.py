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
    inv = "".join(f'<li><strong>{e(t)}.</strong> {e(d)}</li>' for t, d in a["invariants"])
    related = "".join(f'<li><a href="{h}">{e(t)}</a></li>' for t, h in a["related"])

    schema = {"@context": "https://schema.org", "@type": "TechArticle", "headline": a["seo_title"],
              "description": a["seo_desc"], "url": SITE + a["path"], "dateModified": "2026-12-21",
              "proficiencyLevel": "Expert", "publisher": {"@type": "Organization", "name": "DeployReady", "url": SITE},
              "isPartOf": {"@type": "WebPage", "name": "DeployReady AI Toolkit", "url": SITE + "/toolkits/"}}
    body = f"""<header class="page-hero ra-hero">
  <div class="container">
    <p class="crumbs"><a href="/toolkits/">Toolkit</a> · Reference architectures</p>
    <span class="eyebrow">Reference architecture · v1.0</span>
    <h1>{a["h1"]}</h1>
    <p class="lede">{e(a["lede"])}</p>
    <p class="meta">Checked 21 Dec 2026 · vendor-neutral: every product named has an alternative in the stack table</p>
  </div>
</header>
<main class="ra-main">
  <section class="ra-stage" aria-label="Architecture diagram">
    <div class="ra-toolbar">
      <div class="ra-tabs" role="tablist" aria-label="Diagram mode">{tabs}</div>
      <div class="ra-actions">
        <button type="button" class="ra-btn" data-play>▶ Play one turn</button>
        <button type="button" class="ra-btn ghost" data-download>Download SVG</button>
      </div>
    </div>
    <p class="ra-hint">Hover or tap any component to trace its connections. On a phone, scroll the diagram sideways or pinch to zoom.</p>
    <div class="ra-scroll">{figs}</div>
    <p class="ra-step" aria-live="polite"></p>
  </section>

  <div class="container ra-doc">
    <section id="hops">
      <h2>One turn, hop by hop</h2>
      <p>The numbered badges in the diagram follow a single user turn. Use the tabs above to switch between the voice and text-only paths.</p>
      {hop_tables}
    </section>

    <section id="components">
      <h2>Components, protocols and what happens when each one fails</h2>
      <p>A design review should be able to point at any box and ask "what if this is down?". This table is the answer for every box.</p>
      {table(["Layer", "Component", "Technology", "Protocol", "Failure mode → fallback"], a["components"], "ra-comp-table")}
    </section>

    <section id="latency">
      <h2>End-to-end latency budget</h2>
      <p>Budgets to design against, not vendor benchmarks: measure every hop as its own span in your traces and alert on the hop that drifts, not only on the total.</p>
      {budget_tables}
    </section>

    <section id="problems">
      <h2>Common problems in production, and how to fix them</h2>
      <p>The issues voice agent teams run into most once real callers arrive: misheard names and email addresses, long pauses while the agent thinks, cut-offs and made-up details. Each one lists what you notice, why it happens and the fixes that work.</p>
      <div class="ra-probs">{probs}</div>
      <div class="ra-cta ra-cta-prob">
        <div>
          <h3>Seeing a problem that isn't on this list?</h3>
          <p>Every deployment has its own edge cases: an unusual accent mix, a legacy phone system, a strict compliance rule. Describe what you're seeing and DeployReady practitioners will reply by email with ideas for your setup.</p>
        </div>
        <div class="ra-cta-btns">
          <a class="btn-primary" href="/ask/">Ask DeployReady</a>
          <a class="ra-mail" href="mailto:info@deployready.ai?subject=Voice%20agent%20problem">or email info@deployready.ai</a>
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


def main():
    for a in D.ARCHITECTURES:
        page(a)
    from stamp_assets import stamp
    print(f"  stamped asset versions in {stamp()} pages")


if __name__ == "__main__":
    main()
