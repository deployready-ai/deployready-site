// DeployReady: shared behaviour (nav, newsletter, checkout buttons)
(function () {
  var C = window.DR_CONFIG || {};

  // Nav: darken on scroll, mobile menu toggle
  var nav = document.querySelector('nav');
  if (nav) {
    var onScroll = function () { nav.classList.toggle('scrolled', window.scrollY > 60); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }
  var burger = document.querySelector('.nav-burger');
  var links = document.querySelector('.nav-links');
  if (burger && links) {
    burger.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      burger.setAttribute('aria-expanded', open);
    });
    links.addEventListener('click', function (e) {
      if (e.target.closest('a')) { links.classList.remove('open'); burger.setAttribute('aria-expanded', 'false'); }
    });
  }

  // Newsletter forms: <form data-newsletter data-source="hero">
  function subscribe(email, source) {
    var payload = { email: email, source: source, page: location.pathname, submitted_at: new Date().toISOString() };
    if (C.newsletterEndpoint) {
      return fetch(C.newsletterEndpoint, {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload)
      }).then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); });
    }
    return fetch('https://api.web3forms.com/submit', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify({
        access_key: C.web3formsKey, subject: 'New Weekly Deployment Brief subscriber',
        from_name: 'DeployReady Website', email: email, source: source, page: payload.page
      })
    }).then(function (r) { return r.json(); }).then(function (d) { if (!d.success) throw new Error(d.message); });
  }

  window.DR_subscribe = subscribe;   // used by ask.js for the newsletter opt-in

  document.querySelectorAll('form[data-newsletter]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var input = form.querySelector('input[type=email]');
      var btn = form.querySelector('button[type=submit]');
      var msg = form.querySelector('.nl-msg');
      var trap = form.querySelector('.hp');
      if (trap && trap.checked) return;
      if (!input.checkValidity()) { input.reportValidity(); return; }
      var label = btn.textContent;
      btn.disabled = true; btn.textContent = 'Subscribing…';
      if (msg) { msg.className = 'nl-msg'; msg.textContent = ''; }
      subscribe(input.value.trim(), form.dataset.source || 'site').then(function () {
        if (msg) { msg.classList.add('ok'); msg.textContent = form.dataset.success || "You're in. The next Weekly Deployment Brief is on its way."; }
        input.value = ''; input.disabled = true; btn.textContent = 'Subscribed ✓';
        if (window.gtag) window.gtag('event', 'newsletter_signup', { source: form.dataset.source || 'site' });
      }).catch(function () {
        if (msg) msg.textContent = 'Something went wrong. Please try again.';
        btn.disabled = false; btn.textContent = label;
      });
    });
  });

  // Config binding: <span data-cfg="starterKit.price">, <a data-cfg-href="starterKit.url">
  function cfg(path) {
    return path.split('.').reduce(function (o, k) { return o == null ? o : o[k]; }, C);
  }
  document.querySelectorAll('[data-cfg]').forEach(function (el) {
    var v = cfg(el.dataset.cfg); if (v) el.textContent = v;
  });
  document.querySelectorAll('[data-cfg-href]').forEach(function (el) {
    var v = cfg(el.dataset.cfgHref); if (v) el.href = v;
  });

  // Checkout buttons: <a data-checkout data-buy-label="Buy now" data-fallback-label="Join the launch list">
  document.querySelectorAll('[data-checkout]').forEach(function (a) {
    if (C.toolkitCheckoutUrl) {
      a.href = C.toolkitCheckoutUrl;
      a.target = '_blank'; a.rel = 'noopener';
      if (a.dataset.buyLabel) a.textContent = a.dataset.buyLabel;
    } else {
      a.href = a.dataset.fallbackHref || '/toolkits/#waitlist';
      if (a.dataset.fallbackLabel) a.textContent = a.dataset.fallbackLabel;
    }
  });
})();
