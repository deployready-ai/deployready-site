// DeployReady hero background: a slowly drifting AI network. Nodes link to nearby nodes,
// and pulses of "data" travel along the links. Pure canvas, no assets to download.
// Pauses when off-screen or the tab is hidden; draws one still frame for reduced motion.
(function () {
  var canvas = document.querySelector('.hero-canvas');
  if (!canvas || !canvas.getContext) return;
  var ctx = canvas.getContext('2d');
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var W = 0, H = 0, dpr = 1, nodes = [], pulses = [], running = false, visible = true, raf = 0, last = 0;
  var LINK = 160;

  function rand(a, b) { return a + Math.random() * (b - a); }

  function resize() {
    var r = canvas.getBoundingClientRect();
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = r.width; H = r.height;
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    LINK = W < 700 ? 110 : 175;
    var count = Math.round(Math.min(150, Math.max(40, (W * H) / 8000)));
    nodes = [];
    for (var i = 0; i < count; i++) {
      nodes.push({
        x: rand(0, W), y: rand(0, H),
        vx: rand(-0.12, 0.12), vy: rand(-0.08, 0.08),
        r: Math.random() < 0.12 ? rand(2.2, 3.2) : rand(1, 1.9),   // a few "hub" nodes
        hub: false, glow: 0
      });
    }
    nodes.forEach(function (n) { n.hub = n.r > 2.1; });
    pulses = [];
  }

  function neighbours(n) {
    var out = [];
    for (var i = 0; i < nodes.length; i++) {
      var m = nodes[i];
      if (m === n) continue;
      var dx = m.x - n.x, dy = m.y - n.y;
      if (dx * dx + dy * dy < LINK * LINK) out.push(m);
    }
    return out;
  }

  function spawnPulse() {
    var from = nodes[(Math.random() * nodes.length) | 0];
    var nb = neighbours(from);
    if (!nb.length) return;
    pulses.push({ a: from, b: nb[(Math.random() * nb.length) | 0], t: 0, speed: rand(0.006, 0.014), hops: (Math.random() * 3) | 0 });
  }

  function step(dt) {
    var k = dt / 16.7;
    nodes.forEach(function (n) {
      n.x += n.vx * k; n.y += n.vy * k;
      if (n.x < -20) n.x = W + 20; else if (n.x > W + 20) n.x = -20;
      if (n.y < -20) n.y = H + 20; else if (n.y > H + 20) n.y = -20;
      n.glow *= 0.94;
    });
    if (pulses.length < Math.max(6, nodes.length / 6) && Math.random() < 0.18 * k) spawnPulse();
    for (var i = pulses.length - 1; i >= 0; i--) {
      var p = pulses[i];
      p.t += p.speed * k;
      if (p.t >= 1) {
        p.b.glow = 1;
        var nb = p.hops > 0 ? neighbours(p.b) : [];
        if (nb.length) { p.a = p.b; p.b = nb[(Math.random() * nb.length) | 0]; p.t = 0; p.hops--; }
        else pulses.splice(i, 1);
      }
    }
  }

  function draw() {
    ctx.clearRect(0, 0, W, H);
    // links
    for (var i = 0; i < nodes.length; i++) {
      var a = nodes[i];
      for (var j = i + 1; j < nodes.length; j++) {
        var b = nodes[j], dx = a.x - b.x, dy = a.y - b.y, d2 = dx * dx + dy * dy;
        if (d2 > LINK * LINK) continue;
        var alpha = (1 - Math.sqrt(d2) / LINK) * 0.38;
        ctx.strokeStyle = 'rgba(148,163,184,' + alpha.toFixed(3) + ')';
        ctx.lineWidth = 0.8;
        ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
      }
    }
    // pulses: a short bright trail along the link
    pulses.forEach(function (p) {
      var x = p.a.x + (p.b.x - p.a.x) * p.t, y = p.a.y + (p.b.y - p.a.y) * p.t;
      var tx = p.a.x + (p.b.x - p.a.x) * Math.max(0, p.t - 0.18), ty = p.a.y + (p.b.y - p.a.y) * Math.max(0, p.t - 0.18);
      var g = ctx.createLinearGradient(tx, ty, x, y);
      g.addColorStop(0, 'rgba(239,68,68,0)'); g.addColorStop(1, 'rgba(252,165,165,0.9)');
      ctx.strokeStyle = g; ctx.lineWidth = 1.6;
      ctx.beginPath(); ctx.moveTo(tx, ty); ctx.lineTo(x, y); ctx.stroke();
      ctx.fillStyle = 'rgba(254,202,202,0.95)';
      ctx.beginPath(); ctx.arc(x, y, 1.8, 0, Math.PI * 2); ctx.fill();
    });
    // nodes
    nodes.forEach(function (n) {
      if (n.glow > 0.05) {
        ctx.fillStyle = 'rgba(239,68,68,' + (0.35 * n.glow).toFixed(3) + ')';
        ctx.beginPath(); ctx.arc(n.x, n.y, n.r + 7 * n.glow, 0, Math.PI * 2); ctx.fill();
      }
      ctx.fillStyle = n.hub ? 'rgba(252,165,165,0.95)' : 'rgba(203,213,225,0.7)';
      ctx.beginPath(); ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2); ctx.fill();
    });
    // Fade the network behind the headline and search box so the text stays easy to read.
    ctx.globalCompositeOperation = 'destination-out';
    var cx = W / 2, cy = H * 0.42, rad = Math.max(W * 0.42, 260);
    var m = ctx.createRadialGradient(cx, cy, 0, cx, cy, rad);
    m.addColorStop(0, 'rgba(0,0,0,0.85)'); m.addColorStop(0.55, 'rgba(0,0,0,0.55)'); m.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = m;
    ctx.fillRect(0, 0, W, H);
    ctx.globalCompositeOperation = 'source-over';
  }

  function frame(ts) {
    if (!running) return;
    var dt = last ? Math.min(50, ts - last) : 16.7;
    last = ts;
    step(dt); draw();
    raf = requestAnimationFrame(frame);
  }

  function update() {
    var should = visible && !document.hidden && !reduce;
    if (should && !running) { running = true; last = 0; raf = requestAnimationFrame(frame); }
    else if (!should && running) { running = false; cancelAnimationFrame(raf); }
  }

  resize();
  if (reduce) {
    // A still, settled frame: a few pulses mid-flight.
    for (var i = 0; i < 12; i++) spawnPulse();
    pulses.forEach(function (p) { p.t = Math.random() * 0.8; });
    draw();
  }
  var rt;
  window.addEventListener('resize', function () {
    clearTimeout(rt);
    rt = setTimeout(function () { resize(); if (reduce) draw(); }, 200);
  });
  document.addEventListener('visibilitychange', update);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting; update(); }).observe(canvas);
  }
  update();
})();
