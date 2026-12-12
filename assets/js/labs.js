// Learn by Doing (/labs/): lab tiles and details pop-up, "Browse all" list with audience filter,
// "Reserve a spot" buttons and the reserve / request form.
// Sends each reservation or lab request to the Web3Forms inbox. You reply by email with the date,
// price and payment link.
(function () {
  var C = window.DR_CONFIG || {};
  var form = document.getElementById('labForm');
  if (!form) return;
  var f = form.elements;
  var msg = document.getElementById('labMsg');
  var goalOpt = document.getElementById('labGoalOpt');

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  // "Something else" makes the description required.
  function syncGoal() {
    var other = f.lab.value === 'other';
    goalOpt.hidden = other;
    f.goal.placeholder = other
      ? 'Tell us what you want to learn and why, e.g. "Use AI to build a simple website for my bakery."'
      : 'e.g. I want to use AI to prepare client reports faster in my accounting job.';
  }
  f.lab.addEventListener('change', syncGoal);

  // Audience filter (in "Browse all").
  var filters = document.querySelectorAll('.lab-filter');
  filters.forEach(function (b) {
    b.addEventListener('click', function () {
      filters.forEach(function (x) { x.classList.toggle('is-on', x === b); });
      document.querySelectorAll('.lab-row').forEach(function (row) {
        row.hidden = !!b.dataset.aud && row.dataset.aud !== b.dataset.aud;
      });
    });
  });

  // "Browse all labs" reveals the full list.
  var browse = document.getElementById('browse');
  function openBrowse(scroll) {
    if (!browse) return;
    browse.hidden = false;
    document.querySelectorAll('button[data-browse]').forEach(function (x) { x.setAttribute('aria-expanded', 'true'); x.hidden = true; });
    if (scroll && browse.scrollIntoView) browse.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  // Lab details pop-up (tiles and "Details" buttons).
  var dlg = document.getElementById('labDialog');
  var dlgBody = document.getElementById('labDialogBody');
  function openLab(slug) {
    var tpl = document.getElementById('tpl-' + slug);
    if (!tpl || !dlg) return false;
    dlgBody.innerHTML = '';
    dlgBody.appendChild(tpl.content.cloneNode(true));
    if (typeof dlg.showModal === 'function') { if (!dlg.open) dlg.showModal(); } else dlg.setAttribute('open', '');
    if (window.gtag) window.gtag('event', 'lab_view', { lab: slug });
    return true;
  }
  function closeLab() {
    if (!dlg) return;
    if (typeof dlg.close === 'function' && dlg.open) dlg.close(); else dlg.removeAttribute('open');
  }
  if (dlg) {
    dlg.addEventListener('click', function (e) { if (e.target === dlg) closeLab(); });
    dlg.querySelector('.lab-dialog-close').addEventListener('click', closeLab);
  }

  // "Reserve a spot" / "Ask for a lab" pre-select the lab in the form.
  function pick(slug) {
    if (!slug) return;
    f.lab.value = slug;
    syncGoal();
  }

  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('[data-open],[data-lab],[data-browse]');
    if (!t) return;
    if (t.hasAttribute('data-browse')) { e.preventDefault(); openBrowse(true); return; }
    if (t.hasAttribute('data-open')) {
      if (openLab(t.dataset.open)) { e.preventDefault(); history.replaceState(null, '', '#lab-' + t.dataset.open); }
      return;
    }
    pick(t.dataset.lab);
    if (dlg && dlg.contains(t)) {
      e.preventDefault(); closeLab();
      var r = document.getElementById('reserve'); if (r.scrollIntoView) r.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });

  var q = new URLSearchParams(location.search).get('lab');
  if (q) pick(q);
  function fromHash() {
    var h = location.hash;
    if (h === '#request') pick('other');
    else if (h === '#browse') openBrowse(true);
    else if (h.indexOf('#lab-') === 0) openLab(h.slice(5));
  }
  fromHash();
  window.addEventListener('hashchange', fromHash);

  try {
    var tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
    if (tz && !f.timezone.value) f.timezone.placeholder = 'e.g. ' + tz;
  } catch (e) {}

  function bad(el, text) { el.classList.add('invalid'); msg.textContent = text; el.focus(); }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    msg.textContent = '';
    if (f.botcheck.checked) return;
    [f.lab, f.goal, f.name, f.email].forEach(function (el) { el.classList.remove('invalid'); });

    var lab = f.lab.value, goal = f.goal.value.trim(), name = f.name.value.trim(), mail = f.email.value.trim();
    if (!lab) return bad(f.lab, 'Please choose a lab, or "Something else".');
    if (lab === 'other' && goal.length < 10) return bad(f.goal, 'Please tell us a little about what you want to learn.');
    if (!name) return bad(f.name, 'Please add your name.');
    if (!mail) return bad(f.email, 'Please add your email so we can send you the details.');
    if (!f.email.checkValidity()) return bad(f.email, 'That email address doesn’t look right.');

    var labTitle = lab === 'other' ? goal.slice(0, 60) + (goal.length > 60 ? '…' : '')
      : f.lab.options[f.lab.selectedIndex].text;
    var tzGuess = '';
    try { tzGuess = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e2) {}
    var data = {
      lab: lab,
      lab_title: labTitle,
      goal: goal,
      name: name,
      email: mail,
      role: f.role.value || '',
      timezone: f.timezone.value.trim() || ('(browser) ' + tzGuess),
      source: lab === 'other' ? 'lab-request' : 'lab-reserve',
      page: location.pathname,
      submitted_at: new Date().toISOString()
    };

    var btn = form.querySelector('.ask-submit');
    var label = btn.innerHTML;
    btn.disabled = true; btn.textContent = 'Sending…';

    var send = C.labsIntakeEndpoint
      ? fetch(C.labsIntakeEndpoint, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
          .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); })
      : fetch('https://api.web3forms.com/submit', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
          body: JSON.stringify(Object.assign({
            access_key: C.web3formsKey,
            subject: (lab === 'other' ? 'Lab request' : 'Lab reservation') + ': ' + name + ' – ' + labTitle,
            from_name: 'DeployReady Learn by Doing',
            replyto: mail
          }, data))
        }).then(function (r) { return r.json(); }).then(function (d) { if (!d.success) throw new Error(d.message); });

    send.then(function () {
      if (window.gtag) window.gtag('event', 'lab_request_submitted', { lab: lab, role: data.role });
      form.hidden = true;
      var first = esc(name.split(' ')[0]);
      document.getElementById('labDoneText').innerHTML = lab === 'other'
        ? 'Thanks, ' + first + '. We’ve got your idea. We’ll email <strong>' + esc(mail) +
          '</strong> when we can run a lab on it, with the date and price. Nothing is charged until you confirm.'
        : 'Thanks, ' + first + '. You’re on the list for <strong>' + esc(labTitle) + '</strong>. We’ll email <strong>' + esc(mail) +
          '</strong> with the next date, the price and how to join. Nothing is charged until you confirm your place.';
      document.getElementById('labDone').hidden = false;
    }).catch(function () {
      btn.disabled = false; btn.innerHTML = label;
      msg.textContent = 'Something went wrong sending your request. Please try again, or email info@deployready.ai.';
    });
  });
})();
