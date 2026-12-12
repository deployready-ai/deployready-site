// DeployReady Labs (/labs/): audience filter, "Reserve a spot" buttons and the reserve / request form.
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

  // Audience filter.
  var filters = document.querySelectorAll('.lab-filter');
  filters.forEach(function (b) {
    b.addEventListener('click', function () {
      filters.forEach(function (x) { x.classList.toggle('is-on', x === b); });
      document.querySelectorAll('.lab-group').forEach(function (group) {
        var shown = 0;
        group.querySelectorAll('.lab-card').forEach(function (card) {
          card.hidden = !!b.dataset.aud && card.dataset.aud !== b.dataset.aud;
          if (!card.hidden) shown++;
        });
        group.hidden = !shown;
      });
    });
  });

  // "Reserve a spot" / "Ask for a lab" pre-select the lab in the form.
  function pick(slug) {
    if (!slug) return;
    f.lab.value = slug;
    syncGoal();
  }
  document.querySelectorAll('[data-lab]').forEach(function (a) {
    a.addEventListener('click', function () { pick(a.dataset.lab); });
  });
  var q = new URLSearchParams(location.search).get('lab');
  if (q) pick(q);
  if (location.hash === '#request') pick('other');
  window.addEventListener('hashchange', function () { if (location.hash === '#request') pick('other'); });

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
            from_name: 'DeployReady Labs',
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
