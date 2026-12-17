// NYOTLY · Paper Theatre motion layer (GSAP + ScrollTrigger). Loaded only when reduced motion is off.
// Grammar: paper has weight — things unfold, settle and catch the light; nothing bounces or spins.
import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
gsap.registerPlugin(ScrollTrigger);

const ease = 'power3.out';
const desktop = matchMedia('(min-width:1024px)');
const fine = matchMedia('(hover:hover) and (pointer:fine)').matches;

/* Fold 0 · press the seal, it cracks, the flap lifts, the envelope falls away */
export function breakSeal(intro, onDone) {
  const seal = intro.querySelector('.env-seal');
  const tl = gsap.timeline({ onComplete: onDone });
  tl.to(intro.querySelectorAll('.env-hint,.env-skip'), { autoAlpha: 0, duration: .25 })
    .to(seal, { scale: .9, duration: .14, ease: 'power2.in' }, 0)
    .to(seal, { scale: 1.12, autoAlpha: 0, rotation: -8, duration: .45, ease: 'power2.out' }, .14)
    .to(intro.querySelector('.env-flap'), { rotationX: 178, transformPerspective: 900, duration: .7, ease: 'power2.inOut' }, .3)
    .to(intro.querySelector('.env-l'), { xPercent: -100, duration: .7, ease: 'power3.in' }, .75)
    .to(intro.querySelector('.env-r'), { xPercent: 100, duration: .7, ease: 'power3.in' }, .75)
    .to(intro.querySelectorAll('.env-bottom,.env-flap'), { yPercent: 110, duration: .7, ease: 'power3.in' }, .8)
    .to(intro.querySelector('.env-back'), { autoAlpha: 0, duration: .45 }, 1.15);
  return tl;
}

/* the opening fold arrives: words rise, the phone settles on the table */
export function pageIn() {
  gsap.from('.f1 .kicker, .f1 h1 > span, .f1-sub, .f1 .ctas', { y: 26, autoAlpha: 0, duration: .9, stagger: .09, ease });
  gsap.from('.stage-phone', { y: 40, rotation: 4, autoAlpha: 0, duration: 1.1, ease, delay: .2 });
}

export function init({ sealed } = {}) {
  if (!sealed) pageIn();

  // gold foil catching the light on न्योता, once, then on every return to the top
  const foil = document.querySelector('.f1 .nyota');
  if (foil) {
    const shine = () => gsap.fromTo(foil, { '--foil': '100%' }, { '--foil': '0%', duration: 1.6, ease: 'power2.inOut', delay: .6 });
    shine();
    ScrollTrigger.create({ trigger: '.f1', start: 'top top', onEnterBack: shine });
  }

  // each fold unfolds from the crease above it (a small rotateX, scrubbed — paper, not a slideshow)
  gsap.utils.toArray('.fold:not(.f1) .fold-head').forEach(h => {
    gsap.from(h.children, { y: 30, autoAlpha: 0, duration: .9, stagger: .08, ease, scrollTrigger: { trigger: h, start: 'top 86%', once: true } });
  });
  gsap.utils.toArray('.crease').forEach(c => {
    gsap.fromTo(c, { scaleX: .2, autoAlpha: 0 }, { scaleX: 1, autoAlpha: 1, ease: 'none', scrollTrigger: { trigger: c, start: 'top 95%', end: 'top 60%', scrub: .6 } });
  });

  // theatre cards lift onto the stage
  gsap.from('.th-item', { y: 40, autoAlpha: 0, duration: .8, stagger: .07, ease, scrollTrigger: { trigger: '#th-list', start: 'top 85%', once: true } });

  // calendar words turn like pages
  gsap.from('.cal-list li', { rotationX: -70, transformOrigin: '50% 0', transformPerspective: 800, autoAlpha: 0, duration: .8, stagger: .08, ease, scrollTrigger: { trigger: '.cal-list', start: 'top 82%', once: true } });

  // specification: phone first, then the notes are written in from their side
  const spec = { trigger: '.spec', start: 'top 78%', once: true };
  gsap.from('.spec-phone', { y: 50, autoAlpha: 0, duration: 1, ease, scrollTrigger: spec });
  gsap.from('.spec-l li', { x: -24, autoAlpha: 0, duration: .7, stagger: .1, ease, delay: .3, scrollTrigger: spec });
  gsap.from('.spec-r li', { x: 24, autoAlpha: 0, duration: .7, stagger: .1, ease, delay: .3, scrollTrigger: spec });

  // tri-fold: panels unfold in order (sideways on desktop, downwards on phones)
  gsap.matchMedia().add({ wide: '(min-width:760px)', narrow: '(max-width:759.98px)' }, ctx => {
    const wide = ctx.conditions.wide;
    gsap.from('#trifold .panel', {
      [wide ? 'rotationY' : 'rotationX']: wide ? -80 : -60, autoAlpha: 0, transformPerspective: 1200,
      duration: 1, stagger: .22, ease: 'power2.out', scrollTrigger: { trigger: '#trifold', start: 'top 80%', once: true }
    });
    gsap.from('.bubble', { y: 16, autoAlpha: 0, duration: .6, ease: 'back.out(1.6)', delay: 1, scrollTrigger: { trigger: '#trifold', start: 'top 80%', once: true } });
  });

  // closing card: the seal is pressed into place
  gsap.from('.seal-disc', { scale: 1.6, autoAlpha: 0, rotation: 12, duration: .7, ease: 'power3.in', scrollTrigger: { trigger: '.close-card', start: 'top 70%', once: true } });

  // desktop only: the hero phone tilts gently towards the pointer
  if (fine && desktop.matches) {
    const p = document.querySelector('.stage-phone');
    if (p) {
      const rx = gsap.quickTo(p, 'rotationX', { duration: .8, ease: 'power3' });
      const ry = gsap.quickTo(p, 'rotationY', { duration: .8, ease: 'power3' });
      gsap.set(p, { transformPerspective: 1000 });
      const stage = document.querySelector('.f1');
      stage.addEventListener('pointermove', e => {
        const r = stage.getBoundingClientRect();
        ry(((e.clientX - r.left) / r.width - .5) * 10); rx(((e.clientY - r.top) / r.height - .5) * -8);
      });
      stage.addEventListener('pointerleave', () => { rx(0); ry(0); });
    }
  }
}
