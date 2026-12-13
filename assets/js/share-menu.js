/* Share menu: a small panel of explicit choices (WhatsApp, LinkedIn, X, Email,
   Copy link) shown under a share button. Used instead of the phone's built-in
   share sheet, which opens on the contacts list and confuses people.
   Usage: window.drShare(button, { title, text, url, event }) */
(function () {
  var open = null;

  function close() {
    if (!open) return;
    open.btn.setAttribute('aria-expanded', 'false');
    open.menu.remove();
    open = null;
  }

  function enc(s) { return encodeURIComponent(s); }

  // A stable short id for a news story, and a link to it on the Daily AI News page.
  window.drStoryId = function (url) {
    var h = 0;
    for (var i = 0; i < String(url).length; i++) h = (h * 31 + String(url).charCodeAt(i)) | 0;
    return 's-' + (h >>> 0).toString(36);
  };
  window.drStoryLink = function (url) { return 'https://deployready.ai/radar/#' + window.drStoryId(url); };

  // Any button with data-share-title / data-share-url opens the menu (used by news cards built in JS).
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('button[data-share-url]');
    if (!b) return;
    e.preventDefault(); e.stopPropagation();
    window.drShare(b, { title: b.dataset.shareTitle, text: b.dataset.shareTitle + ' (explained in plain English on DeployReady)',
                        url: b.dataset.shareUrl, event: 'news' });
  });

  window.drShare = function (btn, o) {
    if (open && open.btn === btn) { close(); return; }
    close();
    var full = o.text + ' ' + o.url;
    var items = [
      ['WhatsApp', 'https://wa.me/?text=' + enc(full)],
      ['LinkedIn', 'https://www.linkedin.com/sharing/share-offsite/?url=' + enc(o.url)],
      ['X (Twitter)', 'https://twitter.com/intent/tweet?text=' + enc(o.text) + '&url=' + enc(o.url)],
      ['Email', 'mailto:?subject=' + enc(o.title) + '&body=' + enc(full)],
      ['Copy link', null]
    ];
    var menu = document.createElement('div');
    menu.className = 'share-menu';
    menu.setAttribute('role', 'menu');
    items.forEach(function (it) {
      var el;
      if (it[1]) {
        el = document.createElement('a');
        el.href = it[1];
        if (it[1].indexOf('mailto:') !== 0) { el.target = '_blank'; el.rel = 'noopener'; }
      } else {
        el = document.createElement('button');
        el.type = 'button';
      }
      el.setAttribute('role', 'menuitem');
      el.textContent = it[0];
      el.addEventListener('click', function () {
        if (window.gtag) window.gtag('event', 'share', { method: it[0], content: o.event || '' });
        if (it[1]) { setTimeout(close, 0); return; }
        var done = function () {
          el.textContent = 'Link copied ✓';
          setTimeout(close, 1400);
        };
        if (navigator.clipboard) navigator.clipboard.writeText(full).then(done, function () { el.textContent = 'Copy failed'; });
        else { el.textContent = 'Copy failed'; }
      });
      menu.appendChild(el);
    });
    btn.setAttribute('aria-expanded', 'true');
    btn.insertAdjacentElement('afterend', menu);
    if (btn.closest('[data-share-fixed]')) {
      // Inside a sideways scroller (the hero news carousel) the menu would be clipped,
      // so place it against the screen instead, above the button when there is room.
      var r = btn.getBoundingClientRect();
      menu.classList.add('is-fixed');
      var h = menu.offsetHeight, w = menu.offsetWidth;
      var top = r.top - h - 6 >= 8 ? r.top - h - 6 : r.bottom + 6;
      menu.style.top = top + 'px';
      menu.style.left = Math.max(8, Math.min(r.left, window.innerWidth - w - 8)) + 'px';
    } else {
      menu.style.top = (btn.offsetTop + btn.offsetHeight) + 'px';
      menu.style.left = btn.offsetLeft + 'px';
    }
    open = { btn: btn, menu: menu };
  };

  // A screen-placed menu would drift away from its button, so close it on scroll.
  document.addEventListener('scroll', function () {
    if (open && open.menu.classList.contains('is-fixed')) close();
  }, true);
  document.addEventListener('click', function (e) {
    if (open && !open.menu.contains(e.target) && e.target !== open.btn) close();
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
})();
