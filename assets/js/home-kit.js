// DeployReady homepage: a gentle second chance to get the free AI Starter Kit.
//  - Desktop (wider than 900px): a small box slides in at the bottom right once the visitor has
//    scrolled halfway down the page or spent 40 seconds on it.
//  - Phones: a slim bar at the bottom appears after scrolling past the hero.
// Shown at most once every 14 days, never to people who have subscribed, and easy to close.
(function () {
  var pop = document.getElementById('kitPop');
  var bar = document.getElementById('kitBar');
  if (!pop || !bar) return;

  var KEY = 'dr_kit_prompt_closed', DAYS = 14;
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  if (store('dr_subscribed')) return;
  var closedAt = Number(store(KEY) || 0);
  if (closedAt && Date.now() - closedAt < DAYS * 864e5) return;

  var desktop = window.matchMedia ? window.matchMedia('(min-width: 901px)').matches : true;
  var shown = false, el = desktop ? pop : bar;

  function show(why) {
    if (shown) return;
    shown = true;
    el.hidden = false;
    requestAnimationFrame(function () { el.classList.add('is-in'); });
    if (window.gtag) window.gtag('event', 'kit_prompt_shown', { type: desktop ? 'popup' : 'bar', trigger: why });
  }
  function hide(remember) {
    el.classList.remove('is-in');
    setTimeout(function () { el.hidden = true; }, 250);
    if (remember) store(KEY, String(Date.now()));
  }

  document.querySelectorAll('[data-kit-close]').forEach(function (b) {
    b.addEventListener('click', function () { hide(true); });
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && shown) hide(true); });
  // Subscribed anywhere on the page: thank them briefly, then get out of the way.
  document.addEventListener('dr:subscribed', function () { if (shown) setTimeout(function () { hide(true); }, 2500); });
  // Phones: tapping the bar takes them to the kit form, then the bar goes away for this visit.
  bar.querySelector('.kit-bar-link').addEventListener('click', function () { hide(false); });

  // Don't interrupt someone typing in a form.
  function busy() {
    var a = document.activeElement;
    return a && /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName);
  }

  if (desktop) {
    setTimeout(function () { if (!busy()) show('time'); }, 40000);
  }
  var hero = document.getElementById('hero');
  window.addEventListener('scroll', function () {
    if (shown) return;
    var y = window.scrollY || window.pageYOffset;
    if (desktop) {
      var max = document.documentElement.scrollHeight - window.innerHeight;
      if (max > 0 && y / max > 0.5 && !busy()) show('scroll');
    } else if (hero && y > hero.offsetHeight) {
      show('scroll');
    }
  }, { passive: true });
})();
