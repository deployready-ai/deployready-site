// DeployReady: AI Radar news on the homepage.
//  - Hero: a carousel of the 12 newest Top AI News headlines ("New in AI this week"),
//    swipe or use the arrows.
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
  // Arrows, dots and swipe for the hero news track (a native horizontal scroller).
  function carousel(track) {
    var prev = document.getElementById('hnPrev'), next = document.getElementById('hnNext');
    var dots = document.getElementById('hnDots');
    var cards = track.children;
    function step() { return cards.length > 1 ? cards[1].offsetLeft - cards[0].offsetLeft : track.clientWidth; }
    function perView() { return Math.max(1, Math.round(track.clientWidth / step())); }
    function pages() { return Math.max(1, Math.ceil(cards.length / perView())); }
    function drawDots() {
      if (!dots) return;
      var n = pages(), h = '';
      for (var i = 0; i < n; i++) h += '<i></i>';
      dots.innerHTML = n > 1 ? h : '';
    }
    function update() {
      var max = track.scrollWidth - track.clientWidth - 2;
      if (prev) prev.disabled = track.scrollLeft <= 2;
      if (next) next.disabled = track.scrollLeft >= max;
      if (dots && dots.children.length) {
        var cur = track.scrollLeft >= max ? dots.children.length - 1 : Math.round(track.scrollLeft / (step() * perView()));
        for (var i = 0; i < dots.children.length; i++) dots.children[i].className = i === cur ? 'on' : '';
      }
    }
    function go(dir) {
      track.scrollBy({ left: dir * step() * perView(), behavior: 'smooth' });
      if (window.gtag) window.gtag('event', 'hero_news_scroll', { dir: dir > 0 ? 'next' : 'prev' });
    }
    if (prev) prev.addEventListener('click', function () { go(-1); });
    if (next) next.addEventListener('click', function () { go(1); });
    track.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); go(1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); }
    });
    track.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', function () { drawDots(); update(); });
    drawDots(); update();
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
        heroList.innerHTML = news.slice(0, 12).map(function (it) {
          return '<div class="hn-item">' +
            '<a class="hn-link" href="' + esc(it.url) + '" target="_blank" rel="noopener">' +
            '<span class="hn-meta">' + esc(it.news.category) + ' · ' + esc(it.source) + ' · ' + esc(ago(it.published)) + '</span>' +
            '<span class="hn-title">' + esc(it.title) + '</span></a>' + shareBtn(it) + '</div>';
        }).join('');
        hero.hidden = false;
        carousel(heroList);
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
