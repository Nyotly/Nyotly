// NYOTLY Invitation Engine — "Tulsi" opening: a puja invitation told at the tulsi in the courtyard at sunrise.
// Closed: the courtyard before dawn, stars still out, the painted tulsi vrindavan with its plant and an unlit diya on the
// step, a hand with bangles holding a copper lota above it. A plaque carries the kicker (never the name). Tap (or Enter /
// Space) → the lota tips and water pours onto the tulsi, the plant lifts, the sun rises over the wall and the sky warms,
// the diya lights, and the plaque on the vrindavan shows the name of the puja; then the courtyard lifts away to the
// invitation. Music starts in the same tap. Skip · Escape · reduced motion (shown at sunrise with the plaque filled,
// then a fade). Every layer is a full-stage picture drawn in its final place (scripts/art/tulsi_vrindavan.py); the
// closed places are transforms. Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/tulsi.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, content }
 * config.opening: { type: 'tulsi', skyCool, skyWarm, sun, courtyard, plant, flame, arm, lota, fingers: '<svg url>', kicker, kickerHi, sayKick, prompt, label }
 */
export function mountTulsi(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const name = String(opts.names?.[0] || '').trim();
  const line = String(opts.content?.cover?.subtitle || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'tl-ctrl tl-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'tl-ctrl tl-skip' }, 'Skip');
  const layer = (cls, src) => src ? h('img', { class: 'tl-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' }) : h('span', { class: 'tl-l ' + cls });

  const nameEl = h('b', { class: 'tl-name' }), lineEl = h('span', { class: 'tl-line' });
  const plaque = h('div', { class: 'tl-plq', 'aria-hidden': 'true' }, h('span', { class: 'tl-say', text: o.sayKick || 'You are invited to' }), nameEl, lineEl);
  const water = h('div', { class: 'tl-water', 'aria-hidden': 'true' }, ...[0, 130, 260, 390, 520, 650].map(d => h('i', { style: `--dl:${d}ms` })));
  const tap = h('button', { type: 'button', class: 'tl-tap', 'aria-label': o.prompt || 'Offer water to the tulsi' });

  const overlay = h('div', { class: 'env tl', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a puja at the tulsi at sunrise' },
    h('div', { class: 'tl-plaque' },
      o.kickerHi ? h('span', { class: 'tl-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'tl-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'tl-stage' },
      layer('tl-cool', o.skyCool), layer('tl-warm', o.skyWarm), layer('tl-sun', o.sun), layer('tl-yard', o.courtyard),
      layer('tl-plant', o.plant), layer('tl-flame', o.flame), plaque, layer('tl-arm', o.arm), water, layer('tl-lota', o.lota), layer('tl-fing', o.fingers), tap),
    h('p', { class: 'tl-prompt' }, h('span', { class: 'tl-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to offer water'),
    h('div', { class: 'tl-ctrls' }, soundBtn, skip));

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
      nameEl.textContent = name; lineEl.textContent = line;   // the name exists only once the guest taps
      nameEl.style.setProperty('--k', String(Math.min(1, 16 / Math.max(1, [...name].length))));
      if (reduce()) { set('set'); at(2800, 'fade'); timers.push(setTimeout(() => finish(false), 3400)); return; }
      set('pour');                                      // the lota tips
      at(700, 'water');                                 // water falls onto the tulsi and the plant lifts
      at(1300, 'sun');                                  // the sun rises over the wall and the sky warms
      at(3100, 'diya');                                 // the diya on the step lights
      at(3500, 'name');                                 // the plaque shows the puja
      at(6600, 'lift');
      timers.push(setTimeout(() => finish(false), 7200));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.tl-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
