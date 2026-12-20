// NYOTLY Invitation Engine — "Ubaal" opening: the first milk boiled over in a new kitchen (doodh ubalna, a housewarming
// ritual for plenty in the home).
// Closed: a brass pot of milk on an unlit stove against a tiled kitchen wall, a toran above, a small plaque with the
// kicker (never the names). Tap (or Enter / Space) → the burner lights, steam begins, the milk rises over the rim as a
// cloud of foam and runs down the pot, then the kitchen lifts away and the invitation is underneath. Music starts in the
// same tap. Skip · Escape · reduced motion (the milk is shown boiled over, then a fade). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/ubaal.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(s => s.href && s.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music }
 * config.opening: { type: 'ubaal', back, milk, foam, front, spill, stove, flame, tile, toran: '<svg urls>', kicker, kickerHi, prompt, label }
 */
export function mountUbaal(opts) {
  const { config, music } = opts;
  const o = config.opening || {};

  const soundBtn = h('button', { type: 'button', class: 'ub-ctrl ub-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'ub-ctrl ub-skip' }, 'Skip');
  const img = (cls, src, w, ht) => src ? h('img', { class: cls, src, alt: '', width: String(w), height: String(ht), decoding: 'async' }) : h('span', { class: cls });

  const pot = h('button', { type: 'button', class: 'ub-pot', 'aria-label': o.prompt || 'Light the stove' },
    img('ub-stove', o.stove, 400, 120),
    img('ub-flame', o.flame, 400, 80),
    h('span', { class: 'ub-glow', 'aria-hidden': 'true' }),
    img('ub-back', o.back, 400, 300),
    img('ub-milk', o.milk, 400, 300),
    img('ub-foam', o.foam, 400, 300),
    img('ub-front', o.front, 400, 300),
    h('span', { class: 'ub-spillwrap', 'aria-hidden': 'true' }, img('ub-spill', o.spill, 400, 300)),
    h('span', { class: 'ub-steam', 'aria-hidden': 'true' }, h('i'), h('i'), h('i')));

  const overlay = h('div', { class: 'env ub', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: the first milk in our new kitchen' },
    h('div', { class: 'ub-wall', 'aria-hidden': 'true' }),
    h('div', { class: 'ub-toran', 'aria-hidden': 'true' }),
    h('div', { class: 'ub-plaque' },
      o.kickerHi ? h('span', { class: 'ub-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'ub-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'ub-stage' }, pot, h('div', { class: 'ub-slab', 'aria-hidden': 'true' })),
    h('p', { class: 'ub-prompt' }, h('span', { class: 'ub-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to light the stove'),
    h('div', { class: 'ub-ctrls' }, soundBtn, skip));
  if (o.tile) overlay.style.setProperty('--ub-tile', `url("${o.tile}")`);
  if (o.toran) overlay.style.setProperty('--ub-toran-img', `url("${o.toran}")`);

  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  return loadCss(CSS).then(() => new Promise(resolve => {
    document.documentElement.classList.add('env-lock');
    document.body.append(overlay);
    requestAnimationFrame(() => pot.focus({ preventScroll: true, focusVisible: false }));
    let started = false, closed = false;
    const timers = [];
    const set = s => overlay.classList.add('s-' + s);
    const finish = fast => {
      if (closed) return; closed = true;
      timers.forEach(clearTimeout);
      set('done'); document.documentElement.classList.remove('env-lock');
      setTimeout(() => { overlay.remove(); resolve(); }, fast ? 250 : 520);
    };
    const open = () => {
      if (started) return; started = true;
      music?.start();                                    // same user gesture
      if (reduce()) { set('boiled'); timers.push(setTimeout(() => set('fade'), 900)); timers.push(setTimeout(() => finish(false), 1500)); return; }
      set('light');                                      // the burner catches
      timers.push(setTimeout(() => set('steam'), 500));  // the milk warms
      timers.push(setTimeout(() => set('rise'), 1200));  // and rises over the rim
      timers.push(setTimeout(() => set('spill'), 1750)); // and runs down the pot: plenty
      timers.push(setTimeout(() => set('lift'), 3300));  // the kitchen lifts away
      timers.push(setTimeout(() => finish(false), 3950));
    };
    pot.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.ub-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
