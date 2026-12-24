/* NYOTLY opening film: the gate. Loaded synchronously in the home page <head> so the decision is made before the first paint.
   Plays once per visitor (first visit only), never for returning visitors, crawlers, reduced motion, data saver or very slow connections.
   ?intro=1 forces it (to preview), ?intro=0 turns it off. If the film script never arrives, the ivory cover lifts by itself after 3.6 s,
   so nobody can be stuck on it. */
(function () {
  try {
    var d = document.documentElement, q = location.search, K = 'nyotly-intro';
    var force = /[?&]intro=1\b/.test(q), off = /[?&]intro=0\b/.test(q);
    var seen = false; try { seen = !!localStorage.getItem(K); } catch (e) { seen = true; }
    var c = navigator.connection || {};
    var internal = document.referrer && document.referrer.indexOf(location.origin) === 0;
    var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    var bot = /bot|crawl|spider|slurp|lighthouse|pagespeed|preview/i.test(navigator.userAgent);
    var play = force || !(off || seen || internal || calm || bot || c.saveData || /(^|-)2g$/.test(c.effectiveType || ''));
    if (!play) return;
    try { localStorage.setItem(K, String(Date.now())); } catch (e) {}
    d.className += ' nx-on';
    var s = document.createElement('style');
    s.textContent = 'html.nx-on{overflow:hidden}html.nx-on::after{content:"";position:fixed;inset:0;z-index:9999;pointer-events:none;' +
      'background:radial-gradient(60% 50% at 50% 42%,#FFF9EC,#F3E7D3 70%,#EADBC0);animation:nx-cover .45s ease 3.6s forwards}' +
      '@keyframes nx-cover{to{opacity:0;visibility:hidden}}html.nx-live::after{display:none}';
    document.head.appendChild(s);
    ['/intro.css', '/seal.webp', '/logo-t-480.webp', '/img/designs/royal-burgundy-wedding-001-phone-400.webp', '/img/pdf/sample-1.webp', '/img/video/shiv-vivah.webp'].forEach(function (h) { var l = document.createElement('link'); l.rel = 'preload'; l.href = h; l.as = /css$/.test(h) ? 'style' : 'image'; document.head.appendChild(l); });
    window.__nxStart = performance.now();
    // the film must start within 4 s; if its script is late or blocked, give the page back (the film then stays away)
    setTimeout(function () { if (d.className.indexOf('nx-live') < 0) d.className = d.className.replace(/\s*nx-on\b/g, ''); }, 4000);
  } catch (e) {}
})();
