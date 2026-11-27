// NYOTLY Invitation Engine — "Flaps" opening: a realistic, layered, interactive envelope (reusable by any template).
// The screen is a closed envelope: four artwork flaps (each with a front and a back face) meet under a wax seal.
// Tap the seal → it presses in, light travels across the embossed flowers, the top flap folds back carrying the seal,
// light and rays pour out of the opening, then the side flaps unfold one after the other and the bottom flap drops, warm light pours out of the envelope,
// petals and light particles drift down, and the scene dissolves forward into the invitation. Music starts in the same tap.
// Skip · Escape · reduced motion (opens at once) · names are never shown here (config.opening.showNames to opt in).
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const PETAL = '<svg viewBox="0 0 40 60" aria-hidden="true"><defs><radialGradient id="pg" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="var(--c1,#F6D3D3)"/><stop offset="1" stop-color="var(--c2,#E2A3A8)"/></radialGradient></defs><path d="M20 2C34 14 38 36 20 58 2 36 6 14 20 2z" fill="url(#pg)"/><path d="M20 8C21 24 21 40 20 54" stroke="rgba(160,90,90,.25)" stroke-width="1" fill="none"/></svg>';

/** Petals and light motes that drift over the revealed invitation, then clean themselves up. */
function petals(count = 26) {
  const layer = h('div', { class: 'fp-petals', 'aria-hidden': 'true' });
  for (let i = 0; i < count; i++) {
    const p = document.createElement('i'); const mote = i % 3 === 2;
    p.className = mote ? 'fp-mote' : 'fp-petal';
    if (!mote) { p.innerHTML = PETAL; if (i % 4 === 0) { p.style.setProperty('--c1', '#FFF6E6'); p.style.setProperty('--c2', '#EAD7B2'); } }
    const r = (a, b) => a + Math.random() * (b - a);
    p.style.cssText += `;--x:${r(-5, 100)}vw;--dx:${r(-18, 18)}vw;--s:${r(.55, 1.1)};--r0:${r(0, 360)}deg;--r1:${r(180, 720)}deg;--d:${r(3.6, 6.4)}s;--delay:${r(0, 1.6)}s`;
    layer.append(p);
  }
  document.body.append(layer);
  setTimeout(() => layer.remove(), 9000);
}

/**
 * config.opening: { type: 'flaps', base, top, bottom, left, right, seal: urls, prompt, showNames? }
 */
export function mountFlaps(opts) {
  const { config, music } = opts;
  const o = config.opening;
  const img = (src, cls) => h('img', { class: cls, src, alt: '', decoding: 'async', fetchpriority: 'high', draggable: 'false' });
  const flap = (side, src) => h('div', { class: `fp-flap fp-${side}` }, h('div', { class: 'fp-face fp-front' }, img(src, ''), img(src, 'fp-glint')), h('div', { class: 'fp-face fp-back' }, img(src, '')), h('i', { class: 'fp-sheen' }));
  const sealHalves = h('span', { class: 'fp-halves', 'aria-hidden': 'true' }, h('span', { class: 'fp-half fp-half-l' }, img(o.seal, '')), h('span', { class: 'fp-half fp-half-r' }, img(o.seal, '')));
  const seal = h('button', { type: 'button', class: 'fp-seal', 'aria-label': 'Break the seal to open the invitation' },
    h('span', { class: 'fp-halo', 'aria-hidden': 'true' }), h('span', { class: 'fp-glow', 'aria-hidden': 'true' }), h('span', { class: 'fp-whole' }, img(o.seal, '')), sealHalves);
  const soundBtn = h('button', { type: 'button', class: 'fp-ctrl fp-sound', 'aria-pressed': String(!!music?.wanted), 'aria-label': 'Music' }, music?.wanted ? '♪' : '♪̸');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'fp-ctrl fp-skip' }, 'Skip');
  const names = opts.names.filter(Boolean);
  const stage = h('div', { class: 'fp-stage' },
    h('div', { class: 'fp-base', style: `background-image:url(${o.base})` }),
    h('div', { class: 'fp-inside', 'aria-hidden': 'true' }, h('i', { class: 'fp-rays' })),
    flap('bottom', o.bottom), flap('left', o.left), flap('right', o.right), flap('top', o.top),
    h('div', { class: 'fp-vignette', 'aria-hidden': 'true' }), h('i', { class: 'fp-idle-sheen', 'aria-hidden': 'true' }));
  const overlay = h('div', { class: 'env fp', role: 'dialog', 'aria-modal': 'true', 'aria-label': 'Invitation envelope', 'data-stage': 'idle' },
    stage,
    o.showNames && names.length ? h('p', { class: 'fp-over' }, h('span', { text: o.kicker || 'You are invited' }), h('b', { text: names.join(' & ') })) : null,
    seal,
    h('p', { class: 'fp-prompt' }, o.prompt || 'Tap the seal to open'),
    h('div', { class: 'fp-flash', 'aria-hidden': 'true' }),
    h('div', { class: 'fp-ctrls' }, soundBtn, skip));
  document.documentElement.classList.add('env-lock');
  document.body.append(overlay);
  requestAnimationFrame(() => seal.focus({ preventScroll: true, focusVisible: false }));
  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪' : '♪̸'; });

  return new Promise(resolve => {
    let started = false;
    const set = s => overlay.classList.add('s-' + s);
    const at = (ms, fn) => setTimeout(fn, ms);
    const finish = fast => { set('done'); document.documentElement.classList.remove('env-lock'); at(fast ? 250 : 1100, () => { overlay.remove(); resolve(); }); };
    const open = () => {
      if (started) return; started = true;
      music?.start();                                   // same user gesture
      if (reduce()) return finish(true);
      set('press');                                     // 1 · the seal is pressed
      at(220, () => set('glint'));                      // 2 · light travels over the embossing, flower by flower; glow wakes beneath the seal
      at(1900, () => set('top'));                       // 3 · the top flap folds back slowly, carrying the seal with it
      at(2500, () => set('burst'));                     // 4 · light and rays pour out of the opening, sparkles
      at(3700, () => set('left'));                      // 5 · side flaps unfold, one after the other
      at(3850, () => set('right'));
      at(4100, () => set('bottom'));                    // 6 · bottom flap drops
      at(4250, () => set('light'));                     // 7 · warm light fills the envelope
      at(4400, () => petals());                         // 8 · petals and light motes
      at(4900, () => finish(false));                    // 9 · dissolve forward into the invitation
    };
    seal.addEventListener('click', open);
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.fp-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  });
}
