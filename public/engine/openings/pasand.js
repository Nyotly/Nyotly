// NYOTLY Invitation Engine — "Pasand" opening: an Annaprashan (a baby's first rice) and the custom that follows it. A
// silver thali is set before the baby with six things on it, round a bowl of kheer: a book, a pen, coins, a gold bangle,
// a little pot of soil and a damru; whatever the baby reaches for first is said to show what the child will love. Seen
// from above on a pastel woven mat, with a plaque below that reads "What will the little one pick?" (never the name).
// Tap (or Enter / Space) → a ring of light goes round the thali, slows and stops on one thing (the owner's pick, or a
// different one for each visit); that thing lifts up, a caption says what it means, and the plaque shows the baby's name
// and the date; the mat gives way to the invitation. Music starts in the same tap.
// Skip · Escape · reduced motion (shown with the pick and the name, then a fade). Every layer is a full-stage picture
// drawn in its final place (scripts/art/pasand_thali.py). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/pasand.css';
// the six things on the thali, clockwise from the top, with their centres on the 400 x 600 stage
const SPOTS = [[200, 164], [284.9, 213], [284.9, 311], [200, 360], [115.1, 311], [115.1, 213]];
const KEYS = ['book', 'pen', 'coins', 'bangle', 'soil', 'damru'];
const LINES = ['The book · a love of learning', 'The pen · a way with words', 'The coins · good fortune', 'The gold · a generous heart', 'The soil · deep roots', 'The drum · a life full of music'];

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, dateText }
 * config.opening: { type: 'pasand', base, plaque, items: { book, pen, coins, bangle, soil, damru }, lines: [6], pick
 *                   ('book' … 'damru', optional), kicker, kickerHi, plaqueKick, plaqueHi, capKick, prompt, label }
 */
export function mountPasand(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const names = (opts.names || []).map(n => String(n || '').trim()).filter(Boolean).join(' & ');
  const when = String(opts.dateText || '').trim();
  const lines = Array.isArray(o.lines) && o.lines.length === 6 ? o.lines : LINES;
  const fixed = KEYS.indexOf(String(o.pick || ''));
  const pick = fixed >= 0 ? fixed : Math.floor(Math.random() * 6);

  const soundBtn = h('button', { type: 'button', class: 'ps-ctrl ps-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'ps-ctrl ps-skip' }, 'Skip');
  const layer = (cls, src) => src ? h('img', { class: 'ps-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' }) : h('span', { class: 'ps-l ' + cls });

  const items = KEYS.map((k, i) => { const el = layer('ps-it', (o.items || {})[k]); el.style.transformOrigin = `${SPOTS[i][0] / 4}% ${SPOTS[i][1] / 6}%`; return el; });
  const halo = h('span', { class: 'ps-halo', 'aria-hidden': 'true' });
  const place = i => { halo.style.transform = `translate(${SPOTS[i][0] * .25}cqw, ${SPOTS[i][1] * .25}cqw)`; };
  place(0);
  const nameEl = h('b', { class: 'ps-name' }), whenEl = h('span', { class: 'ps-when' });
  const plq = h('div', { class: 'ps-plq', 'aria-hidden': 'true' },
    h('div', { class: 'ps-pre' }, o.plaqueHi ? h('span', { class: 'ps-phi', lang: 'hi', text: o.plaqueHi }) : null, h('span', { class: 'ps-pkick', text: o.plaqueKick || 'What will the little one pick?' })),
    h('div', { class: 'ps-post' }, h('span', { class: 'ps-pkick', text: o.capKick || 'First rice, first pick' }), nameEl, whenEl));
  const cap = h('p', { class: 'ps-cap', 'aria-hidden': 'true', text: lines[pick] });
  const tap = h('button', { type: 'button', class: 'ps-tap', 'aria-label': o.prompt || 'See what the baby picks' });

  const overlay = h('div', { class: 'env ps', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a thali for a baby’s first rice' },
    h('div', { class: 'ps-plaque' },
      o.kickerHi ? h('span', { class: 'ps-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'ps-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'ps-stage' }, layer('ps-base', o.base), halo, ...items, layer('ps-pframe', o.plaque), plq, cap, tap),
    h('p', { class: 'ps-prompt' }, h('span', { class: 'ps-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to see what the baby picks'),
    h('div', { class: 'ps-ctrls' }, soundBtn, skip));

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
    const choose = () => { items[pick].classList.add('ps-chosen'); place(pick); };
    const open = () => {
      if (started) return; started = true;
      music?.start();                                   // same user gesture
      nameEl.textContent = names; whenEl.textContent = when;   // the name exists only once the guest taps
      nameEl.style.setProperty('--k', String(Math.min(1, 12 / Math.max(1, [...names].length))));
      if (reduce()) { choose(); set('set'); at(2800, 'fade'); timers.push(setTimeout(() => finish(false), 3400)); return; }
      set('go');                                        // the ring of light goes round the thali and slows
      const steps = 12 + pick; let t = 150;
      for (let s = 0; s <= steps; s++) { const i = s % 6; timers.push(setTimeout(() => place(i), t)); t += 70 + s * s * 1.1; }
      timers.push(setTimeout(() => { choose(); set('pick'); }, t + 120));   // it stops on one thing, which lifts up
      at(t + 1000, 'name');                             // the baby's name on the plaque
      at(t + 4400, 'lift');
      timers.push(setTimeout(() => finish(false), t + 5000));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.ps-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
