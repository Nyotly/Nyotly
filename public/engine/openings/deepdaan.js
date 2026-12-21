// NYOTLY Invitation Engine — "Deepdaan" opening: leaf-cup diyas floated on the river at dusk.
// Closed: dusk over a wide river, the far bank of ghats and temples on the horizon with its aarti lamps, the saffron
// glow lying on the water, and on the near step a single leaf cup (dona) with marigolds and an unlit diya. A plaque
// carries the kicker (never the name). Tap (or Enter / Space) → the diya lights and the dona floats out on the river,
// six more lit donas follow it from the steps and drift away at different speeds, each with its light on the water, the
// name of the puja appears in the sky in gold, and the river lifts away to the invitation. Music starts in the same tap.
// Skip · Escape · reduced motion (shown with every dona already afloat, then a fade).
// Geometry matches scripts/art/deepdaan_ghat.py (stage 400 x 600). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/deepdaan.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

// each dona: start (left, top of its 60 x 40 box on the stage), how far it drifts (stage units), its final scale, its delay
const BOATS = [[170, 478, 62, -186, .42, 0], [60, 560, 40, -250, .5, 700], [300, 560, -40, -230, .46, 900],
  [120, 600, -30, -230, .62, 1150], [250, 600, 40, -200, .7, 1350], [10, 600, 70, -180, .78, 1550], [330, 600, -10, -160, .85, 1700]];

/**
 * opts: { config, music, names }
 * config.opening: { type: 'deepdaan', scene, bank, steps, boat, flame: '<svg urls>', kicker, kickerHi, prompt, label }
 */
export function mountDeepdaan(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const name = String(opts.names?.[0] || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'dd-ctrl dd-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'dd-ctrl dd-skip' }, 'Skip');
  const img = (cls, src, w, ht) => src ? h('img', { class: cls, src, alt: '', width: String(w), height: String(ht), decoding: 'async' }) : h('span', { class: cls });

  const boats = BOATS.map(([x, y, dx, dy, s, d], i) => h('span', {
    class: 'dd-boat' + (i ? ' dd-more' : ' dd-first'),
    style: `left:${(x / 4).toFixed(2)}%;top:${(y / 6).toFixed(3)}%;--dx:${dx / 4};--dy:${dy / 4};--s:${s};--d:${d}ms;--dur:${(3.4 + i * .15).toFixed(2)}s`
  }, h('span', { class: 'dd-ref' }), img('dd-dona', o.boat, 60, 40), img('dd-flame', o.flame, 40, 40)));
  const nameEl = h('b', { class: 'dd-name' });
  const tap = h('button', { type: 'button', class: 'dd-tap', 'aria-label': o.prompt || 'Light the diya' });

  const overlay = h('div', { class: 'env dd', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: diyas floated on the river' },
    h('div', { class: 'dd-plaque' },
      o.kickerHi ? h('span', { class: 'dd-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'dd-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'dd-stage' },
      img('dd-scene', o.scene, 400, 600), img('dd-bank', o.bank, 400, 70), img('dd-steps', o.steps, 400, 110), ...boats, nameEl, tap),
    h('p', { class: 'dd-prompt' }, h('span', { class: 'dd-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to light the diya'),
    h('div', { class: 'dd-ctrls' }, soundBtn, skip));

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
      if (reduce()) { set('set'); at(2600, 'fade'); timers.push(setTimeout(() => finish(false), 3200)); return; }
      set('lit');                                       // the first diya lights
      at(500, 'float');                                 // and the donas go out on the river
      at(2900, 'name');                                 // the puja's name in the sky
      at(5600, 'lift');
      timers.push(setTimeout(() => finish(false), 6200));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.dd-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
