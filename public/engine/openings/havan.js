// NYOTLY Invitation Engine — "Havan" opening: the sacred fire kindled for a puja.
// Closed: a dim courtyard before first light, a toran of mango leaves and marigolds across the top, a stepped copper
// havan kund with mango-wood sticks, a brass kalash with leaves and a coconut, a thali of samagri and the ghee pot.
// A plaque carries the kicker (never the name). Tap (or Enter / Space) → a spark leaps from the ghee spoon into the kund,
// the fire kindles and rises in three layers of flame, the courtyard warms in its light, embers lift and smoke curls,
// and the name of the puja appears above the fire; then the scene lifts away to the invitation. Music starts in the same
// tap. Skip · Escape · reduced motion (shown with the fire lit and the name, then a fade). Layers are full-stage pictures
// (scripts/art/havan_kund.py); only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/havan.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, content }
 * config.opening: { type: 'havan', scene, glow, smoke, flameBack, flameMid, flameCore, front: '<svg urls>', kicker, kickerHi, sayKick, prompt, label }
 */
export function mountHavan(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const name = String(opts.names?.[0] || '').trim();
  const line = String(opts.content?.cover?.subtitle || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'hv-ctrl hv-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'hv-ctrl hv-skip' }, 'Skip');
  const layer = (cls, src) => src ? h('img', { class: 'hv-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' }) : h('span', { class: 'hv-l ' + cls });

  const nameEl = h('b', { class: 'hv-name' }), lineEl = h('span', { class: 'hv-line' });
  const say = h('div', { class: 'hv-say', 'aria-hidden': 'true' }, h('span', { class: 'hv-skick', text: o.sayKick || 'You are invited to' }), nameEl, lineEl);
  const embers = h('span', { class: 'hv-embers', 'aria-hidden': 'true' },
    ...Array.from({ length: 14 }, (_, i) => h('i', { style: `--i:${i};--dx:${((i * 37) % 23) - 11}cqw;--x:${42 + ((i * 29) % 17)}%` })));
  const tap = h('button', { type: 'button', class: 'hv-tap', 'aria-label': o.prompt || 'Light the sacred fire' });

  const overlay = h('div', { class: 'env hv', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a sacred fire for a puja' },
    h('div', { class: 'hv-plaque' },
      o.kickerHi ? h('span', { class: 'hv-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'hv-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'hv-stage' },
      layer('hv-scene', o.scene), layer('hv-glow', o.glow), layer('hv-smoke', o.smoke),
      layer('hv-fl hv-fb', o.flameBack), layer('hv-fl hv-fm', o.flameMid), layer('hv-fl hv-fc', o.flameCore),
      layer('hv-front', o.front), embers, h('span', { class: 'hv-spark', 'aria-hidden': 'true' }), say, tap),
    h('p', { class: 'hv-prompt' }, h('span', { class: 'hv-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to light the fire'),
    h('div', { class: 'hv-ctrls' }, soundBtn, skip));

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
      nameEl.style.setProperty('--k', String(Math.min(1, 24 / Math.max(1, [...name].length))));
      if (reduce()) { set('set'); at(2800, 'fade'); timers.push(setTimeout(() => finish(false), 3400)); return; }
      set('spark');                                     // a spark leaps from the ghee spoon into the kund
      at(650, 'kindle');                                // the fire catches
      at(950, 'blaze');                                 // and rises; the courtyard warms
      at(1300, 'embers');                               // embers lift, smoke curls
      at(2000, 'name');                                 // the puja's name appears above the fire
      at(6000, 'lift');
      timers.push(setTimeout(() => finish(false), 6600));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.hv-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
