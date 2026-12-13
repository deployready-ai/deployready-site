// DeployReady homepage hero: clicking a challenge card puts its question in the ask box.
(function () {
  document.querySelectorAll('.hero-pain').forEach(function (card) {
    card.addEventListener('click', function () {
      var q = document.getElementById('heroQ');
      if (q) { q.value = card.dataset.q || ''; q.focus(); }
      document.querySelectorAll('.hero-pain').forEach(function (c) { c.classList.toggle('is-picked', c === card); });
      if (window.gtag) window.gtag('event', 'hero_pain_picked', { question: (card.dataset.q || '').slice(0, 60) });
    });
  });
})();
