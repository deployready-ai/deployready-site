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
  // Signups go to Kit when config.kitFormAction is set, else newsletterEndpoint, else the Web3Forms inbox.
  function toInbox(email, source, page, note) {
    return fetch('https://api.web3forms.com/submit', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify({
        access_key: C.web3formsKey, subject: 'New Weekly Brief subscriber' + (note ? ' (' + note + ')' : ''),
        from_name: 'DeployReady Website', email: email, source: source, page: page
      })
    }).then(function (r) { return r.json(); }).then(function (d) { if (!d.success) throw new Error(d.message); });
  }

  function kitAudience() { try { return localStorage.getItem('dr_kit_audience') || ''; } catch (e) { return ''; } }

  function toKit(email, source) {
    var body = new FormData();
    body.append('email_address', email);
    var tag = (C.kitAudienceTags || {})[kitAudience()];
    if (tag) body.append('tags[]', tag);
    return fetch(C.kitFormAction, { method: 'POST', headers: { Accept: 'application/json' }, body: body })
      .then(function (r) {
        if (!r.ok) throw new Error('HTTP ' + r.status);
        return r.json().catch(function () { return {}; });
      })
      .then(function (d) { if (d && d.status && d.status !== 'success') throw new Error(d.status); return 'kit'; });
  }

  // Resolves with 'kit' (added to the Kit list; Kit may send a confirmation email) or 'inbox'.
  function subscribe(email, source) {
    var page = location.pathname;
    if (C.kitFormAction) {
      return toKit(email, source).catch(function () {
        var note = 'Kit unavailable: add to Kit by hand' + (kitAudience() ? ', ' + kitAudience() + ' kit' : '');
        return toInbox(email, source, page, note).then(function () { return 'inbox'; });
      });
    }
    if (C.newsletterEndpoint) {
      var payload = { email: email, source: source, page: page, submitted_at: new Date().toISOString() };
      return fetch(C.newsletterEndpoint, {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload)
      }).then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return 'inbox'; });
    }
    return toInbox(email, source, page).then(function () { return 'inbox'; });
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
      subscribe(input.value.trim(), form.dataset.source || 'site').then(function (where) {
        if (msg) {
          msg.classList.add('ok');
          msg.textContent = where === 'kit' && C.kitDoubleOptIn !== false
            ? 'Almost done: check your inbox and click the link to confirm. Your free AI Starter Kit comes straight after.' +
              ({ students: ' (student kit)', professionals: ' (professional kit)', business: ' (business kit)' }[kitAudience()] || '')
            : (form.dataset.success || "You're in. The next Weekly Brief is on its way.");
        }
        input.value = ''; input.disabled = true; btn.textContent = 'Subscribed ✓';
        try { localStorage.setItem('dr_subscribed', '1'); } catch (e2) {}
        document.dispatchEvent(new CustomEvent('dr:subscribed'));
        if (window.gtag) window.gtag('event', 'newsletter_signup', { source: form.dataset.source || 'site', kit: kitAudience() || 'none' });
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
