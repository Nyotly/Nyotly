// NYOTLY invitation motion — GSAP layer for guest pages (approved by the owner, 18 Dec 2026).
// Loaded lazily by public/engine/guest.js, never for reduced-motion visitors. Everything here is an enhancement:
// if this file fails to load, every opening and section still works with its CSS version.
//   · gatefoldRitual — the seal → doors → light → arrival sequence as one timeline (press, release, reveal, arrival)
//   · prepNames / namesArrival — the hosts' names write themselves in, letter by letter, after the opening
//   · coverDepth — layered cover artwork moves at different speeds while the cover scrolls away
//   · heirloomRitual / heirloomDepart — the Heirloom folded-paper opening (src/client/heirloom-ritual.js)
import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
gsap.registerPlugin(ScrollTrigger);
export { heirloomRitual, heirloomDepart } from './heirloom-ritual.js';

const q = (root, sel) => [...root.querySelectorAll(sel)];

/**
 * Gatefold opening as one timeline. CSS transitions on the animated parts are switched off (class .gx) so GSAP alone
 * drives them; only transform and opacity are animated.
 * @returns the timeline (kill it to skip)
 */
export function gatefoldRitual(overlay, { onPetals, onDone }) {
  const $ = s => overlay.querySelector(s);
  const card = $('.gf-card'), whole = $('.gf-whole'), halfL = $('.gf-half-l'), halfR = $('.gf-half-r');
  overlay.classList.add('gx');
  gsap.set(card, { xPercent: -50, yPercent: -50, x: 0, y: 0, transformPerspective: 1800 });
  const tl = gsap.timeline({ defaults: { overwrite: 'auto' } });
  // 1 · press — the seal sinks under the thumb; prompt and controls step back
  tl.to([$('.gf-prompt'), $('.gf-ctrls'), $('.gf-halo')], { autoAlpha: 0, duration: .3, ease: 'power1.out' }, 0)
    .to(whole, { scale: .9, force3D: false, duration: .18, ease: 'power2.in' }, 0)
    .to(whole, { scale: .94, duration: .2, ease: 'power2.out' }, .18)
  // 2 · release — the seal cracks; the halves fall away; light escapes through the seam
    .set(whole, { autoAlpha: 0 }, .38)
    .set([halfL, halfR], { autoAlpha: 1, force3D: false }, .38)
    .to(halfL, { xPercent: -46, yPercent: 34, rotation: -26, scale: .9, autoAlpha: 0, force3D: false, duration: .95, ease: 'power3.in' }, .5)
    .to(halfR, { xPercent: 46, yPercent: 40, rotation: 23, scale: .9, autoAlpha: 0, force3D: false, duration: .95, ease: 'power3.in' }, .53)
    .to($('.gf-light'), { opacity: .55, duration: .6, ease: 'sine.out' }, .42)
  // 3 · reveal — the doors swing on their hinges with weight, overshoot a little and settle; the camera leans in
    .to($('.gf-l'), { rotationY: -116, duration: 1.25, ease: 'power3.inOut' }, .9)
    .to($('.gf-r'), { rotationY: 116, duration: 1.25, ease: 'power3.inOut' }, .96)
    .to($('.gf-l'), { rotationY: -110, duration: .5, ease: 'sine.inOut' }, 2.15)
    .to($('.gf-r'), { rotationY: 110, duration: .5, ease: 'sine.inOut' }, 2.2)
    .to(q(overlay, '.gf-decor img'), { autoAlpha: 0, y: 14, duration: 1.1, ease: 'power2.out', stagger: .06 }, .95)
    .to(card, { scale: 1.05, duration: 2.2, ease: 'sine.inOut' }, .9)
  // 4 · light fills the card, petals drift down
    .to($('.gf-light'), { opacity: 1, duration: 1, ease: 'sine.inOut' }, 1.85)
    .to($('.gf-flash'), { opacity: .85, duration: .9, ease: 'sine.inOut' }, 1.95)
    .call(() => onPetals?.(), null, 2.1)
  // 5 · arrival — the scene dissolves forward into the invitation
    .to(card, { scale: 1.28, autoAlpha: 0, duration: .95, ease: 'power2.in' }, 2.85)
    .to(overlay, { autoAlpha: 0, duration: .9, ease: 'sine.inOut' }, 3.0)
    .call(() => onDone?.(), null, 3.9);
  return tl;
}

/** Hide the cover names until the opening ends (call while the opening is on screen). Returns false if nothing to do. */
export function prepNames(root) {
  const names = q(root, '.cover-names [data-nm], .cover-names .amp');
  if (!names.length) return false;
  gsap.set(names, { autoAlpha: 0 });
  return true;
}

/**
 * The names write themselves in: letters rise out of a soft mask one after another, the ampersand blooms between them.
 * Letters are split only for the duration of the animation; the original text is restored afterwards (screen readers
 * and the "see your names" preview always see plain text).
 */
export function namesArrival(root) {
  const h1 = root.querySelector('.cover-names');
  if (!h1) return;
  const parts = q(h1, '[data-nm], .amp');
  const restore = [];
  const letters = [];
  parts.forEach(el => {
    if (!el.matches('[data-nm]')) return;
    const text = el.textContent;
    restore.push([el, text]);
    el.setAttribute('aria-label', text);
    el.textContent = '';
    for (const word of text.split(/(\s+)/)) {
      if (!word) continue;
      if (/^\s+$/.test(word)) { el.append(word); continue; }
      const w = document.createElement('span');
      w.className = 'nm-word';
      w.setAttribute('aria-hidden', 'true');
      for (const ch of word) { const s = document.createElement('span'); s.className = 'nm-ch'; s.textContent = ch; w.append(s); letters.push(s); }
      el.append(w);
    }
  });
  gsap.set(parts, { autoAlpha: 1 });
  const amp = h1.querySelector('.amp');
  const tl = gsap.timeline({
    onComplete: () => restore.forEach(([el, text]) => { el.textContent = text; el.removeAttribute('aria-label'); gsap.set(el, { clearProps: 'all' }); })
  });
  tl.from(letters, { yPercent: 70, autoAlpha: 0, rotation: 4, transformOrigin: '0% 100%', duration: .9, ease: 'power3.out', stagger: { each: .045, from: 'start' } }, .1);
  if (amp) tl.from(amp, { scale: .4, autoAlpha: 0, rotation: -12, duration: 1.1, ease: 'back.out(1.6)' }, .1 + letters.length * .045 * .5);
  q(root, '.cover-sub, .cover-heading, .cover-date, .cover-time, .cover-city').forEach((el, i) =>
    tl.from(el, { y: 14, autoAlpha: 0, duration: .7, ease: 'power2.out', clearProps: 'transform,opacity,visibility' }, .5 + i * .08));
  return tl;
}

/**
 * Depth for layered covers: far layers drift down as the cover scrolls away, near ones lift a little — the scene
 * keeps its depth instead of moving as one flat picture. Uses the CSS `translate` property through a custom property,
 * so the designs' own transform animations (drifting clouds, swinging lanterns) are untouched.
 */
export function coverDepth(root) {
  const cover = root.querySelector('.sec-cover.has-decor');
  const layers = cover ? q(cover, ':scope > .sec-decor > img') : [];
  if (layers.length < 3) return;
  const n = layers.length;
  layers.forEach((el, i) => {
    const t = getComputedStyle(el).translate;
    const [x = '0px', y = '0px'] = t && t !== 'none' ? t.split(' ') : [];
    el.style.translate = `${x} calc(${y} + var(--depth-y, 0px))`;
    const f = .32 - (i / (n - 1)) * .42;   // far: +32 % of the scroll distance … near: −10 %
    gsap.fromTo(el, { '--depth-y': '0px' }, {
      '--depth-y': () => `${Math.round(f * cover.offsetHeight)}px`, ease: 'none',
      scrollTrigger: { trigger: cover, start: 'top top', end: 'bottom top', scrub: .6, invalidateOnRefresh: true }
    });
  });
}
