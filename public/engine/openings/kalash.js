// NYOTLY Invitation Engine — "Kalash" opening: the guest sets up the purna kalash that every puja begins with.
// Closed: on a saffron silk cloth, a copper kalash stands empty on a heap of rice on a red-draped chowki, between two
// unlit brass diyas, under a string of mango leaves; a small plaque carries the kicker (never a name).
// Tap (or Enter / Space) → a lota pours water into the kalash, mango leaves fan out round its mouth, the coconut in its
// red cloth settles on top, mauli is tied at the neck, a kumkum swastik appears on the belly, the diyas light, petals
// fall, and the kalash lifts away to the invitation. Music starts in the same tap.
// Skip · Escape · reduced motion (the finished kalash is shown, then a fade). Only transform, opacity and clip-path move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/kalash.css';
const LEAVES = [-70, -46, -22, 22, 46, 70, 0];   // the last one stands upright behind the coconut

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music }
 * config.opening: { type: 'kalash', kalash, lip, water, mauli, swastik, leaf, coconut, lota, diya, flame, chowki, cloth, band: '<svg urls>',
 *                   kicker, kickerHi, prompt, label }
 */
export function mountKalash(opts) {
  const { config, music } = opts;
  const o = config.opening || {};

  const soundBtn = h('button', { type: 'button', class: 'kl-ctrl kl-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'kl-ctrl kl-skip' }, 'Skip');
  const img = (cls, src, w, ht, style) => src ? h('img', { class: cls, src, alt: '', width: String(w), height: String(ht), decoding: 'async', style: style || null }) : h('span', { class: cls });

  const leaves = LEAVES.map((a, i) => img('kl-leaf', o.leaf, 60, 210, `--a:${a}deg;--i:${i}`));
  const pot = h('button', { type: 'button', class: 'kl-pot', 'aria-label': o.prompt || 'Set up the kalash' },
    img('kl-l kl-body', o.kalash, 400, 460), img('kl-l kl-water', o.water, 400, 460),
    ...leaves, img('kl-nut', o.coconut, 200, 230),
    img('kl-l kl-lip', o.lip, 400, 460), img('kl-l kl-mauli', o.mauli, 400, 460), img('kl-l kl-swastik', o.swastik, 400, 460));
  const petals = h('span', { class: 'kl-petals', 'aria-hidden': 'true' }, ...Array.from({ length: 11 }, (_, i) => h('i', { style: `--i:${i}` })));

  const overlay = h('div', { class: 'env kl', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a kalash to set up for the puja' },
    h('div', { class: 'kl-band', 'aria-hidden': 'true' }),
    h('div', { class: 'kl-plaque' },
      o.kickerHi ? h('span', { class: 'kl-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'kl-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'kl-stage' },
      img('kl-chowki', o.chowki, 600, 180),
      img('kl-diya kl-diya-l', o.diya, 120, 110), img('kl-diya kl-diya-r', o.diya, 120, 110),
      img('kl-flame kl-flame-l', o.flame, 60, 80), img('kl-flame kl-flame-r', o.flame, 60, 80),
      pot,
      h('span', { class: 'kl-stream', 'aria-hidden': 'true' }), img('kl-lota', o.lota, 160, 150),
      petals),
    h('p', { class: 'kl-prompt' }, h('span', { class: 'kl-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to set up the kalash'),
    h('div', { class: 'kl-ctrls' }, soundBtn, skip));
  if (o.cloth) overlay.style.setProperty('--kl-cloth-img', `url("${o.cloth}")`);
  if (o.band) overlay.style.setProperty('--kl-band', `url("${o.band}")`);

  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  return loadCss(CSS).then(() => new Promise(resolve => {
    document.documentElement.classList.add('env-lock');
    document.body.append(overlay);
    requestAnimationFrame(() => pot.focus({ preventScroll: true, focusVisible: false }));
    let started = false, closed = false;
    const timers = [];
    const set = c => overlay.classList.add('s-' + c);
    const at = (ms, c) => timers.push(setTimeout(() => set(c), ms));
    const finish = fast => {
      if (closed) return; closed = true;
      timers.forEach(clearTimeout);
      set('done'); document.documentElement.classList.remove('env-lock');
      setTimeout(() => { overlay.remove(); resolve(); }, fast ? 250 : 520);
    };
    const open = () => {
      if (started) return; started = true;
      music?.start();                                   // same user gesture
      if (reduce()) { set('set'); at(1600, 'fade'); timers.push(setTimeout(() => finish(false), 2200)); return; }
      set('pour');                                      // the lota tips and water runs into the kalash
      at(1200, 'leaves');                               // mango leaves fan out round the mouth
      at(2050, 'nut');                                  // the coconut settles on top
      at(2650, 'mauli');                                // mauli is tied at the neck
      at(3150, 'swastik');                              // the swastik is drawn on the belly
      at(3600, 'lit');                                  // the diyas are lit, petals fall
      at(4900, 'lift');                                 // the kalash lifts away
      timers.push(setTimeout(() => finish(false), 5550));
    };
    pot.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.kl-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
