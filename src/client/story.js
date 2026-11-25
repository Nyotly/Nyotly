// NYOTLY story engine — scroll-driven scenes for invitation templates with layout: 'story'.
// Theme-independent: templates choose presets in config; this file animates them.
// Loaded lazily after the invitation renders; never loaded for reduced-motion visitors.
import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
gsap.registerPlugin(ScrollTrigger);

const depthLayers = scene => [...scene.querySelectorAll('.scene-art .layer')].map(l => ({ el: l, d: Number(l.dataset.depth) || 0 }));
const ease = 'power3.out';

const PRESETS = {
  // Hero: pinned; camera flies into the focal point, ending in a soft glow (match-cut to the next section).
  'zoom-into'(scene, sc) {
    const max = Math.max(1, ...depthLayers(scene).map(l => l.d));
    const tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: scene, start: 'top top', end: '+=130%', scrub: .6, pin: true, anticipatePin: 1 } });
    depthLayers(scene).forEach(({ el, d }) => tl.to(el, { scale: 1 + Math.pow(d / max, 1.6) * (sc.zoom || 2.4), transformOrigin: sc.focus || '50% 62%' }, 0));
    tl.to(scene.querySelectorAll('.scene-content > *'), { opacity: 0, y: -60, duration: .35 }, 0);
    tl.to(scene.querySelectorAll('.layer.overlay'), { opacity: 0, y: -40, duration: .3 }, 0);
    const glow = scene.querySelector('.scene-glow'); if (glow) tl.fromTo(glow, { opacity: 0 }, { opacity: 1, duration: .5 }, .45);
  },
  // Banner: art pushes forward as you scroll past it (foreground grows and parts).
  'push-through'(scene) {
    const ls = depthLayers(scene), max = Math.max(1, ...ls.map(l => l.d));
    const tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: scene.querySelector('.scene-art'), start: 'top 75%', end: 'bottom top', scrub: .6 } });
    ls.forEach(({ el, d }) => tl.fromTo(el, { scale: 1 }, { scale: 1 + (d / max) * .7, transformOrigin: '50% 70%' }, 0));
  },
  // Rise: art rises from below as it enters, then sinks into a glow as it leaves.
  rise(scene) {
    const art = scene.querySelector('.scene-art');
    gsap.fromTo(art.querySelectorAll('.layer'), { yPercent: 35, scale: .92 }, { yPercent: 0, scale: 1, ease: 'none', scrollTrigger: { trigger: art, start: 'top bottom', end: 'center center', scrub: .6 } });
  },
  // Frame: side artwork slides in from the edges around the content.
  'frame-in'(scene) {
    scene.querySelectorAll('.layer').forEach(el => gsap.fromTo(el, { xPercent: el.classList.contains('side-r') ? 60 : -60, opacity: 0 },
      { xPercent: 0, opacity: 1, ease: 'none', scrollTrigger: { trigger: scene, start: 'top 85%', end: 'top 25%', scrub: .6 } }));
  },
  // Settle: slow camera pull-back on the final scene.
  settle(scene) {
    gsap.fromTo(scene.querySelectorAll('.layer'), { scale: 1.18 }, { scale: 1, ease: 'none', transformOrigin: '50% 60%', scrollTrigger: { trigger: scene, start: 'top bottom', end: 'bottom bottom', scrub: .8 } });
  },
  static() {}
};

function splitLetters(el) {
  if (!el || el.dataset.split) return [];
  el.dataset.split = '1';
  const out = [];
  el.querySelectorAll(':scope > span').forEach(part => {
    const t = part.textContent; part.textContent = ''; part.setAttribute('aria-label', t);
    for (const ch of t) { const s = document.createElement('span'); s.className = 'ch'; s.setAttribute('aria-hidden', 'true'); s.textContent = ch === ' ' ? ' ' : ch; part.append(s); out.push(s); }
  });
  return out;
}
const reveal = (targets, vars, trigger, start = 'top 82%') => targets.length && gsap.from(targets, { ...vars, ease, scrollTrigger: { trigger, start, once: true } });

export function playStory(root, config) {
  root.querySelectorAll('.sec').forEach(s => s.classList.add('in'));   // GSAP owns entrances in story layout

  // Names: letters rise in after the opening completes
  const chars = splitLetters(root.querySelector('.cover-names'));
  gsap.set(chars, { opacity: 0, yPercent: 60 });
  gsap.set(root.querySelectorAll('.sec-cover .cover-content > :not(.cover-names)'), { opacity: 0, y: 16 });
  const intro = () => {
    gsap.to(chars, { opacity: 1, yPercent: 0, duration: .9, ease, stagger: .045, delay: .15 });
    gsap.to(root.querySelectorAll('.sec-cover .cover-content > :not(.cover-names)'), { opacity: 1, y: 0, duration: .8, ease, stagger: .08, delay: .6 });
  };
  document.querySelector('.env') ? document.addEventListener('nyotly:opened', intro, { once: true }) : intro();

  // Scenes
  (config.scenes || []).forEach(sc => { const el = root.querySelector(`.scene-${sc.id}`); if (el) (PRESETS[sc.preset] || PRESETS.static)(el, sc); });

  // Section entrances
  reveal([root.querySelector('.invite-card')].filter(Boolean), { scale: .9, opacity: 0, duration: 1.1 }, root.querySelector('.sec-invite'), 'top 75%');
  root.querySelectorAll('.invite-in > *').length && reveal([...root.querySelectorAll('.invite-in > *')], { y: 20, opacity: 0, duration: .8, stagger: .12 }, root.querySelector('.sec-invite'), 'top 60%');
  root.querySelectorAll('.ev').length && reveal([...root.querySelectorAll('.ev')], { y: 50, opacity: 0, rotationX: 20, transformPerspective: 800, duration: .9, stagger: .12 }, root.querySelector('.sec-events'));
  root.querySelectorAll('.cp-person').forEach((p, i) => reveal([p], { x: i ? 60 : -60, opacity: 0, duration: 1 }, p));
  root.querySelectorAll('.cp-story .line').length && reveal([...root.querySelectorAll('.cp-story .line')], { y: 18, opacity: 0, duration: .8, stagger: .15 }, root.querySelector('.cp-story'));
  const arc = root.querySelector('.arc-stage');
  if (arc) gsap.from(arc.querySelectorAll('.arc-photo'), { left: '50%', top: '70%', rotation: 0, scale: .3, opacity: 0, duration: 1.2, ease: 'back.out(1.4)', stagger: .08, scrollTrigger: { trigger: arc, start: 'top 70%', once: true } });
  const feat = root.querySelector('.arc-feature img');
  if (feat) gsap.fromTo(feat, { clipPath: 'inset(18% 22% 18% 22% round 24px)', scale: 1.12 }, { clipPath: 'inset(0% 0% 0% 0% round 0px)', scale: 1, ease: 'none', scrollTrigger: { trigger: feat, start: 'top 90%', end: 'center 45%', scrub: .6 } });
  root.querySelectorAll('.info-item').length && reveal([...root.querySelectorAll('.info-item')], { y: 30, opacity: 0, duration: .7, stagger: .1 }, root.querySelector('.sec-info'));
  root.querySelectorAll('.cd-cell').length && reveal([...root.querySelectorAll('.cd-cell')], { y: 24, opacity: 0, duration: .7, stagger: .1 }, root.querySelector('.sec-countdown'));
  root.querySelectorAll('.sec .sec-head').forEach(hd => reveal([hd], { y: 26, opacity: 0, duration: .9 }, hd, 'top 88%'));

  // Images that load later change heights — keep scroll positions correct
  root.querySelectorAll('img').forEach(i => { if (!i.complete) i.addEventListener('load', () => ScrollTrigger.refresh(), { once: true }); });
  addEventListener('load', () => ScrollTrigger.refresh());
}
