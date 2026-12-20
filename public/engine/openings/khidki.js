// NYOTLY Invitation Engine — "Khidki" opening: a city apartment tower at dusk where the family's own window lights up last.
// Closed: blue hour over the city, a crescent moon, the tower's windows all dark, gulmohar and neem in the street below.
// A plaque carries the kicker (never the names). Tap (or Enter / Space) → the lights come on floor by floor from the
// ground up, the family's window lights last (a warm room, curtains drawn back, a toran and a diya on the balcony), the
// view moves in to that window, a brass nameplate shows the names, and the tower lifts away to the invitation. Music
// starts in the same tap. Skip · Escape · reduced motion (shown lit with the nameplate, then a fade).
// Window geometry matches scripts/art/khidki_tower.py: on the 400 x 600 stage window (c, r) is at x 101+54c, y 136+40r.
// Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/khidki.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

const MINE = [2, 5];                       // the family's window: column 2, row 5 (from the top)
const pct = (v, of) => `${(v / of * 100).toFixed(3)}%`;
const LIT = 'aacbb.c.aabbb.a.a.aacabacbca.b.b.bcba.a';   // which windows light and in what tone (a warm, b soft, c tube light, other none)

/**
 * opts: { config, music, names, dateText }
 * config.opening: { type: 'khidki', sky, city, tower, trees, home, toran, diya: '<svg urls>', kicker, kickerHi, plateLine, prompt, label }
 */
export function mountKhidki(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const names = String(opts.names?.[0] || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'kh-ctrl kh-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'kh-ctrl kh-skip' }, 'Skip');
  const img = (cls, src, w, ht) => src ? h('img', { class: cls, src, alt: '', width: String(w), height: String(ht), decoding: 'async' }) : h('span', { class: cls });

  const wins = [];
  let k = 0;
  for (let r = 0; r < 10; r++) for (let c = 0; c < 4; c++) {
    if (c === MINE[0] && r === MINE[1]) continue;
    const tone = LIT[k++ % LIT.length];
    if (!'abc'.includes(tone)) continue;
    const d = (9 - r) * 110 + c * 35 + ((r * 7 + c * 13) % 5) * 22;
    wins.push(h('i', { class: 'kh-win kh-' + tone, style: `left:${pct(101 + 54 * c, 400)};top:${pct(136 + 40 * r, 600)};--d:${d}ms` }));
  }
  const [mc, mr] = MINE, mx = 101 + 54 * mc, my = 136 + 40 * mr;
  const mine = h('span', { class: 'kh-mine', style: `left:${pct(mx, 400)};top:${pct(my, 600)}` }, h('span', { class: 'kh-halo' }), img('kh-home', o.home, 36, 22));
  const toran = img('kh-toran', o.toran, 60, 18); toran.style.cssText = `left:${pct(mx - 12, 400)};top:${pct(my - 6, 600)}`;
  const diya = img('kh-diya', o.diya, 24, 22); diya.style.cssText = `left:${pct(mx + 6, 400)};top:${pct(my + 16, 600)}`;
  const scene = h('div', { class: 'kh-scene', style: `transform-origin:${pct(mx + 18, 400)} ${pct(my + 11, 600)}` },
    img('kh-sky', o.sky, 400, 600), img('kh-city', o.city, 400, 300), img('kh-tower', o.tower, 240, 480),
    h('span', { class: 'kh-wins', 'aria-hidden': 'true' }, ...wins), mine, toran, diya, img('kh-trees', o.trees, 400, 130));
  const plateName = h('b', { class: 'kh-plate-name' }), plateLine = h('span', { class: 'kh-plate-line', text: o.plateLine || 'Our new home' });
  const plate = h('span', { class: 'kh-plate', 'aria-hidden': 'true' }, plateLine, plateName);
  const tap = h('button', { type: 'button', class: 'kh-tap', 'aria-label': o.prompt || 'Switch on the lights' });

  const overlay = h('div', { class: 'env kh', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a new light in the city' },
    h('div', { class: 'kh-plaque' },
      o.kickerHi ? h('span', { class: 'kh-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'kh-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'kh-stage' }, scene, plate, tap),
    h('p', { class: 'kh-prompt' }, h('span', { class: 'kh-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to switch on the lights'),
    h('div', { class: 'kh-ctrls' }, soundBtn, skip));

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
      plateName.textContent = names;                    // the names exist only once the guest taps
      if (!names) plate.classList.add('kh-noname');
      if (reduce()) { set('set'); at(2600, 'fade'); timers.push(setTimeout(() => finish(false), 3200)); return; }
      set('wave');                                      // floor by floor, from the ground up
      at(1550, 'mine');                                 // the family's window, last
      at(2350, 'zoom');                                 // move in to it
      at(3500, 'plate');                                // the nameplate
      at(5300, 'lift');
      timers.push(setTimeout(() => finish(false), 5900));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.kh-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
