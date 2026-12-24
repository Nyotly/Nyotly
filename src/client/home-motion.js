// NYOTLY homepage motion layer (GSAP + ScrollTrigger; Three.js hero loaded on demand).
// Loaded by /js/home.js only when the visitor has not asked for reduced motion.
import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
gsap.registerPlugin(ScrollTrigger);

const finePointer = matchMedia('(hover: hover) and (pointer: fine)').matches;
const mobile = matchMedia('(pointer: coarse)').matches || innerWidth < 760;

/* ───────── 1. Scroll choreography (one system: GSAP replaces the CSS reveal on this page) ───────── */
// this layer starts after the page has loaded; anything the CSS reveal has already shown stays as it is
const shown = new Set([...document.querySelectorAll('.reveal.in')].flatMap(el => [el, ...el.querySelectorAll('*')]));
const fresh = el => !shown.has(el) && el.getBoundingClientRect().top > innerHeight;
document.querySelectorAll('.reveal').forEach(el => { if (!el.classList.contains('in')) { el.classList.remove('reveal'); el.style.transitionDelay = ''; } });
const ease = 'power3.out';

// section headings: eyebrow, then heading
gsap.utils.toArray('.sec .eyebrow, .sec .h2, .sec .lead, .fmt-copy > *').filter(fresh).forEach(el => {
  gsap.from(el, { y: 28, opacity: 0, duration: .9, ease, scrollTrigger: { trigger: el, start: 'top 88%', once: true } });
});
// occasion tiles: soft pop in a wave
// format previews drift in from their side
gsap.utils.toArray('.fmt-sec .fmt-media').filter(fresh).forEach(m => {
  const fromLeft = !m.closest('.fmt-rev');
  gsap.from(m, { x: fromLeft ? -40 : 40, opacity: 0, rotate: fromLeft ? -2 : 2, duration: 1, ease, scrollTrigger: { trigger: m, start: 'top 85%', once: true } });
});

/* ───────── 3. Floating florals & gentle parallax ───────── */
gsap.utils.toArray('.corner').forEach((c, i) => {
  gsap.to(c, { yPercent: 18, rotate: i % 2 ? -6 : 6, ease: 'none', scrollTrigger: { trigger: c.parentElement, start: 'top bottom', end: 'bottom top', scrub: 1 } });
});
if (document.querySelector('.hero .hv')) gsap.to('.hero .hv', { yPercent: -8, ease: 'none', scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: .6 } });

/* ───────── 4. 3D Living Envelope in the hero ───────── */
function capable() {
  if (navigator.connection?.saveData) return false;
  if ((navigator.deviceMemory || 8) < 4 || (navigator.hardwareConcurrency || 8) < 4) return false;
  try { return !!document.createElement('canvas').getContext('webgl2'); } catch { return false; }
}
const hv = document.getElementById('hv');
const forced = new URLSearchParams(location.search).get('mode');
if (hv && forced !== 'lite' && (forced === '3d' || capable())) {
  const ready = Promise.all([
    new Promise(r => document.readyState === 'complete' ? r() : addEventListener('load', r, { once: true })),
    new Promise(r => { const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { io.disconnect(); r(); } }); io.observe(hv); })
  ]).then(() => new Promise(r => (window.requestIdleCallback || setTimeout)(r, { timeout: 1200 })));
  ready.then(async () => {
    try {
      const { createEnvelope3D } = await import('./envelope3d.js');
      const host = document.createElement('div'); host.className = 'hv3d'; hv.prepend(host);
      const after = document.getElementById('hv-after'), live = document.getElementById('hv-live');
      const api = await createEnvelope3D(host, {
        lite: mobile, fitWidth: 3 * 1.55, florals: 'none', pointerTarget: hv,
        onOpenStart: () => { hv.dataset.state = 'opening'; },
        onOpened: () => { hv.dataset.state = 'opened'; after.hidden = false; live.textContent = 'Invitation opened: You’re invited — Amit and Janaki, 20 February 2027, Jaipur.'; }
      });
      hv.classList.add('is-3d');
      window.__hero3d = api;
      // the (now invisible) CSS button stays as the accessible, tappable control
      const btn = document.getElementById('hv-env');
      btn.addEventListener('click', e => { e.stopImmediatePropagation(); if (hv.dataset.state === 'idle') api.open(); }, { capture: true });
      document.getElementById('hv-replay').addEventListener('click', e => {
        e.stopImmediatePropagation(); after.hidden = true; live.textContent = ''; hv.dataset.state = 'idle'; api.reset(); setTimeout(() => api.open(), 350);
      }, { capture: true });
    } catch { /* stay on the CSS envelope */ }
  });
}
