/* NYOTLY — private visitor counting. No cookies; no names, emails or typed text; nothing for browsers that ask not to be tracked.
   A random id in this browser (180 days) tells visits apart; a visit ends after 30 quiet minutes. Details: /privacy */
(function () {
  var w = window, d = document, n = navigator, L;
  w.nyTrack = function () {};
  try { L = w.localStorage; } catch (e) { return; }
  if (n.globalPrivacyControl === true || n.doNotTrack === '1' || w.doNotTrack === '1') return;
  if (/^\/(admin|i\/|preview\/|lab\/)/.test(location.pathname)) return;

  var uid = function () { return (crypto.randomUUID ? crypto.randomUUID() : 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, function (c) { var r = Math.random() * 16 | 0; return (c === 'x' ? r : (r & 3 | 8)).toString(16); })); };
  var hex = function (k) { var a = new Uint8Array(k); crypto.getRandomValues(a); return Array.prototype.map.call(a, function (b) { return ('0' + b.toString(16)).slice(-2); }).join(''); };
  var now = Date.now(), nv = false, v, s, sx, landing = false;
  try { v = JSON.parse(L.getItem('ny_v') || 'null'); } catch (e) { v = null; }
  if (!v || !v.id || now - v.t > 180 * 864e5) { v = { id: uid(), t: now }; nv = true; L.setItem('ny_v', JSON.stringify(v)); }
  try { sx = JSON.parse(L.getItem('ny_s') || 'null'); } catch (e) { sx = null; }
  if (!sx || now - sx.t > 30 * 6e4) { sx = { id: hex(8), t: now }; landing = true; }
  s = sx.id;
  var touch = function () { sx.t = Date.now(); try { L.setItem('ny_s', JSON.stringify(sx)); } catch (e) {} };
  touch();
  var internal = L.getItem('nyotly-internal') === '1';

  var q = [], timer;
  function flush(beacon) {
    clearTimeout(timer); if (!q.length) return;
    var body = JSON.stringify({ v: v.id, s: s, i: internal, r: landing ? d.referrer : '', events: q.splice(0, 25) });
    if (beacon && n.sendBeacon && n.sendBeacon('/api/e', new Blob([body], { type: 'text/plain' }))) return;
    try { fetch('/api/e', { method: 'POST', body: body, keepalive: true, headers: { 'Content-Type': 'text/plain' } }); } catch (e) {}
  }
  function send(e, data) {
    var o = { e: e, id: uid(), t: Date.now(), p: location.pathname };
    for (var k in data || {}) o[k] = data[k];
    q.push(o); touch();
    clearTimeout(timer); timer = setTimeout(flush, 1500);
  }
  w.nyTrack = function (e, data) { try { send(e, data); } catch (x) {} };

  /* page view (+ campaign tags on the first page of a visit) */
  function pageView(virtual) {
    var u = new URLSearchParams(location.search), o = { nv: nv && !virtual, l: landing && !virtual, sw: Math.round(screen.width || innerWidth) };
    if (landing && !virtual) { o.us = u.get('utm_source'); o.um = u.get('utm_medium'); o.uc = u.get('utm_campaign'); o.ut = u.get('utm_content'); o.uk = u.get('utm_term'); o.pc = u.has('gclid');   /* Meta adds fbclid (and Instagram utm_medium=social) to ordinary links too: its ads are known by a paid utm_medium */ }
    var m = location.pathname.match(/^\/(?:occasions|create)\/([a-z0-9-]+)/); if (m) o.o = m[1];
    var dz = location.pathname.match(/^\/invitations\/([a-z0-9-]+)$/); if (dz) o.d = dz[1];
    send('page_view', o); nv = false;
  }
  w.nyTrack.page = function () { flush(); pageView(true); landing = false; };
  pageView(false);

  /* engaged time: only while the page is visible */
  var shown = d.visibilityState === 'visible' ? Date.now() : 0, spent = 0;
  d.addEventListener('visibilitychange', function () {
    if (d.visibilityState === 'hidden') { if (shown) spent += Date.now() - shown; shown = 0; if (spent > 500) send('page_leave', { ms: spent }); spent = 0; vitals(); flush(true); }
    else shown = Date.now();
  });
  addEventListener('pagehide', function () { flush(true); });

  /* clicks that matter: previews, Create buttons and partner links (no text, no positions) */
  d.addEventListener('click', function (ev) {
    var a = ev.target && ev.target.closest && ev.target.closest('a[href]'); if (!a) return;
    var h = a.getAttribute('href') || '', p;
    if (a.hasAttribute('data-partner')) { send('partner_click', { pt: a.getAttribute('data-partner'), pl: a.getAttribute('data-place') || '' }); return; }
    if ((p = h.match(/^\/preview\/([a-z0-9-]+)/))) send('design_preview', { d: p[1] });
    else if (/^\/(create|build)(\/|#|$)/.test(h)) send('create_click', { w: (a.closest('[class]') || a).className.toString().split(' ')[0].slice(0, 40) || 'link' });
  }, true);

  /* real page speed (Core Web Vitals, approximate) */
  var lcp = 0, cls = 0, inp = 0, sentV = false;
  try { new PerformanceObserver(function (l) { var e = l.getEntries(); if (e.length) lcp = e[e.length - 1].startTime; }).observe({ type: 'largest-contentful-paint', buffered: true }); } catch (e) {}
  try { new PerformanceObserver(function (l) { l.getEntries().forEach(function (e) { if (!e.hadRecentInput) cls += e.value; }); }).observe({ type: 'layout-shift', buffered: true }); } catch (e) {}
  try { new PerformanceObserver(function (l) { l.getEntries().forEach(function (e) { if (e.interactionId && e.duration > inp) inp = e.duration; }); }).observe({ type: 'event', buffered: true, durationThreshold: 40 }); } catch (e) {}
  function vitals() { if (sentV || !lcp) return; sentV = true; var o = { lcp: Math.round(lcp), cls: Math.round(cls * 1000) / 1000 }; if (inp) o.inp = Math.round(inp); send('web_vitals', o); }
})();
