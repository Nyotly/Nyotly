// NYOTLY Invitation Engine — "Thapa" opening: haldi handprints pressed on the wall of the wedding home.
// Closed: a lime-washed wall with a kumkum swastik, a toran of marigolds and mango leaves across the top, and a brass urli
// full of haldi paste on the ledge below. A plaque carries the kicker (never the names). Tap (or Enter / Space) → four
// turmeric handprints are pressed onto the wall one after another, the couple's names appear between them in kumkum red,
// marigold petals fall, and the wall lifts away to the invitation. Music starts in the same tap.
// Skip · Escape · reduced motion (shown with every print and the names, then a fade).
// Geometry matches scripts/art/thapa_haldi.py (stage 400 x 600). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/thapa.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

// each print: which drawing, left and top of its 90 x 110 box on the stage, its tilt
const PRINTS = [[1, 40, 150, -14], [2, 270, 150, 14], [4, 62, 350, -7], [5, 248, 350, 8]];

/**
 * opts: { config, music, names }
 * config.opening: { type: 'thapa', wall, toran, urli, swastik, hands: ['<svg url>' x5], kicker, kickerHi, line, prompt, label }
 */
export function mountThapa(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const a = String(opts.names?.[0] || '').trim(), b = String(opts.names?.[1] || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'th-ctrl th-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'th-ctrl th-skip' }, 'Skip');
  const img = (cls, src, w, ht) => src ? h('img', { class: cls, src, alt: '', width: String(w), height: String(ht), decoding: 'async' }) : h('span', { class: cls });

  const prints = PRINTS.map(([n, x, y, r], i) => {
    const el = img('th-hand th-h' + (i + 1), (o.hands || [])[n - 1], 90, 110);
    el.style.cssText = `left:${(x / 4).toFixed(2)}%;top:${(y / 6).toFixed(3)}%;--r:${r}deg`;
    return el;
  });
  const nameA = h('span', { class: 'th-a' }), amp = h('span', { class: 'th-amp', text: '&' }), nameB = h('span', { class: 'th-b' });
  const names = h('p', { class: 'th-names', 'aria-hidden': 'true' }, h('b', { class: 'th-pair' }, nameA, amp, nameB), h('span', { class: 'th-line', text: o.line || 'Haldi' }));
  const tap = h('button', { type: 'button', class: 'th-tap', 'aria-label': o.prompt || 'Press the haldi on the wall' });
  const shower = h('span', { class: 'th-shower', 'aria-hidden': 'true' },
    ...Array.from({ length: 18 }, (_, i) => h('i', { class: i % 3 ? 'th-mari' : 'th-leaf', style: `--i:${i}` })));

  const overlay = h('div', { class: 'env th', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: haldi handprints on the wall' },
    h('div', { class: 'th-plaque' },
      o.kickerHi ? h('span', { class: 'th-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'th-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'th-stage' },
      img('th-wall', o.wall, 400, 600), img('th-toran', o.toran, 400, 90), img('th-swastik', o.swastik, 60, 60), ...prints, names,
      img('th-urli', o.urli, 200, 90), shower, tap),
    h('p', { class: 'th-prompt' }, h('span', { class: 'th-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to press the haldi'),
    h('div', { class: 'th-ctrls' }, soundBtn, skip));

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
      nameA.textContent = a; nameB.textContent = b;     // the names exist only once the guest taps
      if (!b) { amp.hidden = true; nameB.hidden = true; }
      if (reduce()) { set('set'); at(2400, 'fade'); timers.push(setTimeout(() => finish(false), 3000)); return; }
      ['p1', 'p2', 'p3', 'p4'].forEach((c, i) => at(i * 420, c));   // four prints, one after another
      at(1900, 'names');
      at(2200, 'shower');
      at(4300, 'lift');
      timers.push(setTimeout(() => finish(false), 4900));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.th-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
