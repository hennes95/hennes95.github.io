// Fact and stat tiles (.ctile): the icon or number sits right above its text at the bottom of the tile.
// Texts of tiles that sit side by side get the same height, so icons and numbers line up across the row.
(function () {
  function run() {
    var tiles = [].slice.call(document.querySelectorAll('.ctile'));
    tiles.forEach(function (t) { var l = t.lastElementChild; if (l) l.style.minHeight = ''; });
    var rows = {};
    tiles.forEach(function (t) {
      if (!t.offsetParent) return;
      var key = Math.round(t.getBoundingClientRect().top + scrollY);
      (rows[key] = rows[key] || []).push(t);
    });
    Object.keys(rows).forEach(function (k) {
      var r = rows[k]; if (r.length < 2) return;
      var h = 0;
      r.forEach(function (t) { h = Math.max(h, t.lastElementChild.offsetHeight); });
      r.forEach(function (t) { t.lastElementChild.style.minHeight = h + 'px'; });
    });
  }
  var q; function later() { clearTimeout(q); q = setTimeout(run, 60); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
  addEventListener('load', run); addEventListener('resize', later);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(run);
})();
