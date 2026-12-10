// DeployReady: "Ship It", the pilot-to-production simulation.
// Eight decisions move four meters (Speed, Trust, Value, Budget). The final
// meters decide the ending, the score and the "deployment personality".
(function () {
  var root = document.getElementById('shipit');
  if (!root) return;

  var SITE = 'https://deployready.ai/ship-it/';
  var START = 50;
  var METERS = [
    { k: 's', label: 'Speed' },
    { k: 't', label: 'Trust' },
    { k: 'v', label: 'Value' },
    { k: 'b', label: 'Budget' }
  ];
  var BP = {
    gateway: { href: '/blueprints/ai-gateway-semantic-cache-guardrails/', label: 'AI Gateway with Semantic Cache & Guardrails' },
    rag: { href: '/blueprints/agentic-rag-self-correcting/', label: 'Agentic RAG with Self-Correcting Retrieval' },
    mcp: { href: '/blueprints/mcp-enterprise-tool-gateway/', label: 'MCP Enterprise Tool Gateway' }
  };

  // verdict: best | mixed | risky
  var SCENARIOS = [
    {
      title: 'The mandate',
      text: 'After a board meeting, the CEO asks you to “do something with AI” this quarter. You have a small team and a modest budget. Where do you start?',
      options: [
        { label: 'Roll out a general-purpose AI chatbot to all 4,000 staff in six weeks.', d: { s: 15, t: -10, v: -10, b: -10 }, verdict: 'risky',
          outcome: 'Week one is a hit. By week six, usage has dropped by two-thirds and nobody can say what it improved.',
          lesson: 'Broad tools without a target workflow are easy to launch and hard to justify. Start where you can measure a before and after.' },
        { label: 'Pick one painful, measurable workflow (claims triage) and record today’s baseline: 3 days per claim.', d: { s: 5, t: 5, v: 15, b: 5 }, verdict: 'best',
          outcome: 'The team has a clear target and a number to beat. Finance knows exactly what success looks like.',
          lesson: 'Production AI starts with a workflow, an owner and a baseline metric. Without a baseline you can’t prove value, however good the model is.' },
        { label: 'Commission a 12-week enterprise AI strategy study before building anything.', d: { s: -15, t: 5, v: -5, b: -10 }, verdict: 'mixed',
          outcome: 'You get a polished 80-page deck. Meanwhile a competitor ships, and the board asks what you’ve built.',
          lesson: 'Strategy matters, but test it against one real use case. You learn fastest by shipping something small and governed.' }
      ]
    },
    {
      title: 'Choosing the model',
      text: 'Claims triage needs a model that can read claim forms, policies and emails. Which approach do you take?',
      options: [
        { label: 'Use the largest frontier model for every request.', d: { s: 5, t: 0, v: 5, b: -15 }, verdict: 'mixed',
          outcome: 'Quality is excellent. Your forecast says run costs will be 4× the budget at full volume.',
          lesson: 'Most requests don’t need your most expensive model. Route simple cases to smaller models and save the big one for hard cases.' },
        { label: 'Fine-tune an open-source model on your own GPUs from day one.', d: { s: -15, t: 5, v: 0, b: -10 }, verdict: 'risky',
          outcome: 'Three months in, the team is still tuning infrastructure, and not a single claim handler has used it.',
          lesson: 'Fine-tuning and self-hosting can pay off at scale, but rarely on day one. Prove the workflow first, then optimise.' },
        { label: 'Start with a hosted mid-tier model behind an AI gateway, so you can swap or route models later.', d: { s: 10, t: 0, v: 5, b: 10 }, verdict: 'best', bp: 'gateway',
          outcome: 'You’re live in a sandbox within a week, with cost tracking per request and the freedom to change models without rewriting the app.',
          lesson: 'An AI gateway gives you routing, cost controls and logging in one place, and keeps you from being locked in to one vendor.' }
      ]
    },
    {
      title: 'The data problem',
      text: 'The model needs your policy documents. There are 4,000 PDFs, and about a third of them are out of date.',
      options: [
        { label: 'Index everything as it is. The model will figure it out.', d: { s: 10, t: -15, v: -5, b: 0 }, verdict: 'risky',
          outcome: 'Answers come back fast, and some of them quote policies retired two years ago.',
          lesson: 'Retrieval quality caps answer quality. Outdated or duplicate documents turn into confident wrong answers.' },
        { label: 'Clean and tag the 200 documents behind 80% of claims, and make every answer cite its source.', d: { s: 0, t: 10, v: 10, b: -5 }, verdict: 'best', bp: 'rag',
          outcome: 'Coverage is narrower, but every answer links to the clause it came from. Reviewers trust it within a week.',
          lesson: 'Curate the small set of documents that matter most, and require citations. It’s faster than cleaning everything and much easier to audit.' },
        { label: 'Wait for the enterprise data platform project to finish first (18 months).', d: { s: -20, t: 5, v: -5, b: 0 }, verdict: 'risky',
          outcome: 'The data platform slips to 24 months. Your pilot slips with it.',
          lesson: 'Don’t let a perfect data foundation block a focused use case. Fix the data your first workflow needs, and feed the lessons back.' }
      ]
    },
    {
      title: 'Launch pressure',
      text: 'The demo hit 94% accuracy. Risk asks for an audit trail before launch. Launch is in two weeks.',
      options: [
        { label: 'Launch on schedule and add logging afterwards.', d: { s: 10, t: -20, v: 5, b: 0 }, verdict: 'risky',
          outcome: 'You hit the date. Two weeks later an auditor asks why a claim was flagged, and nobody can answer.',
          lesson: 'If you can’t explain a decision after the fact, you can’t defend it. Logging and traceability are launch requirements, not extras.' },
        { label: 'Delay three weeks and build the full audit trail first.', d: { s: -10, t: 10, v: 0, b: -5 }, verdict: 'mixed',
          outcome: 'Risk signs off happily, but the business sponsor starts asking whether AI is worth the wait.',
          lesson: 'Governance is non-negotiable, but it doesn’t have to be all-or-nothing. Look for a smaller, safer way to start learning sooner.' },
        { label: 'Launch to 5% of claims with a human reviewer on every decision and logging from day one.', d: { s: 10, t: 10, v: 5, b: 0 }, verdict: 'best',
          outcome: 'You’re live on schedule with real data flowing, and Risk has full visibility. The team learns more in two weeks than in two months of demos.',
          lesson: 'A staged rollout with a human in the loop lets you learn from real traffic while keeping risk small. Widen it as the evidence builds.' }
      ]
    },
    {
      title: 'Measuring quality',
      text: 'The pilot is live. A senior leader asks: “How do we know it’s actually good?”',
      options: [
        { label: 'Survey the five power users. They love it.', d: { s: 5, t: -10, v: -5, b: 0 }, verdict: 'risky',
          outcome: 'Enthusiasm is high. Then a prompt change quietly breaks date handling, and nobody notices for a week.',
          lesson: 'Opinions aren’t measurements. Without a fixed test set, every change is a gamble.' },
        { label: 'Build an evaluation set of 300 past claims with known outcomes, and run it on every change.', d: { s: 5, t: 10, v: 5, b: -5 }, verdict: 'best',
          outcome: 'You can show accuracy by claim type, catch regressions before users do, and ship changes with confidence.',
          lesson: 'An evaluation set built from real cases is the most useful asset in production AI. It makes every later decision faster and safer.' },
        { label: 'Point to the model vendor’s benchmark scores.', d: { s: 5, t: -10, v: 0, b: 0 }, verdict: 'risky',
          outcome: 'The benchmarks are impressive. They say nothing about your products, your formats or your edge cases.',
          lesson: 'Public benchmarks measure general ability. Only evaluations on your own data tell you whether it works for your workflow.' }
      ]
    },
    {
      title: 'The cost spike',
      text: 'Week three: token costs are running at 3× the forecast. The new agent features loop on ambiguous claims.',
      options: [
        { label: 'Turn off the agent features.', d: { s: 0, t: 0, v: -15, b: 10 }, verdict: 'mixed',
          outcome: 'Costs drop, and so does the time saving that made the pilot worth doing.',
          lesson: 'Cutting capability is the bluntest cost lever. Fix the cause before you remove the value.' },
        { label: 'Add step limits, cache repeated questions and route easy claims to a smaller model.', d: { s: 0, t: 0, v: 0, b: 20 }, verdict: 'best', bp: 'gateway',
          outcome: 'Costs fall below forecast within a week, and claim handlers notice no difference.',
          lesson: 'Cap agent steps, cache repeated requests and route by difficulty. Cost control is an architecture decision, not just a finance one.' },
        { label: 'Ask the CFO for a bigger budget.', d: { s: 0, t: -5, v: 5, b: -10 }, verdict: 'risky',
          outcome: 'You get the money, along with a monthly cost review and a sceptical CFO.',
          lesson: 'Unexplained cost overruns spend credibility as well as money. Come with a fix, not just a request.' }
      ]
    },
    {
      title: 'The incident',
      text: 'A reviewer catches a draft customer letter that cites a policy clause that doesn’t exist.',
      options: [
        { label: 'Quietly tweak the prompt and move on.', d: { s: 5, t: -15, v: 0, b: 0 }, verdict: 'risky',
          outcome: 'It happens again a month later, and this time the letter is sent. Now it’s a customer complaint.',
          lesson: 'Hallucinations are a system problem, not a prompt problem. Untracked fixes hide the risk instead of reducing it.' },
        { label: 'Pause auto-drafted letters, add a citation-check guardrail, log the incident and brief Risk.', d: { s: -5, t: 15, v: 0, b: 0 }, verdict: 'best', bp: 'gateway',
          outcome: 'Letters resume within a week, with every clause checked against its source. Risk now sees you as a partner, not a problem.',
          lesson: 'Treat AI incidents like any production incident: contain it, fix the root cause, add a check and share what you learned.' },
        { label: 'Remove AI from customer communications entirely.', d: { s: -5, t: 5, v: -15, b: 0 }, verdict: 'mixed',
          outcome: 'The risk goes away, and so does a third of the time saving.',
          lesson: 'Over-correcting after one incident throws away value. Guardrails and human review usually fix the problem without abandoning the use case.' }
      ]
    },
    {
      title: 'Time to scale',
      text: 'The pilot cut claim handling time by 35%. The board wants AI in six more departments next quarter.',
      options: [
        { label: 'Copy the pilot into all six departments at once.', d: { s: 10, t: -10, v: 5, b: -10 }, verdict: 'risky',
          outcome: 'Six teams, six copies of the code and six sets of prompts drifting apart. Support tickets pile up.',
          lesson: 'Copy-paste scaling multiplies every weakness. What worked once needs to become shared infrastructure first.' },
        { label: 'Turn what you built into a shared platform (gateway, evaluations, monitoring, governance) and onboard two departments first.', d: { s: 10, t: 5, v: 10, b: 10 }, verdict: 'best', bp: 'mcp',
          outcome: 'Department two goes live in three weeks instead of three months, reusing everything you built.',
          lesson: 'Your second use case should cost far less than your first. Shared platforms for routing, evaluation and governance make that possible.' },
        { label: 'Let each department choose its own AI vendor.', d: { s: 5, t: -10, v: 0, b: -15 }, verdict: 'risky',
          outcome: 'Within a quarter you have five vendors, three data agreements and no single view of risk.',
          lesson: 'Decentralised buying feels fast but fragments governance and cost. Give teams freedom on top of a common platform.' }
      ]
    }
  ];

  var ARCHETYPES = {
    pragmatic: { name: 'The Pragmatic Shipper', body: 'You balance speed, safety, value and cost like a seasoned production lead. Teams that think like you are the ones that beat the 88%.' },
    speed: { name: 'The Speed Runner', body: 'You move fast and get things live. Pair that instinct with evaluations and guardrails, and what you ship will stay shipped.' },
    trust: { name: 'The Guardian', body: 'Nothing gets past you. Your systems are safe and auditable. Next step: ship smaller, sooner, to prove value faster.' },
    value: { name: 'The Value Hunter', body: 'You keep everyone focused on outcomes. Watch the cost and governance foundations that let that value scale.' },
    budget: { name: 'The Cost Hawk', body: 'You protect every dollar. Make sure frugality doesn’t starve the evaluation and governance work that protects value.' }
  };
  var VERDICT = { best: 'Strong call', mixed: 'Trade-off', risky: 'Risky call' };
  var ROLES = {
    student: { label: 'Student', next: 'Learn the patterns behind every decision', links: [['/blueprints/', 'Study the production blueprints'], ['/radar/', 'Follow the AI Radar']] },
    professional: { label: 'Professional', next: 'Take these patterns to work', links: [['/blueprints/', 'See the reference architectures'], ['/ask/?source=ship-it', 'Ask DeployReady a question']] },
    executive: { label: 'Executive', next: 'Turn the lessons into a plan', links: [['/radar/', 'Scan the AI Radar'], ['/toolkits/', 'Join the Toolkit launch list']] }
  };

  var state;
  function track(name, params) { if (window.gtag) window.gtag('event', name, params || {}); }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function clamp(n) { return Math.max(0, Math.min(100, n)); }
  function scoreOf(m) { return Math.round((m.s + m.t + m.v + m.b) / 4); }
  function best() { try { return parseInt(localStorage.getItem('dr_shipit_best'), 10) || 0; } catch (e) { return 0; } }
  function saveBest(n) { try { if (n > best()) localStorage.setItem('dr_shipit_best', String(n)); } catch (e) {} }

  function hud(deltas) {
    return '<div class="si-hud" aria-label="Your meters">' + METERS.map(function (m) {
      var val = state.m[m.k], d = deltas ? deltas[m.k] || 0 : 0;
      var cls = val < 30 ? ' low' : '';
      return '<div class="si-meter' + cls + '"><div class="si-meter-top"><span>' + m.label + '</span><strong>' + val +
        (d ? '<em class="' + (d > 0 ? 'up' : 'down') + '">' + (d > 0 ? '+' : '') + d + '</em>' : '') +
        '</strong></div><div class="si-bar"><i style="width:' + val + '%"></i></div></div>';
    }).join('') + '</div>';
  }

  function render(html, focusSel) {
    root.innerHTML = html;
    var f = root.querySelector(focusSel || 'h2');
    if (f) { f.setAttribute('tabindex', '-1'); f.focus({ preventScroll: true }); }
    var top = root.getBoundingClientRect().top + window.scrollY - 90;
    if (window.scrollY > top) window.scrollTo({ top: top, behavior: 'smooth' });
  }

  // ── Intro ──
  function intro() {
    var p = new URLSearchParams(location.search);
    var cs = parseInt(p.get('s'), 10), ca = p.get('a');
    var challenge = (!isNaN(cs) && cs >= 0 && cs <= 100 && ARCHETYPES[ca])
      ? '<div class="si-challenge">A colleague scored <strong>' + cs + '/100</strong> as <strong>' + esc(ARCHETYPES[ca].name) + '</strong>. Can you beat them?</div>' : '';
    var b = best();
    render(
      '<div class="si-intro">' + challenge +
      '<span class="si-kicker">The pilot-to-production simulation</span>' +
      '<h1>88% of AI pilots never reach production. <em>Can you ship yours?</em></h1>' +
      '<p>You’ve just been put in charge of AI at a mid-size insurer. Make 8 real decisions, from the first use case to scaling across the business, and see whether your pilot makes it to production. Every choice moves your Speed, Trust, Value and Budget.</p>' +
      '<div class="si-facts"><span>8 decisions</span><span>About 5 minutes</span><span>No sign-up</span></div>' +
      '<p class="si-role-q">Start as:</p>' +
      '<div class="si-roles">' + Object.keys(ROLES).map(function (k) {
        return '<button type="button" class="si-role" data-role="' + k + '">' + ROLES[k].label + '</button>';
      }).join('') + '</div>' +
      (b ? '<p class="si-best">Your best so far: <strong>' + b + '/100</strong></p>' : '') +
      '</div>');
    root.querySelectorAll('.si-role').forEach(function (btn) {
      btn.addEventListener('click', function () { start(btn.dataset.role); });
    });
  }

  function start(role) {
    state = { role: role, i: 0, m: { s: START, t: START, v: START, b: START }, picks: [] };
    track('shipit_start', { role: role });
    scenario();
  }

  // ── Scenario ──
  function scenario() {
    var sc = SCENARIOS[state.i], n = state.i + 1;
    render(
      '<div class="si-progress"><span>Decision ' + n + ' of ' + SCENARIOS.length + '</span><div class="si-bar"><i style="width:' + (state.i / SCENARIOS.length * 100) + '%"></i></div></div>' +
      hud() +
      '<div class="si-card"><span class="si-kicker">' + esc(sc.title) + '</span><h2>' + esc(sc.text) + '</h2>' +
      '<div class="si-options">' + sc.options.map(function (o, j) {
        return '<button type="button" class="si-option" data-j="' + j + '"><span class="si-letter">' + 'ABC'[j] + '</span><span>' + esc(o.label) + '</span></button>';
      }).join('') + '</div></div>');
    root.querySelectorAll('.si-option').forEach(function (btn) {
      btn.addEventListener('click', function () { choose(parseInt(btn.dataset.j, 10)); });
    });
  }

  function choose(j) {
    var sc = SCENARIOS[state.i], o = sc.options[j], applied = {};
    METERS.forEach(function (m) {
      var before = state.m[m.k];
      state.m[m.k] = clamp(before + (o.d[m.k] || 0));
      applied[m.k] = state.m[m.k] - before;
    });
    state.picks.push(j);
    var last = state.i === SCENARIOS.length - 1;
    var bp = o.bp ? '<a class="si-bp" href="' + BP[o.bp].href + '" target="_blank" rel="noopener">Blueprint: ' + esc(BP[o.bp].label) + ' →</a>' : '';
    render(
      '<div class="si-progress"><span>Decision ' + (state.i + 1) + ' of ' + SCENARIOS.length + '</span><div class="si-bar"><i style="width:' + ((state.i + 1) / SCENARIOS.length * 100) + '%"></i></div></div>' +
      hud(applied) +
      '<div class="si-card si-feedback" aria-live="polite"><span class="si-verdict ' + o.verdict + '">' + VERDICT[o.verdict] + '</span>' +
      '<h2>' + esc(o.outcome) + '</h2>' +
      '<p class="si-you">You chose: ' + esc(o.label) + '</p>' +
      '<div class="si-lesson"><span>Production lesson</span><p>' + esc(o.lesson) + '</p>' + bp + '</div>' +
      '<button type="button" class="btn-primary si-next">' + (last ? 'See your result →' : 'Next decision →') + '</button></div>');
    root.querySelector('.si-next').addEventListener('click', function () {
      state.i++;
      if (state.i < SCENARIOS.length) scenario(); else result();
    });
  }

  // ── Result ──
  function ending(m, score) {
    if (m.t < 30) return { ok: false, title: 'Pulled after an incident', body: 'A preventable failure reached customers, and leadership paused the programme.' };
    if (m.b < 30) return { ok: false, title: 'Budget pulled', body: 'Costs outran the value, and Finance stopped funding the pilot.' };
    if (m.s < 30) return { ok: false, title: 'Stuck in pilot', body: 'Your pilot never left the lab. You’ve joined the 88%.' };
    if (m.v < 30) return { ok: false, title: 'Live, but nobody can say why', body: 'The system runs, but with no measurable business value it’s quietly shelved.' };
    if (score >= 85) return { ok: true, title: 'Shipped and scaling', body: 'Your pilot is in production, and the platform is ready for the next use case.' };
    if (score >= 65) return { ok: true, title: 'Shipped', body: 'You made it to production. A few calls cost you time, trust or money along the way.' };
    return { ok: true, title: 'Shipped, just', body: 'It’s live, but fragile. One more bad quarter could put it back on the shelf.' };
  }
  function archetype(m) {
    var vals = [m.s, m.t, m.v, m.b];
    var avg = vals.reduce(function (a, c) { return a + c; }, 0) / 4;
    if (Math.max.apply(null, vals) - Math.min.apply(null, vals) <= 20 && avg >= 70) return 'pragmatic';
    var order = [['speed', m.s], ['trust', m.t], ['value', m.v], ['budget', m.b]];
    order.sort(function (a, c) { return c[1] - a[1]; });
    return order[0][0];
  }

  function result() {
    var m = state.m, score = scoreOf(m), end = ending(m, score), ak = archetype(m), arch = ARCHETYPES[ak];
    var strong = state.picks.filter(function (j, i) { return SCENARIOS[i].options[j].verdict === 'best'; }).length;
    var prevBest = best();
    saveBest(score);
    track('shipit_complete', { role: state.role, score: score, archetype: ak, ending: end.title, strong_calls: strong });

    var shareUrl = SITE + '?s=' + score + '&a=' + ak;
    var shareText = 'I scored ' + score + '/100 on Ship It as “' + arch.name + '” (' + end.title + '). 88% of AI pilots never reach production. Can you beat me?';
    var role = ROLES[state.role];

    var recap = SCENARIOS.map(function (sc, i) {
      var o = sc.options[state.picks[i]];
      var bestOpt = sc.options.filter(function (x) { return x.verdict === 'best'; })[0];
      return '<li><span class="si-verdict ' + o.verdict + '">' + VERDICT[o.verdict] + '</span><div><strong>' + (i + 1) + '. ' + esc(sc.title) + '</strong>' +
        '<p>You: ' + esc(o.label) + '</p>' +
        (o.verdict !== 'best' ? '<p class="si-strong">Strongest call: ' + esc(bestOpt.label) + '</p>' : '') + '</div></li>';
    }).join('');

    render(
      '<div class="si-result">' +
      '<div class="si-result-head ' + (end.ok ? 'ok' : 'fail') + '">' +
      '<div class="si-score"><strong>' + score + '</strong><span>/100</span></div>' +
      '<div><span class="si-kicker">' + (end.ok ? 'Outcome' : 'Outcome · didn’t make it') + '</span><h2>' + esc(end.title) + '</h2><p>' + esc(end.body) + '</p>' +
      (score > prevBest && prevBest ? '<p class="si-best">New personal best (previous: ' + prevBest + ').</p>' : '') + '</div></div>' +
      hud() +
      '<div class="si-arch"><span class="si-kicker">Your deployment personality</span><h3>' + esc(arch.name) + '</h3><p>' + esc(arch.body) + '</p>' +
      '<p class="si-strong-count">You made <strong>' + strong + ' of 8</strong> strong calls.</p></div>' +
      '<div class="si-share"><span>Challenge a colleague:</span>' +
      '<a class="si-share-btn" data-net="linkedin" target="_blank" rel="noopener" href="https://www.linkedin.com/sharing/share-offsite/?url=' + encodeURIComponent(shareUrl) + '">LinkedIn</a>' +
      '<a class="si-share-btn" data-net="x" target="_blank" rel="noopener" href="https://twitter.com/intent/tweet?text=' + encodeURIComponent(shareText) + '&url=' + encodeURIComponent(shareUrl) + '">X</a>' +
      '<button type="button" class="si-share-btn" data-net="copy">Copy link</button><span class="si-copied" role="status"></span></div>' +
      '<div class="si-next-steps"><h3>' + esc(role.next) + '</h3><div>' + role.links.map(function (l) {
        return '<a href="' + l[0] + '">' + esc(l[1]) + ' →</a>';
      }).join('') + '</div></div>' +
      '<details class="si-recap"><summary>Review your 8 decisions</summary><ol>' + recap + '</ol></details>' +
      '<button type="button" class="btn-outline si-replay">Run it again</button>' +
      '</div>');

    root.querySelectorAll('.si-share-btn').forEach(function (el) {
      el.addEventListener('click', function () {
        track('shipit_share', { network: el.dataset.net, score: score });
        if (el.dataset.net !== 'copy') return;
        var msg = root.querySelector('.si-copied');
        var text = shareText + ' ' + shareUrl;
        (navigator.clipboard ? navigator.clipboard.writeText(text) : Promise.reject())
          .then(function () { msg.textContent = 'Copied.'; })
          .catch(function () { msg.textContent = shareUrl; });
      });
    });
    root.querySelector('.si-replay').addEventListener('click', intro);
  }

  intro();
})();
