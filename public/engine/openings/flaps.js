// NYOTLY Invitation Engine — "Flaps" opening (reusable by any template with four flap images + a seal).
// The whole screen is a closed envelope: four layered artwork flaps meet under a wax seal. Tapping the seal
// presses it, light escapes through the seams, and the flaps fold away (top up, bottom down, sides out) to
// reveal the invitation underneath. Music starts inside that same gesture. Skip · Escape · reduced motion supported.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

/**
 * config.opening: { type: 'flaps', base: url, top, bottom, left, right: urls, seal: url, kicker, prompt }
 */
export function mountFlaps(opts) {
  const { config, music } = opts;
  const o = config.opening;
  const img = (src, cls) => h('img', { class: cls, src, alt: '', decoding: 'async', fetchpriority: 'high', draggable: 'false' });
  const seal = h('button', { type: 'button', class: 'fp-seal', 'aria-label': 'Break the seal to open the invitation' }, img(o.seal, ''));
  const soundBtn = h('button', { type: 'button', class: 'env-ctrl env-sound', 'aria-pressed': String(!!music?.wanted) }, music?.enabled ? (music.wanted ? '♪ Music on' : '♪ Music off') : '');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'env-ctrl env-skip' }, 'Skip');
  const names = opts.names.filter(Boolean);
  const overlay = h('div', { class: 'env fp', role: 'dialog', 'aria-modal': 'true', 'aria-label': 'Invitation envelope', 'data-stage': 'idle' },
    h('div', { class: 'fp-base', style: `background-image:url(${o.base})` }),
    h('div', { class: 'fp-light', 'aria-hidden': 'true' }),
    h('div', { class: 'fp-flap fp-left' }, img(o.left, '')), h('div', { class: 'fp-flap fp-right' }, img(o.right, '')),
    h('div', { class: 'fp-flap fp-bottom' }, img(o.bottom, '')), h('div', { class: 'fp-flap fp-top' }, img(o.top, '')),
    h('p', { class: 'fp-over' }, h('span', { text: o.kicker || 'You are invited' }), h('b', { text: names.join(' & ') })),
    seal,
    h('p', { class: 'fp-prompt' }, h('span', { class: 'env-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap the seal to open'),
    h('div', { class: 'env-ctrls' }, soundBtn, skip));
  document.documentElement.classList.add('env-lock');
  document.body.append(overlay);
  requestAnimationFrame(() => seal.focus({ preventScroll: true }));
  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  return new Promise(resolve => {
    let started = false;
    const set = s => { overlay.dataset.stage = s; overlay.classList.add('s-' + s); };
    const finish = fast => { set('done'); document.documentElement.classList.remove('env-lock'); setTimeout(() => { overlay.remove(); resolve(); }, fast ? 250 : 800); };
    const open = () => {
      if (started) return; started = true;
      music?.start();                                   // same user gesture
      if (reduce()) return finish(true);
      set('press');                                     // seal presses in
      setTimeout(() => set('glow'), 380);               // light escapes through the seams
      setTimeout(() => set('open'), 900);               // flaps fold away
      setTimeout(() => finish(false), 2300);
    };
    seal.addEventListener('click', open);
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.env-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  });
}
