// DeployReady: Blueprints hub filters and instant search
(function () {
  var pills = document.getElementById('bpPills');
  var search = document.getElementById('bpSearch');
  var cards = Array.prototype.slice.call(document.querySelectorAll('#bpGrid .bph-card'));
  var empty = document.getElementById('bpEmpty');
  if (!pills || !search) return;

  var params = new URLSearchParams(location.search);
  var state = { cat: params.get('category') || 'All', q: (params.get('q') || '').toLowerCase() };

  function apply() {
    var words = state.q.split(/\s+/).filter(Boolean);
    var visible = 0;
    cards.forEach(function (c) {
      var ok = (state.cat === 'All' || c.dataset.category === state.cat) &&
        words.every(function (w) { return c.dataset.search.indexOf(w) !== -1; });
      c.hidden = !ok;
      if (ok) visible++;
    });
    empty.hidden = visible > 0;
    pills.querySelectorAll('.pill').forEach(function (p) { p.setAttribute('aria-pressed', p.dataset.cat === state.cat); });
    var qs = new URLSearchParams();
    if (state.cat !== 'All') qs.set('category', state.cat);
    if (state.q) qs.set('q', state.q);
    history.replaceState(null, '', location.pathname + (qs.toString() ? '?' + qs : ''));
  }

  pills.addEventListener('click', function (e) {
    var b = e.target.closest('.pill');
    if (!b) return;
    state.cat = b.dataset.cat;
    apply();
  });
  search.value = state.q;
  search.addEventListener('input', function () { state.q = search.value.trim().toLowerCase(); apply(); });
  apply();
})();
