/* Hover while scrolling: browsers only update hover when the mouse moves, so a
   card that scrolls under a resting cursor stays unflipped. After scrolling
   stops, if the cursor has rested on the same spot for a while, send the
   enter/leave events a mouse move would (and mark case blocks with .ph for CSS
   flips). Leaving happens at once; entering waits, so it doesn't feel sudden.
   Moving the mouse cancels the wait: the browser's own hover then applies. */
(function () {
  if (!window.matchMedia || !matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  var DELAY = 3500;
  var x = -1, y = -1, chain = [], q = 0, wait = 0;
  function under() {
    var out = [], el = document.elementFromPoint(x, y);
    while (el && el !== document.documentElement) { out.push(el); el = el.parentElement; }
    return out;
  }
  function fire(el, type) { el.dispatchEvent(new MouseEvent(type, { bubbles: false, clientX: x, clientY: y, view: window })); }
  function leaveGone(now) {
    var kept = [];
    for (var i = 0; i < chain.length; i++) {
      if (now.indexOf(chain[i]) < 0) { fire(chain[i], 'mouseleave'); chain[i].classList && chain[i].classList.remove('ph'); }
      else kept.push(chain[i]);
    }
    chain = kept;
  }
  function enterNew() {
    var now = under();
    leaveGone(now);
    for (var j = now.length - 1; j >= 0; j--) if (chain.indexOf(now[j]) < 0) fire(now[j], 'mouseenter');
    now.forEach(function (e) { if (e.classList && e.classList.contains('bleed')) e.classList.add('ph'); });
    chain = now;
  }
  document.addEventListener('mousemove', function (e) {
    x = e.clientX; y = e.clientY; clearTimeout(wait);
    var now = under();
    chain.forEach(function (el) { if (now.indexOf(el) < 0 && el.classList) el.classList.remove('ph'); });
    now.forEach(function (el) { if (el.classList && el.classList.contains('bleed')) el.classList.add('ph'); });
    chain = now;
  }, { passive: true });
  document.addEventListener('mouseleave', function () { x = y = -1; clearTimeout(wait); chain.forEach(function (e) { e.classList && e.classList.remove('ph'); }); chain = []; });
  window.addEventListener('scroll', function () {
    if (x < 0) return;
    if (!q) q = requestAnimationFrame(function () { q = 0; leaveGone(under()); });
    clearTimeout(wait); wait = setTimeout(enterNew, DELAY);
  }, { passive: true });
})();
