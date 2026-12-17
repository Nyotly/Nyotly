// NYOTLY Invitation Engine — "Gatefold" opening: an arched card whose two carved doors swing open (reusable by any template).
// Closed: two artwork doors (left / right) meet over the card's inside panel, held by a wax seal; optional decor
// (elephants, corners) stands around the card. Tap the seal → it presses and cracks in two, the doors swing open on
// their outer hinges, warm light spills from the card, real petal sprites drift down, and the scene dissolves forward
// into the invitation. Music starts in the same tap. Skip · Escape · reduced motion (opens at once). Names are never shown.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

function petals(srcs, count = 18) {
  if (!srcs?.length) return;
  const layer = h('div', { class: 'gf-petals', 'aria-hidden': 'true' });
  const r = (a, b) => a + Math.random() * (b - a);
  for (let i = 0; i < count; i++) {
    const p = h('img', { class: 'gf-petal', src: srcs[i % srcs.length], alt: '', decoding: 'async' });
    p.style.cssText = `--x:${r(-4, 98)}vw;--dx:${r(-20, 20)}vw;--s:${r(.5, 1)};--r0:${r(0, 360)}deg;--r1:${r(200, 640)}deg;--d:${r(3.8, 6.6)}s;--delay:${r(0, 1.4)}s`;
    layer.append(p);
  }
  document.body.append(layer);
  setTimeout(() => layer.remove(), 9000);
}

/**
 * config.opening: { type: 'gatefold', inside, left, right, seal, ratio ('w/h' of the closed card), petals: [urls],
 *                   decor: [{ src, cls }], prompt }
 */
export function mountGatefold(opts) {
  const { config, music, motion } = opts;   // motion(): the GSAP module once loaded, else null (CSS version runs)
  const o = config.opening;
  const img = (src, cls = '') => h('img', { class: cls, src, alt: '', decoding: 'async', fetchpriority: 'high', draggable: 'false' });
  const seal = h('button', { type: 'button', class: 'gf-seal', 'aria-label': 'Break the seal to open the invitation' },
    h('span', { class: 'gf-halo', 'aria-hidden': 'true' }), h('span', { class: 'gf-whole' }, img(o.seal)),
    h('span', { class: 'gf-half gf-half-l', 'aria-hidden': 'true' }, img(o.seal)), h('span', { class: 'gf-half gf-half-r', 'aria-hidden': 'true' }, img(o.seal)));
  const soundBtn = h('button', { type: 'button', class: 'gf-ctrl gf-sound', 'aria-pressed': String(!!music?.wanted), 'aria-label': 'Music' }, music?.wanted ? '♪' : '♪̸');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'gf-ctrl gf-skip' }, 'Skip');
  const card = h('div', { class: 'gf-card', style: `--ar:${o.ratio || '3/5'}` },
    h('div', { class: 'gf-inside' }, img(o.inside), h('i', { class: 'gf-light', 'aria-hidden': 'true' })),
    h('div', { class: 'gf-door gf-l' }, img(o.left)), h('div', { class: 'gf-door gf-r' }, img(o.right)),
    seal);
  const overlay = h('div', { class: 'env gf', role: 'dialog', 'aria-modal': 'true', 'aria-label': 'Invitation card', 'data-stage': 'idle' },
    h('div', { class: 'gf-bg', 'aria-hidden': 'true' }),
    h('div', { class: 'gf-decor', 'aria-hidden': 'true' }, (o.decor || []).map(d => img(d.src, d.cls))),
    card,
    h('p', { class: 'gf-prompt' }, o.prompt || 'Tap the seal to open'),
    h('div', { class: 'gf-flash', 'aria-hidden': 'true' }),
    h('div', { class: 'gf-ctrls' }, soundBtn, skip));
  document.documentElement.classList.add('env-lock');
  document.body.append(overlay);
  requestAnimationFrame(() => seal.focus({ preventScroll: true, focusVisible: false }));
  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪' : '♪̸'; });

  return new Promise(resolve => {
    let started = false;
    const set = s => overlay.classList.add('s-' + s);
    const at = (ms, fn) => setTimeout(fn, ms);
    let tl = null, closed = false;
    const finish = fast => {
      if (closed) return; closed = true;
      tl?.kill();
      set('done'); document.documentElement.classList.remove('env-lock'); at(fast ? 250 : (tl ? 0 : 1100), () => { overlay.remove(); resolve(); });
    };
    const open = () => {
      if (started) return; started = true;
      music?.start();                                   // same user gesture
      if (reduce()) return finish(true);
      const m = motion?.();
      if (m?.gatefoldRitual) { tl = m.gatefoldRitual(overlay, { onPetals: () => petals(o.petals), onDone: () => finish(false) }); return; }
      set('press');                                     // 1 · seal pressed, prompt and controls fade
      at(380, () => set('crack'));                      // 2 · seal cracks in two, light escapes through the seam
      at(900, () => set('open'));                       // 3 · the doors swing open on their outer hinges; decor steps aside
      at(1900, () => set('light'));                     // 4 · warm light fills the card
      at(2100, () => petals(o.petals));                 // 5 · petals drift down
      at(2900, () => finish(false));                    // 6 · dissolve forward into the invitation
    };
    seal.addEventListener('click', open);
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.gf-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  });
}
