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
    menu.style.top = (btn.offsetTop + btn.offsetHeight) + 'px';
    menu.style.left = btn.offsetLeft + 'px';
    open = { btn: btn, menu: menu };
  };

  document.addEventListener('click', function (e) {
    if (open && !open.menu.contains(e.target) && e.target !== open.btn) close();
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
})();
