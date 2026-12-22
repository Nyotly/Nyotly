// NYOTLY Invitation Engine — "Ubaal" opening: a housewarming told through the first thing done in a new kitchen. Milk is
// boiled in a new brass pot until it rises and spills over, for plenty in the home (paal kaachal, doodh ubaalna). Closed:
// a lime-washed kitchen wall with a mango-leaf toran and a wooden nameplate that reads "नया घर · A new home" (never the
// names), a new clay chulha with a low fire, and the brass pot of milk with mango leaves at its neck. A plaque above the
// stage carries the kicker. Tap (or Enter / Space) → the fire rises, the milk starts to bubble and steam, then swells over
// the rim in a foamy dome and runs down the pot; a caption says the home should always overflow, and the nameplate shows
// the family's names and the date; the kitchen gives way to the invitation. Music starts in the same tap.
// Skip · Escape · reduced motion (shown boiled over with the names, then a fade). Every layer is a full-stage picture drawn
// in its final place (scripts/art/ubaal_milk.py). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/ubaal.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, dateText }
 * config.opening: { type: 'ubaal', wall, fire, fireHigh, milk, pot, foam, spill, kicker, kickerHi, plateHi, plateKick,
 *                   caption, captionHi, prompt, label }
 */
export function mountUbaal(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const names = (opts.names || []).map(n => String(n || '').trim()).filter(Boolean).join(' & ');
  const when = String(opts.dateText || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'ub-ctrl ub-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'ub-ctrl ub-skip' }, 'Skip');
  const layer = (cls, src) => src ? h('img', { class: 'ub-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' }) : h('span', { class: 'ub-l ' + cls });

  const nameEl = h('b', { class: 'ub-names' }), whenEl = h('span', { class: 'ub-when' });
  const plate = h('div', { class: 'ub-plate', 'aria-hidden': 'true' },
    h('div', { class: 'ub-pre' }, o.plateHi ? h('span', { class: 'ub-phi', lang: 'hi', text: o.plateHi }) : null, h('span', { class: 'ub-pkick', text: o.plateKick || 'A new home' })),
    h('div', { class: 'ub-post' }, nameEl, whenEl));
  const bubbles = h('div', { class: 'ub-bub', 'aria-hidden': 'true' },
    ...[[44, 0], [49, 220], [54, 90], [58, 300], [41.5, 160], [51.5, 380], [47, 470], [56, 540]].map(([x, d]) => h('i', { style: `--x:${x}%;--dl:${d}ms` })));
  const steam = h('div', { class: 'ub-steam', 'aria-hidden': 'true' },
    ...[[44, 0], [52, 500], [58, 1000], [47, 1500], [55, 2000]].map(([x, d]) => h('i', { style: `--x:${x}%;--dl:${d}ms` })));
  const cap = h('p', { class: 'ub-cap', 'aria-hidden': 'true' },
    o.captionHi ? h('span', { lang: 'hi', text: o.captionHi }) : null, h('span', { text: o.caption || 'May this home always overflow' }));
  const tap = h('button', { type: 'button', class: 'ub-tap', 'aria-label': o.prompt || 'Light the fire and boil the milk' });

  const overlay = h('div', { class: 'env ub', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: the first milk boiled in a new home' },
    h('div', { class: 'ub-plaque' },
      o.kickerHi ? h('span', { class: 'ub-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'ub-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'ub-stage' },
      layer('ub-wall', o.wall), layer('ub-fire', o.fire), layer('ub-fire2', o.fireHigh), layer('ub-milk', o.milk), bubbles,
      layer('ub-pot', o.pot), layer('ub-foam', o.foam), layer('ub-spill', o.spill), steam, plate, cap, tap),
    h('p', { class: 'ub-prompt' }, h('span', { class: 'ub-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to boil the milk'),
    h('div', { class: 'ub-ctrls' }, soundBtn, skip));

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
      nameEl.textContent = names; whenEl.textContent = when;   // the names exist only once the guest taps
      nameEl.style.setProperty('--k', String(Math.min(1, 12 / Math.max(1, [...names].length))));
      if (reduce()) { set('set'); at(2800, 'fade'); timers.push(setTimeout(() => finish(false), 3400)); return; }
      set('lit');                                       // the fire rises
      at(700, 'boil');                                  // bubbles and steam
      at(1900, 'rise');                                 // the milk swells over the rim
      at(2900, 'spill');                                // and runs down the pot
      at(3500, 'name');                                 // the family's names on the nameplate; the caption
      at(7200, 'lift');
      timers.push(setTimeout(() => finish(false), 7800));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.ub-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
