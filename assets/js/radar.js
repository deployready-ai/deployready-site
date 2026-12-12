// DeployReady: AI Radar feed (reads /public/data/feed.json)
// Two views of the same feed: "Top AI News" (item.news) and "For teams" (item.teams).
(function () {
  var C = window.DR_CONFIG || {};
  var VIEWS = {
    news: {
      label: 'Top AI News',
      cats: ['Model Launches', 'Tools & Features', 'Problems & Risks', 'Fixes & Breakthroughs', 'Society & Impact'],
      take: 'In plain English',
      scoreTitle: 'How important this is for everyone to know, scored 1–10',
      empty: 'The first edition of Top AI News is on its way.'
    },
    teams: {
      label: 'For teams',
      cats: ['Governance & Risk', 'Architecture', 'Agents in Production', 'ROI & Strategy'],
      take: 'DeployReady Take',
      scoreTitle: 'Enterprise deployment relevance, scored 1–10',
      empty: 'The first edition for teams is on its way.'
    }
  };
  var PAGE = 12;
  var params = new URLSearchParams(location.search);
  var state = { view: params.get('view') === 'teams' ? 'teams' : 'news', cat: 'All', q: '', shown: PAGE, items: [] };

  var feedEl = document.getElementById('feed');
  var pillsEl = document.getElementById('pills');
  var tabsEl = document.getElementById('views');
  var searchEl = document.getElementById('search');
  var moreEl = document.getElementById('more');
  var metaEl = document.getElementById('feedMeta');

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function safeUrl(u) { return /^https?:\/\//i.test(u || '') ? u : '#'; }
  function fmtDate(iso) {
    var d = new Date(iso);
    return isNaN(d) ? '' : d.toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' });
  }
  // Older feed items (before the two-section format) belong to "For teams".
  function part(it, view) {
    if (it.news || it.teams) return it[view] || null;
    return view === 'teams' && it.category ? { score: it.score, category: it.category, takeaways: it.takeaways || [it.deployready_take] } : null;
  }

  // Featured banner (config-driven, so it can carry a sponsor later)
  var F = C.featured;
  var featEl = document.getElementById('featured');
  function renderFeatured() {
    if (!F || !featEl) return;
    featEl.hidden = state.view !== 'teams';
    if (featEl.innerHTML) return;
    featEl.innerHTML =
      '<div><span class="featured-label">' + esc(F.sponsored ? 'Sponsored' : (F.label || 'Featured Resource')) + '</span>' +
      '<h2>' + esc(F.title) + '</h2><p>' + esc(F.body) + '</p></div>' +
      '<a class="btn-primary" href="' + esc(F.url) + '"' + (F.sponsored ? ' rel="sponsored noopener" target="_blank"' : '') + '>' + esc(F.cta || 'Learn more') + ' →</a>';
  }

  function viewItems() {
    return state.items.filter(function (it) { return part(it, state.view); });
  }

  function renderTabs() {
    var counts = { news: 0, teams: 0 };
    state.items.forEach(function (it) { if (part(it, 'news')) counts.news++; if (part(it, 'teams')) counts.teams++; });
    tabsEl.innerHTML = Object.keys(VIEWS).map(function (v) {
      return '<button type="button" role="tab" class="view-tab" aria-selected="' + (v === state.view) + '" data-view="' + v + '">' +
        esc(VIEWS[v].label) + '<span class="count">' + counts[v] + '</span></button>';
    }).join('');
  }

  function renderPills() {
    var cats = VIEWS[state.view].cats, items = viewItems();
    var counts = { All: items.length };
    cats.forEach(function (c) { counts[c] = 0; });
    items.forEach(function (it) { var p = part(it, state.view); if (counts[p.category] != null) counts[p.category]++; });
    pillsEl.innerHTML = ['All'].concat(cats).map(function (c) {
      return '<button class="pill" type="button" aria-pressed="' + (c === state.cat) + '" data-cat="' + esc(c) + '">' +
        esc(c) + '<span class="count">' + counts[c] + '</span></button>';
    }).join('');
  }

  function matches(it) {
    var p = part(it, state.view);
    if (state.cat !== 'All' && p.category !== state.cat) return false;
    if (!state.q) return true;
    var hay = [it.title, it.source, p.category].concat(p.takeaways || []).join(' ').toLowerCase();
    return state.q.split(/\s+/).every(function (w) { return hay.indexOf(w) !== -1; });
  }

  function card(it) {
    var p = part(it, state.view), V = VIEWS[state.view];
    var takes = (p.takeaways || []).filter(Boolean);
    var url = safeUrl(it.url);
    var sid = window.drStoryId ? window.drStoryId(it.url) : '';
    return '<article class="card"' + (sid ? ' id="' + sid + '"' : '') + '>' +
      '<div class="card-meta"><span class="tag" data-cat="' + esc(p.category) + '">' + esc(p.category) + '</span>' +
      '<span class="card-source">' + esc(it.source) + '</span><span>·</span><time datetime="' + esc(it.published) + '">' + fmtDate(it.published) + '</time></div>' +
      '<h3><a href="' + esc(url) + '" target="_blank" rel="noopener">' + esc(it.title) + '</a></h3>' +
      '<div class="take"><span class="take-label">' + esc(V.take) + '</span><ul>' +
      takes.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('') + '</ul></div>' +
      '<div class="card-foot"><a href="' + esc(url) + '" target="_blank" rel="noopener">Read the full story at ' + esc(it.source) + ' ↗</a>' +
      '<span class="card-foot-r">' +
      (p.score ? '<span class="score" title="' + esc(V.scoreTitle) + '">' + (state.view === 'news' ? 'Importance ' : 'Relevance ') + esc(p.score) + '/10</span>' : '') +
      (window.drStoryLink ? '<button type="button" class="news-share" data-share-title="' + esc(it.title) + '" data-share-url="' + esc(window.drStoryLink(it.url)) + '">Share</button>' : '') +
      '</span></div></article>';
  }

  function render() {
    var items = viewItems(), list = items.filter(matches);
    if (!items.length) {
      feedEl.innerHTML = '<div class="empty"><h3>' + esc(VIEWS[state.view].empty) + '</h3><p>The AI Radar refreshes every morning. Subscribe to the Weekly Brief to get the highlights in your inbox.</p></div>';
    } else if (!list.length) {
      feedEl.innerHTML = '<div class="empty"><h3>No matching items.</h3><p>Try another topic or a broader search.</p></div>';
    } else {
      feedEl.innerHTML = list.slice(0, state.shown).map(card).join('');
    }
    moreEl.hidden = list.length <= state.shown;
  }

  function setView(v) {
    state.view = v; state.cat = 'All'; state.shown = PAGE;
    var qs = new URLSearchParams(location.search);
    if (v === 'teams') qs.set('view', 'teams'); else qs.delete('view');
    history.replaceState(null, '', location.pathname + (qs.toString() ? '?' + qs : '') + location.hash);
    renderTabs(); renderPills(); renderFeatured(); render();
  }

  tabsEl.addEventListener('click', function (e) {
    var b = e.target.closest('.view-tab'); if (b && b.dataset.view !== state.view) setView(b.dataset.view);
  });
  pillsEl.addEventListener('click', function (e) {
    var b = e.target.closest('.pill'); if (!b) return;
    state.cat = b.dataset.cat; state.shown = PAGE;
    pillsEl.querySelectorAll('.pill').forEach(function (p) { p.setAttribute('aria-pressed', p === b); });
    render();
  });
  var t;
  searchEl.addEventListener('input', function () {
    clearTimeout(t);
    t = setTimeout(function () { state.q = searchEl.value.trim().toLowerCase(); state.shown = PAGE; render(); }, 120);
  });
  moreEl.querySelector('button').addEventListener('click', function () { state.shown += PAGE; render(); });

  fetch(C.feedUrl || '/public/data/feed.json', { cache: 'no-cache' })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (data) {
      state.items = (data.items || []).slice().sort(function (a, b) { return (b.published || '').localeCompare(a.published || ''); });
      if (data.updated && metaEl) metaEl.textContent = 'Last updated ' + fmtDate(data.updated) + ' · refreshed daily';
    })
    .catch(function () { state.items = []; })
    .then(function () { setView(state.view); openShared(); });

  // A shared link (/radar/#s-xxxx) opens on that story and highlights it.
  function openShared() {
    var id = location.hash.slice(1);
    if (id.indexOf('s-') !== 0 || !window.drStoryId) return;
    ['news', 'teams'].some(function (v) {
      var list = state.items.filter(function (it) { return part(it, v); });
      var idx = -1;
      list.some(function (it, i) { if (window.drStoryId(it.url) === id) { idx = i; return true; } return false; });
      if (idx < 0) return false;
      if (state.view !== v) setView(v);
      state.shown = Math.max(state.shown, idx + 1);
      render();
      var el = document.getElementById(id);
      if (el) { el.classList.add('is-shared'); if (el.scrollIntoView) el.scrollIntoView({ block: 'center' }); }
      return true;
    });
  }
})();
