// NYOTLY — the Heirloom opening as one GSAP timeline (public/engine/openings/heirloom.js builds the object).
// Re-exported by invite-motion.js, so it loads with the guest page's motion layer. Times are seconds from the tap and
// follow the plan's 14 steps; tune them here. Only transform and opacity move (plus the frame's stroke being drawn).
import { gsap } from 'gsap';

const q = (root, sel) => [...root.querySelectorAll(sel)];
const rad = d => d * Math.PI / 180;

/** whole visible letters, so Devanagari vowel signs and joined letters stay with their consonant */
const seg = typeof Intl !== 'undefined' && Intl.Segmenter ? new Intl.Segmenter(undefined, { granularity: 'grapheme' }) : null;
const graphemes = w => seg ? [...seg.segment(w)].map(x => x.segment) : /[\u0900-\u097F]/.test(w) ? [w] : [...w];

/** split a name into letters for its arrival; returns [letters, restore] */
function splitName(el) {
  const text = el.textContent, letters = [];
  el.setAttribute('aria-label', text); el.textContent = '';
  for (const word of text.split(/(\s+)/)) {
    if (!word) continue;
    if (/^\s+$/.test(word)) { el.append(word); continue; }
    const w = document.createElement('span'); w.className = 'nm-word'; w.setAttribute('aria-hidden', 'true');
    for (const ch of graphemes(word)) { const s = document.createElement('span'); s.className = 'nm-ch'; s.textContent = ch; w.append(s); letters.push(s); }
    el.append(w);
  }
  return [letters, () => { el.textContent = text; el.removeAttribute('aria-label'); }];
}

/**
 * Tap → seal presses and lifts → cord falls away → cap folds back → left wing bends open, then the right →
 * card rises, the seal becomes the crest, the frame draws in → the card writes itself in → onReady.
 * @returns the timeline (kill it to skip)
 */
export function heirloomRitual(overlay, { onReady } = {}) {
  const $ = s => overlay.querySelector(s);
  const obj = $('.hl-obj'), W = obj.offsetWidth, H = obj.offsetHeight;
  const seal = $('.hl-seal'), card = $('.hl-card'), cap = $('.hl-cap');
  const wl = $('.hl-wl'), s1 = $('.hl-s1'), s2 = $('.hl-s2'), wr = $('.hl-wr'), vl = $('.hl-vl'), vr = $('.hl-vr');
  const castL = $('.hl-cast-l'), castR = $('.hl-cast-r');
  overlay.classList.add('gx');

  gsap.set(seal, { z: 12, scale: 1 });
  gsap.set(card, { z: 0 });
  gsap.set(cap, { z: 5, rotationX: 0 });
  gsap.set(wl, { z: 4, rotationY: 0 }); gsap.set([s1, s2], { rotationY: 0 });
  gsap.set(wr, { z: 2, rotationY: 0 });
  gsap.set(vl, { z: 3, rotationY: 0 }); gsap.set(vr, { z: 1, rotationY: 0 });
  q(overlay, '.hl-cord').forEach(el => gsap.set(el, { z: 7 }));

  // paper shading follows each panel's angle: turning away from the light darkens it; its cast shadow peaks when lifted
  const panels = [
    { el: cap, axis: 'rotationX', k: .34 },
    { el: s1, axis: 'rotationY', k: .4, base: wl },
    { el: s2, axis: 'rotationY', k: .46, base: wl, also: s1 },
    { el: wr, axis: 'rotationY', k: .36 }
  ].map(p => ({ ...p, f: p.el.querySelector(':scope > .f > .hl-sh'), b: p.el.querySelector(':scope > .b > .hl-sh') }));
  const shade = () => {
    for (const p of panels) {
      let a = gsap.getProperty(p.el, p.axis);
      if (p.base) a += gsap.getProperty(p.base, 'rotationY');
      if (p.also) a += gsap.getProperty(p.also, 'rotationY');
      const c = Math.cos(rad(a));
      gsap.set(p.f, { opacity: c > 0 ? p.k * (1 - c) : 0 });
      gsap.set(p.b, { opacity: c < 0 ? p.k * .8 * (1 + c) : 0 });
    }
    const aL = Math.abs(gsap.getProperty(wl, 'rotationY')), aR = Math.abs(gsap.getProperty(wr, 'rotationY'));
    gsap.set(castL, { opacity: .9 * Math.sin(rad(Math.min(aL, 180))) * gsap.getProperty(wl, 'opacity') });
    gsap.set(castR, { opacity: .9 * Math.sin(rad(Math.min(aR, 180))) * gsap.getProperty(wr, 'opacity') });
  };

  const names = q(overlay, '.hl-names [data-nm]');
  const split = names.map(splitName);
  const letters = split.flatMap(([l]) => l);
  gsap.set(names, { autoAlpha: 1 });
  gsap.set(letters, { autoAlpha: 0 });
  gsap.set(q(overlay, '.hl-t, .hl-conn'), { autoAlpha: 0, y: 16 });

  const tl = gsap.timeline({ defaults: { overwrite: 'auto' }, onUpdate: shade });
  // 3 · press: the seal sinks 4 % under the thumb
  tl.to(seal, { scale: .96, duration: .16, ease: 'power2.in' }, 0)
  // 4 · lift: the seal rises off the paper; the cord's two halves slide apart and fall away
    .to(seal, { scale: 1.07, z: 44, duration: .36, ease: 'power3.out' }, .16)
    .to($('.hl-cord-l'), { x: -W * .42, y: H * .08, rotation: -10, autoAlpha: 0, duration: .55, ease: 'power2.in' }, .2)
    .to($('.hl-cord-r'), { x: W * .42, y: H * .09, rotation: 9, autoAlpha: 0, duration: .55, ease: 'power2.in' }, .23)
  // 5 · the arched cap folds back on its hinge; light spills onto the top of the card
    .to(cap, { rotationX: 168, duration: .8, ease: 'power3.inOut' }, .4)
    .to($('.hl-spill'), { opacity: .65, duration: .6, ease: 'sine.out' }, .6)
  // 6 · the left wing opens in two segments, so it bends instead of swinging like a board; its vellum follows 120 ms behind
    .to(wl, { rotationY: -158, duration: 1, ease: 'power3.inOut' }, .8)
    .to(s2, { rotationY: 38, duration: .5, ease: 'power2.out' }, .8)
    .to(s2, { rotationY: -6, duration: .55, ease: 'power2.inOut' }, 1.3)
    .to(vl, { rotationY: -150, duration: 1, ease: 'power3.inOut' }, .92)
  // 7 · the right wing a beat later, so the layers never move as one block
    .to(wr, { rotationY: 156, duration: 1, ease: 'power3.inOut' }, 1)
    .to(vr, { rotationY: 148, duration: 1, ease: 'power3.inOut' }, 1.12)
  // 8 · the card rises toward the guest and settles; the wings ease outward and soften; florets begin to drift down (CSS)
    .call(() => overlay.classList.add('s-petals'), null, 1.8)
    .to(card, { z: 44, duration: .55, ease: 'power3.out' }, 1.8)
    .to(card, { z: 38, duration: .3, ease: 'sine.inOut' }, 2.35)
    .to(wl, { rotationY: -166, autoAlpha: .5, duration: .8, ease: 'power3.out' }, 1.8)
    .to(wr, { rotationY: 164, autoAlpha: .5, duration: .8, ease: 'power3.out' }, 1.85)
    .to([vl, vr, cap], { autoAlpha: .4, duration: .8, ease: 'power3.out' }, 1.85)
    .to($('.hl-spill'), { opacity: 0, duration: .8, ease: 'sine.inOut' }, 2)
  // 9 · the seal arrives at the top of the card and becomes the crest; the gold frame lines draw in
    .to(seal, { y: -H * .46, z: 48, scale: .6, duration: .8, ease: 'power2.inOut' }, 2)
    .to(q(overlay, '.hl-frame path'), { strokeDashoffset: 0, duration: .9, ease: 'power2.out', stagger: .12 }, 2.1)
  // 10 · blessing and heading rise into place
    .to(q(overlay, '.hl-bless, .hl-head'), { autoAlpha: 1, y: 0, duration: .6, ease: 'power3.out', stagger: .12 }, 2.6)
  // 11 · the names arrive letter by letter, then the word between them
    .fromTo(letters, { autoAlpha: 0, yPercent: 70, rotation: 4 },
      { autoAlpha: 1, yPercent: 0, rotation: 0, transformOrigin: '0% 100%', duration: .7, ease: 'power3.out', stagger: .045 }, 3)
    .to($('.hl-conn'), { autoAlpha: 1, y: 0, duration: .6, ease: 'power3.out' }, 3 + letters.length * .045)
  // 12 · date, time and place, family line
    .to(q(overlay, '.hl-date, .hl-place, .hl-fam'), { autoAlpha: 1, y: 0, duration: .6, ease: 'power3.out', stagger: .08 }, Math.max(3.9, 3.2 + letters.length * .045))
    .call(() => split.forEach(([, restore]) => restore()));
  // 13 · "View the invitation"
  tl.call(() => onReady?.(), null, '+=.15');
  return tl;
}

/** 14 · the guest moves on: the wings slide off screen, the card stays put and the overlay dissolves into the cover */
export function heirloomDepart(overlay, { onDone } = {}) {
  const $ = s => overlay.querySelector(s);
  const W = $('.hl-obj').offsetWidth, H = $('.hl-obj').offsetHeight;
  const tl = gsap.timeline({ onComplete: () => onDone?.() });
  tl.to(overlay.querySelector('.hl-cta'), { autoAlpha: 0, duration: .25 }, 0)
    .to([$('.hl-wl'), $('.hl-vl')], { x: -W * 1.1, autoAlpha: 0, duration: .7, ease: 'power2.inOut' }, 0)
    .to([$('.hl-wr'), $('.hl-vr')], { x: W * 1.1, autoAlpha: 0, duration: .7, ease: 'power2.inOut' }, .04)
    .to($('.hl-cap'), { y: -H * .5, autoAlpha: 0, duration: .7, ease: 'power2.inOut' }, 0)
    .to(overlay, { autoAlpha: 0, duration: .7, ease: 'power2.inOut' }, .2);
  return tl;
}
