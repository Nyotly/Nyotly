/* NYOTLY opening film — "The Art of an Invitation" (about 5 s, first visit only; the gate in intro-gate.js decides).
   1 anticipation: ivory paper, champagne light, drifting gold dust
   2 the signature envelope: the gold N wax seal presses down, cracks, the flap lifts, the card rises
   3 the celebration: a website, a PDF and a video fan out of the card — wedding, birthday, home, puja
   4 the reveal: the official logo is drawn out of light, the tagline settles, and the film opens like two doors onto the home page.
   The home page loads underneath the whole time. Skip is there from the first frame (also Esc). Sound is off until the visitor
   taps it; it is a soft chime synthesised in the browser, so there is no music licence involved. Any error, a late stylesheet or a
   frozen tab ends the film at once — nobody can be stuck on it. */
(() => {
const d = document.documentElement;
const calm = d.classList.contains('nx-calm');   // reduced motion: a still, gentle version (logo and tagline fade in and out)
if (d.classList.contains('nx-on')) start();

function start() {
  const T0 = performance.now();
  let ended = false, audio = null, timers = [], R0 = 0;
  const later = (ms, f) => timers.push(setTimeout(f, ms));

  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html) e.innerHTML = html; return e; };
  const film = el('div', 'nx');
  film.setAttribute('role', 'dialog'); film.setAttribute('aria-modal', 'true'); film.setAttribute('aria-label', 'NYOTLY — Where invitations become celebrations');
  const dust = Array.from({ length: 16 }, (_, i) => `<i style="--x:${(i * 61) % 100}%;--y:${30 + (i * 37) % 70}%;--d:${(i % 5) * .35}s;--s:${2 + (i % 3)}px"></i>`).join('');
  // fixed markup only (no visitor data)
  film.innerHTML = `
  <div class="nx-door nx-door-l"></div><div class="nx-door nx-door-r"></div>
  <div class="nx-stage" aria-hidden="true">
    <div class="nx-light"></div><div class="nx-dust">${dust}</div>
    <div class="nx-env">
      <div class="nx-back"></div>
      <div class="nx-card"><span class="nx-card-k">You are invited</span><span class="nx-card-r"></span></div>
      <div class="nx-front"></div>
      <div class="nx-flap"><span class="nx-flap-out"></span><span class="nx-flap-in"></span></div>
      <div class="nx-seal"><img class="nx-s1" src="/seal.webp" alt="" width="240" height="240"><img class="nx-s2" src="/seal.webp" alt="" width="240" height="240"></div>
      <span class="nx-sheen"></span>
    </div>
    <div class="nx-fan">
      <figure class="nx-g nx-g-web"><span class="nx-ph"><img src="/img/designs/royal-burgundy-wedding-001-phone-400.webp" alt="" width="400" height="866" decoding="async"></span><figcaption>Website</figcaption></figure>
      <figure class="nx-g nx-g-pdf"><span class="nx-pg"><img src="/img/pdf/sample-1.webp" alt="" width="420" height="822" decoding="async"></span><figcaption>PDF</figcaption></figure>
      <figure class="nx-g nx-g-vid"><span class="nx-vd"><img src="/img/video/shiv-vivah.webp" alt="" width="240" height="360" decoding="async"><b></b></span><figcaption>Video</figcaption></figure>
    </div>
    <p class="nx-occ"><span>Weddings</span><span>Birthdays</span><span>Griha Pravesh</span><span>Pujas</span><span>Family</span></p>
    <div class="nx-brand">
      <span class="nx-bloom"></span>
      <img class="nx-logo" src="/logo-t-480.webp" alt="" width="480" height="152">
      <p class="nx-tag">Where invitations become celebrations</p>
      <p class="nx-tag-hi" lang="hi">जहाँ आमंत्रण बने उत्सव</p>
    </div>
  </div>
  <p class="sr-only">NYOTLY. Where invitations become celebrations.</p>
  <button type="button" class="nx-skip">Skip intro <span aria-hidden="true">→</span></button>
  <button type="button" class="nx-snd" aria-pressed="false"><span aria-hidden="true" class="nx-snd-i"></span><span class="nx-snd-t">Sound</span></button>`;
  // pictures are painted onto canvases: they look the same, but a canvas never counts as the page's "largest paint",
  // so the film does not hide how fast the home page itself appears (Core Web Vitals)
  film.querySelectorAll('img').forEach(img => {
    const cv = document.createElement('canvas'); cv.className = img.className; cv.width = +img.getAttribute('width'); cv.height = +img.getAttribute('height');
    const im = new Image(); im.decoding = 'async';
    im.onload = () => { try { cv.getContext('2d').drawImage(im, 0, 0, cv.width, cv.height); } catch {} };
    im.onerror = () => { cv.style.visibility = 'hidden'; };
    im.src = img.getAttribute('src'); img.replaceWith(cv);
  });

  const skip = film.querySelector('.nx-skip'), snd = film.querySelector('.nx-snd');
  const shut = () => { if (document.body) [...document.body.children].forEach(c => { if (c !== film) c.inert = true; }); };
  const open = () => { if (document.body) [...document.body.children].forEach(c => { if (c !== film) c.inert = false; }); };

  function finish(fast) {
    if (ended) return; ended = true; timers.forEach(clearTimeout);
    open(); d.classList.remove('nx-on'); d.classList.add('nx-done');
    if (audio) audio.stop();
    film.classList.add(fast ? 'is-skip' : 'is-gone');
    setTimeout(() => { film.remove(); d.classList.remove('nx-live', 'nx-done', 'nx-calm'); }, fast ? (calm ? 650 : 320) : 900);
    const hero = document.querySelector('.hero.hp'); if (hero && !fast) { hero.classList.add('nx-arrive'); setTimeout(() => hero.classList.remove('nx-arrive'), 1600); }
    document.removeEventListener('keydown', onKey);
    window.dispatchEvent(new CustomEvent('nyotly:intro-done'));
  }
  const onKey = e => { if (e.key === 'Escape') finish(true); };

  // the stylesheet was requested by the gate at the very start; roll as soon as it is ready (up to 5 s after the page began)
  const css = document.getElementById('nx-css');
  let rolled = false;
  const abort = () => { rolled = true; d.classList.remove('nx-on', 'nx-calm'); };
  const roll = () => {
    if (rolled) return; rolled = true;
    if (ended || !d.classList.contains('nx-on') || performance.now() - (window.__nxStart || T0) > 5000) { abort(); return; }
    try { localStorage.setItem('nyotly-intro', String(Date.now())); } catch {}   // seen only once it really plays
    d.append(film); d.classList.add('nx-live'); shut();
    if (!document.body) document.addEventListener('DOMContentLoaded', () => { if (!ended) shut(); }, { once: true });
    if (calm) film.classList.add('is-calm');
    skip.addEventListener('click', () => finish(true)); document.addEventListener('keydown', onKey);
    snd.addEventListener('click', () => { const on = snd.getAttribute('aria-pressed') !== 'true'; snd.setAttribute('aria-pressed', String(on)); snd.querySelector('.nx-snd-t').textContent = on ? 'Sound on' : 'Sound'; if (on) (audio ||= chime()).on(); else audio?.off(); });
    skip.focus({ preventScroll: true });
    requestAnimationFrame(() => { R0 = performance.now(); film.classList.add('is-run'); });
    if (calm) later(2800, () => finish(true));
    else later(4700, () => finish(false));     // the doors open at 4.7 s
    later(9000, () => finish(true));           // absolute limit, whatever happens
    document.addEventListener('visibilitychange', () => { if (document.hidden) finish(true); }, { once: true });
  };
  const ready = () => getComputedStyle(d).getPropertyValue('--nx-ready').trim() === '1';   // the stylesheet really applied
  if (!css) abort();
  else if (ready()) roll();
  else { css.addEventListener('load', () => ready() ? roll() : abort()); css.addEventListener('error', abort);
    setTimeout(() => { if (!rolled) { if (ready()) roll(); else abort(); } }, Math.max(0, 5000 - (performance.now() - (window.__nxStart || T0)))); }
  window.addEventListener('error', () => finish(true), { once: true });

  /* soft synthesised chimes, timed to the film: the seal cracks (1.35 s), the flap lifts (1.7 s), the logo appears (3.3 s) */
  function chime() {
    let ctx, master;
    const CUES = [[1350, [1318.5, 1975.5], .16], [1750, [659.3, 987.8], .12], [3300, [523.3, 659.3, 784, 1046.5], .18]];
    const ring = (at, freqs, vol) => { freqs.forEach((f, k) => { const o = ctx.createOscillator(), g = ctx.createGain(); o.type = 'sine'; o.frequency.value = f;
      g.gain.setValueAtTime(0, at); g.gain.linearRampToValueAtTime(vol / (k + 1), at + .02); g.gain.exponentialRampToValueAtTime(.0001, at + 2.4); o.connect(g).connect(master); o.start(at); o.stop(at + 2.5); }); };
    return {
      on() {
        try {
          ctx ||= new (window.AudioContext || window.webkitAudioContext)(); ctx.resume();
          master ||= ctx.createGain(); master.connect(ctx.destination); master.gain.value = .55;
          const base = ctx.currentTime, since = performance.now() - R0;
          CUES.forEach(([ms, f, v]) => { if (ms > since) ring(base + (ms - since) / 1000, f, v); });
          if (CUES.every(([ms]) => ms <= since)) ring(base, [784, 1046.5], .12);
        } catch { /* no audio: the film is complete without it */ }
      },
      off() { if (master && ctx) master.gain.setTargetAtTime(0, ctx.currentTime, .05); },
      stop() { if (!ctx) return; try { master.gain.setTargetAtTime(0, ctx.currentTime, .3); setTimeout(() => ctx.close(), 900); } catch {} },
    };
  }
}
})();
