// Fact and stat tiles (.ctile): the icon or number sits right above its text at the bottom of the tile.
// Texts of tiles that sit side by side get the same height, so icons and numbers line up across the row.
// The heights go into a script-owned stylesheet ([data-tl] rules), never into el.style: writing el.style
// re-serialises the style attribute and breaks the [style*="..."] rules on the text (e.g. the 15px phone size).
(function () {
  var st = document.createElement('style'); document.head.appendChild(st);
  function run() {
    var tiles = [].slice.call(document.querySelectorAll('.ctile'));
    st.textContent = '';
    tiles.forEach(function (t, i) { var l = t.lastElementChild; if (l) l.setAttribute('data-tl', i); });
    var rows = {};
    tiles.forEach(function (t) {
      if (!t.offsetParent || !t.lastElementChild) return;
      var key = Math.round(t.getBoundingClientRect().top + scrollY);
      (rows[key] = rows[key] || []).push(t);
    });
    var css = '';
    Object.keys(rows).forEach(function (k) {
      var r = rows[k]; if (r.length < 2) return;
      var h = 0;
      r.forEach(function (t) { h = Math.max(h, t.lastElementChild.offsetHeight); });
      r.forEach(function (t) { css += '[data-tl="' + t.lastElementChild.getAttribute('data-tl') + '"]{min-height:' + h + 'px}'; });
    });
    st.textContent = css;
  }
  var q; function later() { clearTimeout(q); q = setTimeout(run, 60); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
  addEventListener('load', run); addEventListener('resize', later);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(run);
})();
