// DeployReady homepage: "Which kit is yours?" on the Starter Kit offers (pop-up and kit section),
// and the hero challenge cards (fill in the question, pick the matching kit).
// Each reader gets only the kit for their situation. The choice is kept in localStorage
// (dr_kit_audience) so /starter-kit/ can open the right kit after they confirm their email,
// and is sent to Kit as a tag when DR_CONFIG.kitAudienceTags has tag ids.
// Sample prompts: keep in step with scripts/starter_kit_data.py.
(function () {
  var KITS = {
    students: {
      kit: 'student kit', title: 'Turn notes into a quiz',
      text: 'Here are my notes on <mark>[subject]</mark>: <mark>[paste notes]</mark>. Write 10 practice questions that get harder as they go: 4 multiple choice, 4 short answer, 2 that ask me to apply the idea. Put the answers at the very end.'
    },
    professionals: {
      kit: 'professional kit', title: 'Meeting notes to actions',
      text: 'Here are my meeting notes: <mark>[paste]</mark>. List the decisions made, the actions with an owner and a deadline for each, and any open questions. Keep it short enough to paste into an email.'
    },
    business: {
      kit: 'business kit', title: 'Reply to a bad review',
      text: 'Here is a negative review: <mark>[paste]</mark>. Write a calm, professional public reply that thanks them, acknowledges the issue without arguing, and offers a next step. Under 80 words.'
    }
  };

  function get() { try { return localStorage.getItem('dr_kit_audience'); } catch (e) { return null; } }

  function apply(aud) {
    var k = KITS[aud];
    document.querySelectorAll('.kit-pick').forEach(function (pick) {
      pick.querySelectorAll('[data-aud]').forEach(function (b) {
        var on = b.dataset.aud === aud;
        b.setAttribute('aria-checked', on ? 'true' : 'false');
        b.classList.toggle('is-on', on);
      });
      var scope = pick.closest('[data-kit-scope]') || pick.parentNode;
      var sample = scope.querySelector('.kit-sample');
      if (sample && k) {
        sample.querySelector('.ks-label').textContent = 'From your ' + k.kit + ' · ' + k.title;
        sample.querySelector('.ks-text').innerHTML = '"' + k.text + '"';
        sample.hidden = false;
      }
      var btn = scope.querySelector('form[data-newsletter] button[type=submit]');
      if (btn && k && !btn.disabled) btn.textContent = 'Send me the ' + k.kit;
    });
  }

  window.drSetKitAudience = function (aud, from) {
    if (!KITS[aud]) return;
    try { localStorage.setItem('dr_kit_audience', aud); } catch (e) {}
    apply(aud);
    if (from && window.gtag) window.gtag('event', 'kit_audience_picked', { audience: aud, from: from });
  };

  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.kit-pick [data-aud]');
    if (b) window.drSetKitAudience(b.dataset.aud, 'kit-pick');
  });

  // Hero challenge cards: put the question in the ask box, and pick the matching kit.
  document.querySelectorAll('.hero-pain').forEach(function (card) {
    card.addEventListener('click', function () {
      var q = document.getElementById('heroQ');
      if (q) { q.value = card.dataset.q || ''; q.focus(); }
      document.querySelectorAll('.hero-pain').forEach(function (c) { c.classList.toggle('is-picked', c === card); });
      if (card.dataset.aud) window.drSetKitAudience(card.dataset.aud);
      if (window.gtag) window.gtag('event', 'hero_pain_picked', { audience: card.dataset.aud || '' });
    });
  });

  var saved = get();
  if (KITS[saved]) apply(saved);
})();
