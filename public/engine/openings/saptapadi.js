// NYOTLY Invitation Engine — "Saptapadi" opening: a wedding told through the seven steps round the sacred fire, seen from
// above. Closed: the mandap floor in sindoor red with a rice-flour chowk at its edges and marigolds in the corners, the
// copper agni kund burning low in the middle, a white rice-flour path round it with seven small rice mounds beside it, and
// a rice-flour plaque on the floor below that reads "Seven steps, seven promises" (never the names). A plaque above the
// stage carries the kicker. Tap (or Enter / Space) → seven pairs of kumkum footprints appear on the path one after
// another, clockwise round the fire, while a caption names each step's promise; then the fire rises, petals fall, and the
// plaque shows the couple's names and the date; the floor lifts away to the invitation. Music starts in the same tap.
// Skip · Escape · reduced motion (shown with all seven steps, the fire high and the names, then a fade). Every layer is a
// full-stage picture drawn in its final place (scripts/art/saptapadi_steps.py). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/saptapadi.css';
const VOWS = ['For nourishment', 'For strength', 'For prosperity', 'For happiness', 'For children', 'For every season', 'For lifelong friendship'];

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, dateText }
 * config.opening: { type: 'saptapadi', floor, fire, fireHigh, plaque, steps: ['<svg url>' x7], vows: [7 lines], kicker,
 *                   kickerHi, plaqueHi, plaqueKick, stepWord, prompt, label }
 */
export function mountSaptapadi(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const names = (opts.names || []).map(n => String(n || '').trim()).filter(Boolean).join(' & ');
  const when = String(opts.dateText || '').trim();
  const vows = Array.isArray(o.vows) && o.vows.length === 7 ? o.vows : VOWS;

  const soundBtn = h('button', { type: 'button', class: 'sp-ctrl sp-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'sp-ctrl sp-skip' }, 'Skip');
  const layer = (cls, src) => src ? h('img', { class: 'sp-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' }) : h('span', { class: 'sp-l ' + cls });

  const steps = (o.steps || []).slice(0, 7).map((src, i) => { const el = layer('sp-step sp-s' + (i + 1), src); el.style.setProperty('--d', `${300 + i * 480}ms`); return el; });
  const nameEl = h('b', { class: 'sp-names' }), whenEl = h('span', { class: 'sp-when' });
  const plq = h('div', { class: 'sp-plq', 'aria-hidden': 'true' },
    h('div', { class: 'sp-pre' }, o.plaqueHi ? h('span', { class: 'sp-phi', lang: 'hi', text: o.plaqueHi }) : null, h('span', { class: 'sp-pkick', text: o.plaqueKick || 'Seven steps, seven promises' })),
    h('div', { class: 'sp-post' }, h('span', { class: 'sp-pkick', text: o.plaqueKick || 'Seven steps, seven promises' }), nameEl, whenEl));
  const cap = h('p', { class: 'sp-cap', 'aria-hidden': 'true' });
  const petals = h('div', { class: 'sp-petals', 'aria-hidden': 'true' },
    ...[[14, 20, 0], [30, 9, 120], [47, 17, 60], [63, 7, 200], [80, 15, 30], [22, 40, 260], [72, 36, 150], [10, 62, 90], [88, 58, 230], [38, 66, 170], [58, 61, 40], [50, 43, 300]]
      .map(([x, y, d], i) => h('i', { class: i % 3 ? '' : 'sp-rose', style: `--x:${x}%;--y:${y}%;--dl:${d}ms;--r:${(i * 47) % 180}deg` })));
  const tap = h('button', { type: 'button', class: 'sp-tap', 'aria-label': o.prompt || 'Take the seven steps' });

  const overlay = h('div', { class: 'env sp', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: the seven steps round the sacred fire' },
    h('div', { class: 'sp-plaque' },
      o.kickerHi ? h('span', { class: 'sp-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'sp-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'sp-stage' },
      layer('sp-floor', o.floor), layer('sp-fire', o.fire), layer('sp-fire2', o.fireHigh), ...steps, layer('sp-pframe', o.plaque), plq, petals, cap, tap),
    h('p', { class: 'sp-prompt' }, h('span', { class: 'sp-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to take the seven steps'),
    h('div', { class: 'sp-ctrls' }, soundBtn, skip));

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
    const word = o.stepWord || 'Step';
    const open = () => {
      if (started) return; started = true;
      music?.start();                                   // same user gesture
      nameEl.textContent = names; whenEl.textContent = when;   // the names exist only once the guest taps
      nameEl.style.setProperty('--k', String(Math.min(1, 17 / Math.max(1, [...names].length))));
      if (reduce()) { cap.textContent = o.plaqueKick || 'Seven steps, seven promises'; set('set'); at(2800, 'fade'); timers.push(setTimeout(() => finish(false), 3400)); return; }
      set('go');                                        // the footprints appear one pair at a time (CSS delays)
      vows.forEach((v, i) => timers.push(setTimeout(() => { cap.textContent = `${word} ${i + 1} · ${v}`; cap.classList.remove('sp-cap-in'); void cap.offsetWidth; cap.classList.add('sp-cap-in'); }, 300 + i * 480)));
      at(3700, 'lit');                                  // the fire rises and petals fall
      at(4100, 'name');                                 // the couple's names on the plaque
      at(7600, 'lift');
      timers.push(setTimeout(() => finish(false), 8200));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.sp-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
