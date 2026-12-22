/* Toolkit reference architecture: mode tabs, hover tracing, "play one turn" and SVG download. */
(function () {
  var tabs = document.querySelectorAll('.ra-tab');
  var step = document.querySelector('.ra-step');
  var timer = null;

  function current() { return document.querySelector('.ra-canvas:not([hidden]) svg'); }

  function setMode(mode) {
    stop();
    tabs.forEach(function (t) { t.setAttribute('aria-selected', t.dataset.mode === mode ? 'true' : 'false'); });
    document.querySelectorAll('[data-mode]').forEach(function (el) {
      if (el.classList.contains('ra-tab') || el.tagName === 'svg') return;
      el.hidden = el.dataset.mode !== mode;
    });
  }
  tabs.forEach(function (t) { t.addEventListener('click', function () { setMode(t.dataset.mode); }); });

  function clear(svg) {
    svg.classList.remove('focus');
    svg.querySelectorAll('.on,.flow').forEach(function (el) { el.classList.remove('on', 'flow'); });
  }

  function trace(svg, id) {
    clear(svg);
    svg.classList.add('focus');
    svg.querySelector('.node[data-id="' + id + '"]').classList.add('on');
    svg.querySelectorAll('.edge').forEach(function (ed) {
      if (ed.dataset.a === id || ed.dataset.b === id) {
        ed.classList.add('on');
        [ed.dataset.a, ed.dataset.b].forEach(function (n) {
          var el = svg.querySelector('.node[data-id="' + n + '"]');
          if (el) el.classList.add('on');
        });
      }
    });
  }

  document.querySelectorAll('.ra-svg').forEach(function (svg) {
    svg.querySelectorAll('.node').forEach(function (node) {
      var id = node.dataset.id;
      node.addEventListener('mouseenter', function () { if (!timer) trace(svg, id); });
      node.addEventListener('focus', function () { if (!timer) trace(svg, id); });
      node.addEventListener('click', function (ev) { ev.stopPropagation(); stop(); trace(svg, id); });
    });
    svg.addEventListener('mouseleave', function () { if (!timer) clear(svg); });
    svg.addEventListener('click', function () { if (!timer) clear(svg); });
  });

  function stop() {
    if (timer) { clearInterval(timer); timer = null; }
    document.querySelectorAll('.ra-svg').forEach(clear);
    if (step) step.textContent = '';
    var b = document.querySelector('[data-play]');
    if (b) b.textContent = '▶ Play one turn';
  }

  var play = document.querySelector('[data-play]');
  if (play) play.addEventListener('click', function () {
    if (timer) { stop(); return; }
    var svg = current();
    var mode = svg.dataset.mode;
    var rows = document.querySelectorAll('.ra-hops[data-mode="' + mode + '"] tbody tr');
    var hops = Array.prototype.slice.call(svg.querySelectorAll('.edge[data-hop]'))
      .sort(function (a, b) { return a.dataset.hop - b.dataset.hop; });
    var i = 0;
    play.textContent = '■ Stop';
    function tick() {
      if (i >= hops.length) { stop(); return; }
      var ed = hops[i];
      svg.classList.add('focus');
      svg.querySelectorAll('.flow').forEach(function (el) { el.classList.remove('flow'); });
      ed.classList.add('on', 'flow');
      [ed.dataset.a, ed.dataset.b].forEach(function (n) {
        var el = svg.querySelector('.node[data-id="' + n + '"]');
        if (el) el.classList.add('on');
      });
      var r = rows[i];
      if (step && r) step.textContent = ed.dataset.hop + ' · ' + r.children[1].textContent + ' · ' + r.children[2].textContent;
      i++;
    }
    tick();
    timer = setInterval(tick, 1400);
  });

  var dl = document.querySelector('[data-download]');
  if (dl) dl.addEventListener('click', function () {
    var svg = current().cloneNode(true);
    clear(svg);
    var src = '<?xml version="1.0" encoding="UTF-8"?>\n' + new XMLSerializer().serializeToString(svg);
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([src], { type: 'image/svg+xml' }));
    a.download = 'deployready-' + svg.dataset.mode + '-agent-reference-architecture.svg';
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  });
})();
