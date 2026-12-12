// DeployReady: "Ask a question" intake.
// 1. Prefills the question from ?q= (the homepage hero box) and validates it (300-word limit).
// 2. Sends the question to config.askIntakeEndpoint, or to the Web3Forms inbox.
// 3. Email is required (we reply by email). If the visitor ticked the opt-in, also subscribes them to the Weekly Brief.
(function () {
  var C = window.DR_CONFIG || {};
  var MAX_WORDS = 300;
  var form = document.getElementById('askForm');
  if (!form) return;
  var msg = document.getElementById('askMsg');
  var counter = document.getElementById('wordCount');
  var question = form.elements.question;
  var email = form.elements.email;
  var params = new URLSearchParams(location.search);

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  // Prefill from the homepage hero box (?q=...)
  var q = (params.get('q') || '').trim();
  if (q) question.value = q.slice(0, 2000);

  // Context from a blueprint page (?blueprint=slug)
  var bp = params.get('blueprint');
  var titles = window.DR_BLUEPRINT_TITLES || {};
  var ctx = document.getElementById('askContext');
  if (bp && titles[bp]) {
    form.elements.blueprint.value = bp;
    ctx.innerHTML = '<strong>Regarding:</strong> ' + esc(titles[bp]) + ' blueprint.';
    ctx.hidden = false;
  }
  form.elements.source.value = params.get('source') || (bp ? 'blueprint' : 'direct');

  function words(s) { return (s.trim().match(/\S+/g) || []).length; }
  function updateCount() {
    var n = words(question.value);
    counter.textContent = n + ' / ' + MAX_WORDS + ' words';
    counter.classList.toggle('over', n > MAX_WORDS);
    return n;
  }
  question.addEventListener('input', updateCount);
  updateCount();
  if (q) { question.focus(); question.setSelectionRange(question.value.length, question.value.length); }

  function sendQuestion(data) {
    if (C.askIntakeEndpoint) {
      return fetch(C.askIntakeEndpoint, {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data)
      }).then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); });
    }
    return fetch('https://api.web3forms.com/submit', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(Object.assign({
        access_key: C.web3formsKey,
        subject: 'New question: ' + data.question.slice(0, 70) + (data.question.length > 70 ? '…' : ''),
        from_name: 'DeployReady Ask'
      }, data))
    }).then(function (r) { return r.json(); }).then(function (d) { if (!d.success) throw new Error(d.message); });
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    msg.textContent = '';
    if (form.elements.botcheck.checked) return;
    question.classList.remove('invalid'); email.classList.remove('invalid');

    if (!question.value.trim()) {
      question.classList.add('invalid'); msg.textContent = 'Please type your question.'; question.focus(); return;
    }
    if (updateCount() > MAX_WORDS) {
      question.classList.add('invalid');
      msg.textContent = 'Please keep your question to ' + MAX_WORDS + ' words or fewer.';
      question.focus(); return;
    }
    var mail = email.value.trim();
    if (!mail) {
      email.classList.add('invalid'); msg.textContent = 'Please add your email so we can reply to you.'; email.focus(); return;
    }
    if (!email.checkValidity()) {
      email.classList.add('invalid'); msg.textContent = 'That email address doesn’t look right.'; email.focus(); return;
    }
    var subscribe = form.elements.subscribe.checked;

    var data = {
      question: question.value.trim(),
      role: form.elements.role.value || '',
      email: mail,
      subscribe: subscribe,
      blueprint: form.elements.blueprint.value || '',
      source: form.elements.source.value,
      submitted_at: new Date().toISOString()
    };

    var btn = form.querySelector('.ask-submit');
    var label = btn.innerHTML;
    btn.disabled = true; btn.textContent = 'Sending…';

    sendQuestion(data).then(function () {
      if (window.gtag) window.gtag('event', 'ask_question_submitted', { role: data.role, source: data.source, has_email: Boolean(mail), subscribe: subscribe });
      if (subscribe && window.DR_subscribe) window.DR_subscribe(mail, 'ask').catch(function () {});
      form.hidden = true;
      document.getElementById('askDoneText').innerHTML =
        'Thanks for asking. One of our experts will read your question and reply to <strong>' + esc(mail) +
        '</strong> in plain English. Keep an eye on your inbox, and your spam folder just in case.';
      document.getElementById('askDone').hidden = false;
      // One-click Weekly Brief signup with the email we already have (hidden if they ticked the opt-in).
      var box = document.getElementById('askDoneBrief'), sub = document.getElementById('askDoneSub');
      if (box && (subscribe || !window.DR_subscribe)) box.hidden = true;
      else if (sub) sub.addEventListener('click', function () {
        var out = document.getElementById('askDoneSubMsg');
        sub.disabled = true; sub.textContent = 'Subscribing…';
        window.DR_subscribe(mail, 'ask-done').then(function () {
          if (window.gtag) window.gtag('event', 'newsletter_signup', { source: 'ask-done' });
          sub.hidden = true;
          out.className = 'ask-msg ok';
          out.textContent = 'Done. Check your inbox for a confirmation email from us.';
        }, function () {
          sub.disabled = false; sub.textContent = 'Yes, send it to me';
          out.textContent = 'That didn’t work. Please try again in a moment.';
        });
      });
    }).catch(function () {
      btn.disabled = false; btn.innerHTML = label;
      msg.textContent = 'Something went wrong sending your question. Please try again, or email info@deployready.ai.';
    });
  });
})();
