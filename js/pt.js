/* Page change: when you arrive from another page of the site, the first blocks
   slide up into place, staggered. Nothing covers the page, so there is no wait. */
(function () {
  var KEY = 'pt-in';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Leaving: mark that the next page was opened from inside the site.
  document.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.button > 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest && e.target.closest('a[href]'); if (!a || a.target === '_blank') return;
    var href = a.getAttribute('href'); if (/^(mailto|tel):/.test(href)) return;
    var url = new URL(href, location.href);
    if (url.origin !== location.origin || url.pathname === location.pathname) return;
    try { sessionStorage.setItem(KEY, String(Date.now())); } catch (err) {}
  }, true);

  // Arriving: slide the top blocks in from below, one after another.
  var t = 0;
  try { t = +sessionStorage.getItem(KEY) || 0; sessionStorage.removeItem(KEY); } catch (e) {}
  if (!t || reduce || Date.now() - t > 8000) return;
  var css = document.createElement('style');
  var A = 'animation:ptUp .7s cubic-bezier(.2,.8,.2,1) both;animation-delay:';
  css.textContent = '@keyframes ptUp{from{opacity:0;transform:translateY(40px)}}' +
    // landing: headline, hero grid, first case
    'html.pt-in #dc-root.on #top>div:nth-child(1){' + A + '0ms}html.pt-in #dc-root.on #top>div:nth-child(2){' + A + '90ms}html.pt-in #dc-root.on #work article:first-of-type{' + A + '180ms}' +
    // case page: title, hero image, intro
    'html.pt-in body>div>#top>div>div:nth-child(1){' + A + '0ms}html.pt-in body>div>#top>div>div:nth-child(2){' + A + '90ms}html.pt-in body>div>#top>div>div:nth-child(3){' + A + '180ms}';
  document.head.appendChild(css);
  document.documentElement.classList.add('pt-in');
  setTimeout(function () { document.documentElement.classList.remove('pt-in'); }, 1400);
})();
