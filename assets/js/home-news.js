// DeployReady: "Today in AI" on the homepage. Shows the 3 most important recent
// Top AI News items from the AI Radar feed; the section stays hidden until there are any.
(function () {
  var C = window.DR_CONFIG || {};
  var sec = document.getElementById('today-in-ai');
  var grid = document.getElementById('todayGrid');
  if (!sec || !grid) return;
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function fmtDate(iso) {
    var d = new Date(iso);
    return isNaN(d) ? '' : d.toLocaleDateString('en-GB', { day: 'numeric', month: 'short' });
  }
  fetch(C.feedUrl || '/public/data/feed.json', { cache: 'no-cache' })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (data) {
      var news = (data.items || []).filter(function (it) { return it.news && /^https?:\/\//i.test(it.url || ''); });
      news.sort(function (a, b) { return (b.published || '').localeCompare(a.published || ''); });
      var top = news.slice(0, 10).sort(function (a, b) { return (b.news.score - a.news.score) || (b.published || '').localeCompare(a.published || ''); }).slice(0, 3);
      if (!top.length) return;
      grid.innerHTML = top.map(function (it) {
        return '<a class="today-card" href="' + esc(it.url) + '" target="_blank" rel="noopener">' +
          '<span class="today-meta">' + esc(it.news.category) + ' · ' + esc(it.source) + ' · ' + fmtDate(it.published) + '</span>' +
          '<h3>' + esc(it.title) + '</h3>' +
          '<p>' + esc((it.news.takeaways || [])[1] || (it.news.takeaways || [])[0] || '') + '</p>' +
          '<span class="today-link">Read at ' + esc(it.source) + ' ↗</span></a>';
      }).join('');
      sec.hidden = false;
    })
    .catch(function () {});
})();
