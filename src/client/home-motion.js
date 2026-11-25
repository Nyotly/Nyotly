// NYOTLY homepage motion layer (GSAP + ScrollTrigger; Three.js hero loaded on demand).
// Loaded by /js/home.js only when the visitor has not asked for reduced motion.
import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
gsap.registerPlugin(ScrollTrigger);

const finePointer = matchMedia('(hover: hover) and (pointer: fine)').matches;
const mobile = matchMedia('(pointer: coarse)').matches || innerWidth < 760;

/* ───────── 1. Scroll choreography (one system: GSAP replaces the CSS reveal on this page) ───────── */
document.querySelectorAll('.reveal').forEach(el => { el.classList.remove('reveal', 'in'); el.style.transitionDelay = ''; });
const ease = 'power3.out';

// section headings: eyebrow, then heading
gsap.utils.toArray('.sec .eyebrow, .sec .h2, .sec .lead, .fmt-copy > *, .cta-final .h2').forEach(el => {
  gsap.from(el, { y: 28, opacity: 0, duration: .9, ease, scrollTrigger: { trigger: el, start: 'top 88%', once: true } });
});
// occasion tiles: soft pop in a wave
ScrollTrigger.batch('.magic-btn', { start: 'top 95%', once: true, onEnter: els => gsap.from(els, { y: 18, opacity: 0, duration: .6, ease: 'back.out(1.8)', stagger: .08 }) });
ScrollTrigger.batch('.occ-card', { start: 'top 92%', once: true, onEnter: els => gsap.from(els, { y: 26, scale: .92, opacity: 0, duration: .7, ease: 'back.out(1.6)', stagger: .06 }) });
// featured cards: rise and tilt into place
ScrollTrigger.batch('.feat-card', { start: 'top 92%', once: true, onEnter: els => gsap.from(els, { y: 60, rotateX: 14, transformPerspective: 900, transformOrigin: '50% 100%', opacity: 0, duration: 1, ease, stagger: .1 }) });
// how it works: the dotted line draws, then each step lights up
const steps = document.querySelector('.steps');
if (steps) {
  const line = gsap.timeline({ scrollTrigger: { trigger: steps, start: 'top 80%', once: true } });
  line.fromTo(steps, { '--line': 0 }, { '--line': 1, duration: 1.1, ease: 'power2.inOut' })
      .from('.step-ico', { scale: .4, opacity: 0, duration: .6, ease: 'back.out(2)', stagger: .22 }, '<.1')
      .from('.step h3, .step p, .step-n', { y: 14, opacity: 0, duration: .6, ease, stagger: .05 }, '<.2');
}
// why-NYOTLY cards
ScrollTrigger.batch('.why4 li', { start: 'top 92%', once: true, onEnter: els => gsap.from(els, { y: 34, opacity: 0, duration: .8, ease, stagger: .07 }) });
// burgundy experience list
gsap.from('.exp-chips li', { y: 16, opacity: 0, duration: .5, ease, stagger: .06, scrollTrigger: { trigger: '.exp-chips', start: 'top 88%', once: true } });
// format previews drift in from their side
gsap.utils.toArray('.fmt-sec .fmt-media').forEach(m => {
  const fromLeft = !m.closest('.fmt-rev');
  gsap.from(m, { x: fromLeft ? -40 : 40, opacity: 0, rotate: fromLeft ? -2 : 2, duration: 1, ease, scrollTrigger: { trigger: m, start: 'top 85%', once: true } });
});

/* ───────── 2. 3D smartphone showcase (CSS 3D, scrubbed by scroll) ───────── */
const phones = document.querySelector('.phones');
if (phones) {
  phones.style.perspective = '1400px';
  gsap.set('.phone', { transformStyle: 'preserve-3d' });
  gsap.fromTo('.phone-front', { rotateY: -32, rotateX: 10, y: 80, z: -120 },
    { rotateY: -8, rotateX: 2, y: 0, z: 0, ease: 'none', scrollTrigger: { trigger: phones, start: 'top bottom', end: 'center center', scrub: .8 } });
  gsap.fromTo('.phone-back', { rotateY: 26, rotateZ: -10, x: -40, y: 140, z: -220 },
    { rotateY: 14, rotateZ: -6, x: 0, y: 0, z: -80, ease: 'none', scrollTrigger: { trigger: phones, start: 'top bottom', end: 'center center', scrub: .8 } });
  if (finePointer) {
    const qx = gsap.quickTo('.phones', 'rotationY', { duration: .8, ease: 'power3' }), qy = gsap.quickTo('.phones', 'rotationX', { duration: .8, ease: 'power3' });
    gsap.set('.phones', { transformStyle: 'preserve-3d' });
    phones.addEventListener('pointermove', e => { const r = phones.getBoundingClientRect(); qx(((e.clientX - r.left) / r.width - .5) * 14); qy(-((e.clientY - r.top) / r.height - .5) * 10); });
    phones.addEventListener('pointerleave', () => { qx(0); qy(0); });
  }
}

/* ───────── 3. Floating florals & gentle parallax ───────── */
gsap.utils.toArray('.corner').forEach((c, i) => {
  gsap.to(c, { yPercent: 18, rotate: i % 2 ? -6 : 6, ease: 'none', scrollTrigger: { trigger: c.parentElement, start: 'top bottom', end: 'bottom top', scrub: 1 } });
});
if (document.querySelector('.hero .hv')) gsap.to('.hero .hv', { yPercent: -8, ease: 'none', scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: .6 } });
gsap.to('.cta-final .h2', { yPercent: -12, ease: 'none', scrollTrigger: { trigger: '.cta-final', start: 'top bottom', end: 'bottom top', scrub: 1 } });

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
        onOpened: () => { hv.dataset.state = 'opened'; after.hidden = false; live.textContent = 'Invitation opened: You’re invited — Aarav and Meera, 20 February 2027, Jaipur.'; }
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
