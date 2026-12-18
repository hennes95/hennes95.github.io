/* Rule: every impact number (the blue serif stat numbers) counts up from 0 when it scrolls into view.
   The real number stays in the HTML (readable without JS, for screen readers and for search); this script only
   animates the digits of its first text node, so "+3.5%", "60%" or "2x" keep their prefix, suffix and decimals.
   Effort numbers (grey) and context figures don't count. Works in every browser (no scroll-timeline or style
   queries, which iOS Safari lacks); never writes el.style. Off for reduced motion. */
(function () {
  if (matchMedia('(prefers-reduced-motion:reduce)').matches || !('IntersectionObserver' in window)) return;
  /* stat numbers only (tiles, solution stats, figures), not numbered lists like Aliado's principles */
  var SEL = '.cu, :is(.ctile,.kstat,.sg) [style*="color:#2B4BFF"][style*="New York"]';
  var NUM = /^([^\d]*?)(\d+(?:[.,]\d+)?)(.*)$/;
  function textNode(el) {
    for (var n = el.firstChild; n; n = n.nextSibling) if (n.nodeType === 3 && /\d/.test(n.nodeValue)) return n;
    return null;
  }
  var items = [];
  [].forEach.call(document.querySelectorAll(SEL), function (el) {
    if (el.closest('header,#contact,.nxt,[aria-hidden="true"],.tf-flat') || el._cu) return;
    var t = textNode(el); if (!t) return;
    var m = t.nodeValue.trim().match(NUM); if (!m) return;
    var sep = m[2].indexOf(',') > -1 ? ',' : '.', dec = (m[2].split(/[.,]/)[1] || '').length;
    el._cu = { t: t, pre: m[1], to: parseFloat(m[2].replace(',', '.')), dec: dec, sep: sep, post: m[3], done: false };
    items.push(el);
  });
  function show(el, v) {
    var c = el._cu, s = v.toFixed(c.dec); if (c.sep === ',') s = s.replace('.', ',');
    c.t.nodeValue = c.pre + s + c.post;
  }
  function run(el) {
    var c = el._cu; if (c.done) return; c.done = true;
    var t0 = performance.now(), D = 1400;
    (function step(now) {
      var p = Math.min(1, (now - t0) / D), e = 1 - Math.pow(1 - p, 3);
      show(el, c.to * e); if (p < 1) requestAnimationFrame(step); else show(el, c.to);
    })(t0);
  }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); run(e.target); } });
  }, { threshold: 0.6 });
  items.forEach(function (el) {
    var r = el.getBoundingClientRect();
    if (r.bottom < 0) return;            /* already scrolled past (e.g. reload mid-page): leave the final number */
    show(el, 0); io.observe(el);
  });
})();
