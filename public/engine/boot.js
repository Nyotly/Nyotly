// Watches the "Preparing your invitation…" screen so a guest is never left there. Plain script, no imports: it must work when the invitation's own code cannot.
(function () {
  'use strict';
  var KEY = 'nyotly:boot-again', shown = false, gaveUp = false;
  function waiting() { return document.getElementById('boot'); }
  function store(set) { try { if (set) sessionStorage.setItem(KEY, String(Date.now())); return Date.now() - Number(sessionStorage.getItem(KEY) || 0) < 60000; } catch (e) { return true; } }
  function again() {   // fetch every code file afresh first, so an out-of-date copy kept by the browser is replaced, then open the page again
    var go = function () { go = function () {}; location.reload(); }, t = setTimeout(function () { go(); }, 6000), urls = {};
    try { performance.getEntriesByType('resource').forEach(function (r) { var u = r.name.split('#')[0]; if (u.indexOf(location.origin + '/') === 0 && /\.(js|css)(\?|$)/.test(u)) urls[u] = 1; }); } catch (e) {}
    if (!window.fetch || !window.Promise) return go();
    Promise.all(Object.keys(urls).map(function (u) { return fetch(u, { cache: 'reload' }).catch(function () {}); })).then(function () { clearTimeout(t); go(); });
  }
  function slow(broken) {
    var boot = waiting(); if (!boot) return;
    var box = boot.firstElementChild, title = box.querySelector('h1'), p = box.querySelector('.boot-help');
    broken = gaveUp = gaveUp || broken === true;
    if (broken) title.textContent = 'This invitation could not open';
    if (!shown) {
      shown = true; p = document.createElement('p'); p.className = 'boot-help'; p.setAttribute('role', 'status');
      var b = document.createElement('button'); b.type = 'button'; b.className = 'btn boot-again'; b.textContent = 'Try again'; b.addEventListener('click', again); box.append(p, b); missing();
    }
    p.textContent = broken ? 'Part of the page was blocked or did not arrive. Please try again. If it happens again, switch off any ad blocker for this page or open the link in another browser.' : 'This is taking longer than usual. It will open by itself when it is ready, or you can try again.';
  }
  // names the files that do not answer, so a photo of the screen is enough to find the cause
  function missing() {
    if (!window.fetch || !window.AbortController) return;
    var files = ['guest', 'render', 'rsvp', 'music', 'guest-extras', 'schema', 'book'], lost = [], left = files.length;
    files.forEach(function (f) {
      var c = new AbortController(), t = setTimeout(function () { c.abort(); }, 6000);
      fetch('/engine/' + f + '.js', { signal: c.signal }).then(function (r) { if (!r.ok) lost.push(f); }, function () { lost.push(f); }).then(function () {
        clearTimeout(t); if (--left || !waiting() || !lost.length) return;
        var s = document.createElement('small'); s.className = 'boot-lost'; s.textContent = 'Not received: ' + lost.join(', '); waiting().firstElementChild.append(s);
      });
    });
  }
  function failed() { if (!waiting()) return; if (store(false)) return slow(true); store(true); again(); }   // one quiet second try, then an explanation
  addEventListener('error', function (e) {
    var t = e.target, code = t && t.tagName === 'SCRIPT' && /\/engine\//.test(t.src || ''), thrown = t === window && /\/engine\//.test(e.filename || '');
    if (code || thrown) waiting() ? failed() : document.addEventListener('DOMContentLoaded', failed, { once: true });
  }, true);
  setTimeout(slow, 9000);
})();
