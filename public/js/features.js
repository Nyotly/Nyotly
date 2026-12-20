// /features — highlight the dashboard tab whose card is in view, and keep it visible in the tab rail.
/* tab rail: highlight the section in view */
(function () {
  var links = [].slice.call(document.querySelectorAll('.ft-rail a')); if (!('IntersectionObserver' in window) || !links.length) return;
  var by = {}; links.forEach(function (a) { by[a.getAttribute('href').slice(1)] = a; });
  var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (!e.isIntersecting) return; links.forEach(function (a) { a.removeAttribute('aria-current'); }); var a = by[e.target.id]; if (a) { a.setAttribute('aria-current', 'true'); var r = a.parentNode; r.scrollTo({ left: a.offsetLeft - (r.clientWidth - a.offsetWidth) / 2, behavior: 'smooth' }); } }); }, { rootMargin: '-45% 0px -50% 0px' });
  document.querySelectorAll('.ft-card').forEach(function (s) { io.observe(s); });
})();
