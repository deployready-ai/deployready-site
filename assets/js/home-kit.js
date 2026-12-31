// DeployReady homepage: the free AI Starter Kit box.
// It never opens by itself. Any "Free AI Starter Kit" link (menu button, hero strip) opens it,
// as does a link to /#kit.
(function () {
  var pop = document.getElementById('kitPop');
  if (!pop) return;
  var shown = false;

  function open(why) {
    if (!shown) {
      shown = true;
      pop.hidden = false;
      requestAnimationFrame(function () { pop.classList.add('is-in'); });
      if (window.gtag) window.gtag('event', 'kit_prompt_shown', { type: 'popup', trigger: why });
    }
    var input = pop.querySelector('input[type=email]');
    if (input && !input.disabled) setTimeout(function () { input.focus(); }, 260);
  }
  function close() {
    if (!shown) return;
    shown = false;
    pop.classList.remove('is-in');
    setTimeout(function () { if (!shown) pop.hidden = true; }, 250);
  }

  pop.querySelector('[data-kit-close]').addEventListener('click', close);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  // Subscribed: thank them briefly, then get out of the way.
  document.addEventListener('dr:subscribed', function () { if (shown) setTimeout(close, 2500); });

  document.querySelectorAll('a[href="/#kit"], a[href="#kit"]').forEach(function (a) {
    a.addEventListener('click', function (e) { e.preventDefault(); open('link'); });
  });
  if (location.hash === '#kit') open('hash');
})();
