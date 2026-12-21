// NYOTLY Invitation Engine — "Jhoola" opening: the flower swing of a Godh Bharai, dressed for the mother-to-be.
// Closed: in a rose courtyard, under a cream arched niche with a cusped edge, a wooden swing hangs on bare ropes, a pink
// cushion on it, a painted rattle below, a rangoli and two diyas on the floor. A plaque carries the kicker (never the
// name). Tap (or Enter / Space) → strings of marigold, rose and jasmine run down both ropes, a swag of flowers appears
// across the top, the mother-to-be's name appears on the cushion, the swing sways, petals fall, and the courtyard lifts
// away to the invitation. Music starts in the same tap. Skip · Escape · reduced motion (shown dressed, then a fade).
// Geometry matches scripts/art/jhoola_swing.py (stage 400 x 600). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/jhoola.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names }
 * config.opening: { type: 'jhoola', wall, swing, garland, swag: '<svg urls>', kicker, kickerHi, prompt, label }
 */
export function mountJhoola(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const name = String(opts.names?.[0] || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'jh-ctrl jh-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'jh-ctrl jh-skip' }, 'Skip');
  const img = (cls, src, w, ht) => src ? h('img', { class: cls, src, alt: '', width: String(w), height: String(ht), decoding: 'async' }) : h('span', { class: cls });

  const nameEl = h('b', { class: 'jh-name' });
  const tap = h('button', { type: 'button', class: 'jh-tap', 'aria-label': o.prompt || 'Dress the swing' });
  const shower = h('span', { class: 'jh-shower', 'aria-hidden': 'true' },
    ...Array.from({ length: 18 }, (_, i) => h('i', { class: ['jh-mari', 'jh-rose', 'jh-jas'][i % 3], style: `--i:${i}` })));

  const overlay = h('div', { class: 'env jh', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: the flower swing' },
    h('div', { class: 'jh-plaque' },
      o.kickerHi ? h('span', { class: 'jh-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'jh-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'jh-stage' },
      img('jh-wall', o.wall, 400, 600),
      h('div', { class: 'jh-swing' }, img('jh-frame', o.swing, 400, 600), img('jh-garland jh-gl', o.garland, 24, 404), img('jh-garland jh-gr', o.garland, 24, 404), nameEl),
      img('jh-swag', o.swag, 400, 70), shower, tap),
    h('p', { class: 'jh-prompt' }, h('span', { class: 'jh-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to dress the swing'),
    h('div', { class: 'jh-ctrls' }, soundBtn, skip));

  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  return loadCss(CSS).then(() => new Promise(resolve => {
    document.documentElement.classList.add('env-lock');
    document.body.append(overlay);
    requestAnimationFrame(() => tap.focus({ preventScroll: true, focusVisible: false }));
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
      nameEl.textContent = name;                        // the name exists only once the guest taps
      nameEl.style.setProperty('--k', String(Math.min(1, 9 / Math.max(1, [...name].length))));
      if (reduce()) { set('set'); at(2400, 'fade'); timers.push(setTimeout(() => finish(false), 3000)); return; }
      set('bloom');                                     // flowers run down the ropes
      at(1300, 'name');                                 // her name on the cushion
      at(1600, 'sway');                                 // the swing sways
      at(1900, 'shower');                               // petals
      at(4300, 'lift');
      timers.push(setTimeout(() => finish(false), 4900));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.jh-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
