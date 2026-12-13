// DeployReady: AI Radar news on the homepage.
//  - Hero: the 3 newest Top AI News headlines ("New in AI this week").
//  - Starter Kit strip: the same 3 headlines as a preview of the Weekly AI Brief.
//  - "More AI news" section (if present): the 3 most important of the other recent stories.
// Both stay hidden until the feed has items.
(function () {
  var C = window.DR_CONFIG || {};
  var hero = document.getElementById('heroNews');
  var heroList = document.getElementById('heroNewsList');
  var sec = document.getElementById('today-in-ai');
  var grid = document.getElementById('todayGrid');
  if (!(hero && heroList) && !(sec && grid)) return;

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function fmtDate(iso) {
    var d = new Date(iso);
    return isNaN(d) ? '' : d.toLocaleDateString('en-GB', { day: 'numeric', month: 'short' });
  }
  function ago(iso) {
    var d = new Date(iso);
    if (isNaN(d)) return '';
    var days = Math.floor((Date.now() - d.getTime()) / 86400000);
    if (days <= 0) return 'Today';
    if (days === 1) return 'Yesterday';
    if (days < 7) return days + ' days ago';
    return fmtDate(iso);
  }
  function shareBtn(it) {
    if (!window.drStoryLink) return '';
    return '<button type="button" class="news-share" data-share-title="' + esc(it.title) + '" data-share-url="' +
      esc(window.drStoryLink(it.url)) + '" aria-label="Share this story">Share</button>';
  }
  function byDate(a, b) { return (b.published || '').localeCompare(a.published || ''); }

  fetch(C.feedUrl || '/public/data/feed.json', { cache: 'no-cache' })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (data) {
      var news = (data.items || []).filter(function (it) { return it.news && /^https?:\/\//i.test(it.url || ''); });
      news.sort(byDate);
      if (!news.length) return;

      var newest = news.slice(0, 3);

      // Weekly Brief preview (Starter Kit strip): this week's real headlines.
      var prev = document.getElementById('briefPreview');
      if (prev) prev.innerHTML = newest.map(function (it) { return '<li>' + esc(it.title) + '</li>'; }).join('');
      if (hero && heroList) {
        heroList.innerHTML = newest.map(function (it) {
          return '<div class="hn-item">' +
            '<a class="hn-link" href="' + esc(it.url) + '" target="_blank" rel="noopener">' +
            '<span class="hn-meta">' + esc(it.news.category) + ' · ' + esc(it.source) + ' · ' + esc(ago(it.published)) + '</span>' +
            '<span class="hn-title">' + esc(it.title) + '</span></a>' + shareBtn(it) + '</div>';
        }).join('');
        hero.hidden = false;
      }

      if (sec && grid) {
        var shown = {};
        newest.forEach(function (it) { shown[it.url] = 1; });
        var rest = news.filter(function (it) { return !shown[it.url]; }).slice(0, 12);
        rest.sort(function (a, b) { return (b.news.score - a.news.score) || byDate(a, b); });
        var top = rest.slice(0, 3);
        if (!top.length) return;
        grid.innerHTML = top.map(function (it) {
          return '<div class="today-card">' +
            '<a class="today-link-wrap" href="' + esc(it.url) + '" target="_blank" rel="noopener">' +
            '<span class="today-meta">' + esc(it.news.category) + ' · ' + esc(it.source) + ' · ' + fmtDate(it.published) + '</span>' +
            '<h3>' + esc(it.title) + '</h3>' +
            '<p>' + esc((it.news.takeaways || [])[1] || (it.news.takeaways || [])[0] || '') + '</p>' +
            '<span class="today-link">Read at ' + esc(it.source) + ' ↗</span></a>' + shareBtn(it) + '</div>';
        }).join('');
        sec.hidden = false;
      }
    })
    .catch(function () {});
})();
