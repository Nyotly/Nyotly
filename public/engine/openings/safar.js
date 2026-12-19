// NYOTLY Invitation Engine — "Safar" opening: a railway split-flap departure board (Safar design).
// Closed: a dark board on a night platform, its rows of flaps blank, the time blank, the status lamp dim. Names are
// never shown before the tap. Tap (or Enter / Space) → every flap clatters through the alphabet, row by row, left to
// right, and settles: the birthday person's name, the line below it, the day and the place, with the party's time in
// the corner. The lamp turns amber and reads BOARDING, and the board lifts away to the invitation.
// Music starts in the same tap; the flaps' clatter is a few quiet clicks made in the browser (only with sound on).
// Skip · Escape · reduced motion (the finished board shows at once, without clatter, then fades).
// One ticker drives every flap; each flip moves only a top-half leaf (transform + opacity).
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/safar.css';
const ABC = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
const TICK = 64;                                         // ms per flip
const MAXC = 12, MINC = 8;                               // columns on the board

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(s => s.href && s.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

// split into what a reader sees as letters (so a Devanagari name keeps its marks together)
const graphemes = s => {
  try { return [...new Intl.Segmenter(undefined, { granularity: 'grapheme' }).segment(s)].map(x => x.segment); }
  catch { return [...s]; }
};
// fit a line to the board: upper case, one space between words, whole words while they fit, else cut
function fit(s, cols) {
  const words = String(s || '').toUpperCase().replace(/\s+/g, ' ').trim().split(' ').filter(Boolean);
  let out = '';
  for (const w of words) {
    const next = out ? out + ' ' + w : w;
    if (graphemes(next).length <= cols) out = next; else break;
  }
  if (!out && words[0]) out = graphemes(words[0]).slice(0, cols).join('');
  return graphemes(out);
}
const pad = (g, cols) => g.concat(Array(Math.max(0, cols - g.length)).fill(' '));

const DAYS = ['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT'], MONS = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];
function boardDate(iso) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || '');
  if (!m) return '';
  const d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
  return `${DAYS[d.getUTCDay()]} ${+m[3]} ${MONS[+m[2] - 1]}`;
}

/** A row of flaps. Each cell: the character, and a leaf (the top half of the previous one) that falls as it changes. */
function flapRow(cols, cls) {
  const cells = [];
  const row = h('span', { class: 'sf-row ' + (cls || ''), 'aria-hidden': 'true' });
  for (let i = 0; i < cols; i++) {
    const ch = h('b', { class: 'sf-ch', text: ' ' });
    const leafCh = h('b', { class: 'sf-ch', text: ' ' });
    const leaf = h('i', { class: 'sf-leaf' }, leafCh);
    const cell = h('span', { class: 'sf-c' }, ch, leaf);
    row.append(cell);
    cells.push({ cell, ch, leaf, leafCh, now: ' ', target: ' ', wait: 0, left: 0 });
  }
  return { row, cells };
}

/** Quiet mechanical clicks, made in the browser: one short burst of filtered noise per tick, louder when more flaps move. */
function clicker() {
  let ctx = null, buf = null;
  try {
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return () => {};
    ctx = new AC();
    buf = ctx.createBuffer(1, Math.round(ctx.sampleRate * .018), ctx.sampleRate);
    const d = buf.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / d.length, 3);
  } catch { return () => {}; }
  return n => {
    if (!n || !ctx) return;
    try {
      const src = ctx.createBufferSource(), f = ctx.createBiquadFilter(), g = ctx.createGain();
      src.buffer = buf; f.type = 'bandpass'; f.frequency.value = 2400 + Math.random() * 900; f.Q.value = .9;
      g.gain.value = Math.min(.09, .015 + n * .004);
      src.connect(f).connect(g).connect(ctx.destination); src.start();
    } catch { /* sound is a garnish */ }
  };
}

/**
 * opts: { config, music, names, dateText, content, motion }
 * config.opening: { type: 'safar', kicker, kickerHi, prompt, label, station }
 */
export function mountSafar(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const c = opts.content?.cover || {};

  // what the board will say (worked out now, shown only after the tap)
  const lines = [
    opts.names.filter(Boolean).join(' & '),
    c.subtitle || '',
    boardDate(c.date),
    String(c.city || '').split(',')[0]
  ];
  const cols = Math.max(MINC, Math.min(MAXC, Math.max(...lines.map(l => graphemes(String(l).toUpperCase().trim()).length))));
  const texts = lines.map(l => pad(fit(l, cols), cols));
  const time = pad(graphemes(/^\d{2}:\d{2}$/.test(c.time || '') ? c.time : ''), 5);

  const soundBtn = h('button', { type: 'button', class: 'sf-ctrl sf-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'sf-ctrl sf-skip' }, 'Skip');

  const rows = texts.map((_, i) => flapRow(cols, i === 0 ? 'sf-main' : i === 1 ? 'sf-sub' : 'sf-small'));
  const clock = flapRow(5, 'sf-time');
  const status = h('span', { class: 'sf-status' }, h('i', { class: 'sf-lamp', 'aria-hidden': 'true' }), h('span', { class: 'sf-st', text: o.waiting || 'WAITING' }));
  const board = h('button', { type: 'button', class: 'sf-board', style: `--cols:${cols}`, 'aria-label': o.prompt || 'Tap the board to open the invitation' },
    h('span', { class: 'sf-head', 'aria-hidden': 'true' },
      h('span', { class: 'sf-kick' }, h('span', { lang: 'hi', text: o.kickerHi || 'प्रस्थान' }), h('b', { text: o.kicker || 'Departures' })),
      clock.row),
    ...rows.map(r => r.row),
    h('span', { class: 'sf-foot', 'aria-hidden': 'true' }, h('span', { class: 'sf-station', text: o.station || 'NYOTLY CENTRAL' }), status));

  const overlay = h('div', { class: 'env sf', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a departure board' },
    h('div', { class: 'sf-night', 'aria-hidden': 'true' }),
    h('div', { class: 'sf-wrap' }, board),
    h('p', { class: 'sf-prompt' }, h('span', { class: 'sf-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap the board to see where you’re going'),
    h('div', { class: 'sf-ctrls' }, soundBtn, skip));

  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  return loadCss(CSS).then(() => new Promise(resolve => {
    document.documentElement.classList.add('env-lock');
    document.body.append(overlay);
    requestAnimationFrame(() => board.focus({ preventScroll: true, focusVisible: false }));

    let started = false, closed = false, ticker = 0;
    const timers = [];
    const set = s => overlay.classList.add('s-' + s);
    const at = (ms, fn) => timers.push(setTimeout(fn, ms));
    const finish = fast => {
      if (closed) return; closed = true;
      timers.forEach(clearTimeout); clearInterval(ticker);
      set('done'); document.documentElement.classList.remove('env-lock');
      setTimeout(() => { overlay.remove(); resolve(); }, fast ? 250 : 700);
    };
    const all = [...rows.flatMap(r => r.cells), ...clock.cells];
    const targets = [...texts.flat(), ...time];
    const show = (cell, ch, flip) => {
      if (flip && cell.leaf.animate) {
        cell.leafCh.textContent = cell.now;                 // the leaf carries the old top half down
        cell.leaf.animate([{ transform: 'rotateX(0deg)', opacity: 1 }, { transform: 'rotateX(-88deg)', opacity: .35 }], { duration: TICK - 6, easing: 'cubic-bezier(.5,0,.9,.6)' });
      }
      cell.ch.textContent = ch; cell.now = ch;
    };
    const settleNow = () => all.forEach((cell, i) => show(cell, targets[i], false));
    const lampOn = () => { overlay.querySelector('.sf-st').textContent = o.boarding || 'BOARDING'; set('boarding'); };

    const open = () => {
      if (started) return; started = true;
      music?.start();                                     // same user gesture
      if (reduce()) {                                     // the finished board at once, then the invitation
        settleNow(); lampOn();
        at(1100, () => finish(false));
        return;
      }
      const click = music?.wanted ? clicker() : () => {};
      set('run');
      // each flap waits for its row and column, then turns through a few letters before landing on its own
      all.forEach((cell, i) => {
        const isClock = i >= texts.flat().length;
        const r = isClock ? 0 : Math.floor(i / cols), col = isClock ? i - texts.flat().length : i % cols;
        cell.target = targets[i];
        cell.wait = (isClock ? 1 : 2 + r * 2) + Math.round(col * .6);
        cell.left = cell.target === ' ' && cell.now === ' ' ? (Math.random() < .5 ? 2 : 0) : 5 + Math.floor(Math.random() * 7) + Math.round(col * .35);
      });
      ticker = setInterval(() => {
        let moved = 0, busy = 0;
        for (const cell of all) {
          if (cell.wait > 0) { cell.wait--; busy++; continue; }
          if (cell.left <= 0) continue;
          busy++; cell.left--; moved++;
          show(cell, cell.left === 0 ? cell.target : ABC[(Math.random() * ABC.length) | 0], true);
        }
        click(moved);
        if (!busy) {
          clearInterval(ticker);
          set('settled');
          at(240, lampOn);                                  // the lamp turns amber: boarding
          at(1500, () => set('rise'));                       // the board lifts away
          at(2050, () => finish(false));
        }
      }, TICK);
    };
    board.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.sf-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
