// DeployReady: 1-to-1 session requests (premium tier on /ask/#session).
// Sends the request to the Web3Forms inbox with a "1-to-1 session request" subject.
// You reply by email with a quote and your Cal.com booking link (payment is taken there).
(function () {
  var C = window.DR_CONFIG || {};
  var form = document.getElementById('sessionForm');
  if (!form) return;
  var msg = document.getElementById('sessionMsg');
  var f = form.elements;

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  // Suggest the visitor's time zone if they haven't typed one.
  try {
    var tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
    if (tz && !f.timezone.value) f.timezone.placeholder = 'e.g. ' + tz;
  } catch (e) {}

  function bad(el, text) { el.classList.add('invalid'); msg.textContent = text; el.focus(); }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    msg.textContent = '';
    if (f.botcheck.checked) return;
    [f.need, f.name, f.email].forEach(function (el) { el.classList.remove('invalid'); });

    var need = f.need.value.trim(), name = f.name.value.trim(), mail = f.email.value.trim();
    if (need.length < 10) return bad(f.need, 'Please tell us a little about what you need help with.');
    if (!name) return bad(f.name, 'Please add your name.');
    if (!mail) return bad(f.email, 'Please add your email so we can send your quote.');
    if (!f.email.checkValidity()) return bad(f.email, 'That email address doesn’t look right.');

    var tzGuess = '';
    try { tzGuess = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e2) {}
    var data = {
      need: need,
      name: name,
      email: mail,
      role: f.role.value || '',
      duration: f.duration.value,
      timezone: f.timezone.value.trim() || ('(browser) ' + tzGuess),
      source: 'session-request',
      page: location.pathname,
      submitted_at: new Date().toISOString()
    };

    var btn = form.querySelector('.ask-submit');
    var label = btn.innerHTML;
    btn.disabled = true; btn.textContent = 'Sending…';

    var send = C.sessionIntakeEndpoint
      ? fetch(C.sessionIntakeEndpoint, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
          .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); })
      : fetch('https://api.web3forms.com/submit', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
          body: JSON.stringify(Object.assign({
            access_key: C.web3formsKey,
            subject: '1-to-1 session request: ' + name + ' – ' + need.slice(0, 60) + (need.length > 60 ? '…' : ''),
            from_name: 'DeployReady 1-to-1 sessions',
            replyto: mail
          }, data))
        }).then(function (r) { return r.json(); }).then(function (d) { if (!d.success) throw new Error(d.message); });

    send.then(function () {
      if (window.gtag) window.gtag('event', 'session_request_submitted', { role: data.role, duration: data.duration });
      form.hidden = true;
      document.getElementById('sessionDoneText').innerHTML =
        'Thanks, ' + esc(name.split(' ')[0]) + '. One of our experts will read your request and email <strong>' + esc(mail) +
        '</strong> with a suggested length, the price for your case and a link to pick a time. Nothing is charged until you book.';
      document.getElementById('sessionDone').hidden = false;
    }).catch(function () {
      btn.disabled = false; btn.innerHTML = label;
      msg.textContent = 'Something went wrong sending your request. Please try again, or email info@deployready.ai.';
    });
  });
})();
