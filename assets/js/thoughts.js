// AI Thoughts post page: comments (Giscus), copy-link button and table-of-contents highlight.
(function () {
  var C = (window.DR_CONFIG || {}).giscus || {};

  // Comments: Giscus stores them in the repo's GitHub Discussions. Loads only once
  // repoId and categoryId are set in config.js.
  var box = document.getElementById('giscus');
  if (box) {
    if (C.repo && C.repoId && C.category && C.categoryId) {
      var s = document.createElement('script');
      s.src = 'https://giscus.app/client.js';
      s.async = true;
      s.crossOrigin = 'anonymous';
      var attrs = {
        'data-repo': C.repo, 'data-repo-id': C.repoId,
        'data-category': C.category, 'data-category-id': C.categoryId,
        'data-mapping': 'specific', 'data-term': box.getAttribute('data-term'),
        'data-strict': '1', 'data-reactions-enabled': '1', 'data-emit-metadata': '0',
        'data-input-position': 'top', 'data-theme': 'light', 'data-lang': 'en', 'data-loading': 'lazy'
      };
      Object.keys(attrs).forEach(function (k) { s.setAttribute(k, attrs[k]); });
      box.appendChild(s);
    } else {
      box.innerHTML = '<p class="th-comments-note">Comments open soon. Meanwhile, email your thoughts to <a href="mailto:info@deployready.ai">info@deployready.ai</a>.</p>';
    }
  }

  // Copy link
  var copy = document.querySelector('.th-copy');
  if (copy) {
    copy.addEventListener('click', function () {
      var url = copy.parentNode.getAttribute('data-url') || location.href;
      if (navigator.clipboard) {
        navigator.clipboard.writeText(url).then(function () {
          copy.textContent = 'Copied!';
          setTimeout(function () { copy.textContent = 'Copy link'; }, 2000);
        });
      }
    });
  }

  // Highlight the current section in the table of contents
  var links = Array.prototype.slice.call(document.querySelectorAll('.th-toc a[href^="#"]'));
  if (links.length && 'IntersectionObserver' in window) {
    var byId = {};
    links.forEach(function (a) { byId[a.getAttribute('href').slice(1)] = a; });
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          links.forEach(function (a) { a.classList.remove('active'); });
          var a = byId[en.target.id];
          if (a) a.classList.add('active');
        }
      });
    }, { rootMargin: '-20% 0px -70% 0px' });
    Object.keys(byId).forEach(function (id) {
      var el = document.getElementById(id);
      if (el) obs.observe(el);
    });
  }
})();
