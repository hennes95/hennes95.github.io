/* Hover while scrolling: browsers only update hover when the mouse moves, so a
   card that scrolls under a resting cursor stays unflipped. After each scroll
   frame, look up what is under the cursor and send the same enter/leave events
   a mouse move would, and mark hovered case blocks with .ph for CSS flips. */
(function () {
  if (!window.matchMedia || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  var x = -1, y = -1, chain = [], q = 0;
  function under() {
    var out = [], el = document.elementFromPoint(x, y);
    while (el && el !== document.documentElement) { out.push(el); el = el.parentElement; }
    return out;
  }
  function fire(el, type) { el.dispatchEvent(new MouseEvent(type, { bubbles: false, clientX: x, clientY: y, view: window })); }
  function sync(dispatch) {
    var now = under();
    if (dispatch) {
      for (var i = 0; i < chain.length; i++) if (now.indexOf(chain[i]) < 0) { fire(chain[i], 'mouseleave'); chain[i].classList && chain[i].classList.remove('ph'); }
      for (var j = now.length - 1; j >= 0; j--) if (chain.indexOf(now[j]) < 0) fire(now[j], 'mouseenter');
    } else {
      chain.forEach(function (e) { if (now.indexOf(e) < 0 && e.classList) e.classList.remove('ph'); });
    }
    now.forEach(function (e) { if (e.classList && e.classList.contains('bleed')) e.classList.add('ph'); });
    chain = now;
  }
  document.addEventListener('mousemove', function (e) { x = e.clientX; y = e.clientY; sync(false); }, { passive: true });
  document.addEventListener('mouseleave', function () { x = y = -1; chain.forEach(function (e) { e.classList && e.classList.remove('ph'); }); chain = []; });
  window.addEventListener('scroll', function () {
    if (x < 0 || q) return;
    q = requestAnimationFrame(function () { q = 0; sync(true); });
  }, { passive: true });
})();
