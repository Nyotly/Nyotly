// NYOTLY Invitation Engine — "Khilona" opening: a baby's welcome told with lacquered wooden toys.
// Closed: a soft nursery corner with painted stars, a garland of wooden beads and a shelf of toys; on the rug the
// stacking toy's base and peg stand bare, its rings and its ball scattered round it. A plaque carries the kicker (never
// the name). Tap (or Enter / Space) → the rings hop onto the peg one by one, widest first, the ball lands on top, a
// painted name board swings down on its cords with the baby's name, and the pull-along elephant rolls in; then the
// nursery lifts away to the invitation. Music starts in the same tap. Skip · Escape · reduced motion (shown stacked with
// the name board, then a fade). Every toy is a full-stage layer drawn in its final place (scripts/art/khilona_toys.py);
// the scattered places are transforms (CSS custom properties). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/khilona.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, content }
 * config.opening: { type: 'khilona', room, rings: ['<svg url>' x5], ball, elephant, hanger: '<svg url>', kicker, kickerHi, boardKick, prompt, label }
 */
export function mountKhilona(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const name = String(opts.names?.[0] || '').trim();
  const line = String(opts.content?.cover?.subtitle || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'kh-ctrl kh-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'kh-ctrl kh-skip' }, 'Skip');
  const layer = (cls, src) => src ? h('img', { class: 'kh-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' }) : h('span', { class: 'kh-l ' + cls });

  const rings = (o.rings || []).slice(0, 5).map((src, i) => layer(`kh-toy kh-r${i + 1}`, src));
  const nameEl = h('b', { class: 'kh-name' }), lineEl = h('span', { class: 'kh-line' });
  const board = h('div', { class: 'kh-board', 'aria-hidden': 'true' }, h('span', { class: 'kh-bkick', text: o.boardKick || 'Welcome, little one' }), nameEl, lineEl);
  const tap = h('button', { type: 'button', class: 'kh-tap', 'aria-label': o.prompt || 'Stack the rings' });

  const overlay = h('div', { class: 'env kh', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: wooden toys for a new baby' },
    h('div', { class: 'kh-plaque' },
      o.kickerHi ? h('span', { class: 'kh-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'kh-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'kh-stage' },
      layer('kh-room', o.room), ...rings, layer('kh-toy kh-ball', o.ball),
      h('div', { class: 'kh-hang' }, layer('kh-cords', o.hanger), board),
      layer('kh-eleph', o.elephant), tap),
    h('p', { class: 'kh-prompt' }, h('span', { class: 'kh-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to stack the rings'),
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
      nameEl.textContent = name; lineEl.textContent = line;   // the name exists only once the guest taps
      nameEl.style.setProperty('--k', String(Math.min(1, 8 / Math.max(1, [...name].length))));
      if (reduce()) { set('set'); at(2800, 'fade'); timers.push(setTimeout(() => finish(false), 3400)); return; }
      set('stack');                                     // the rings hop onto the peg, one after another (CSS delays)
      at(2300, 'board');                                // the name board swings down on its cords
      at(2600, 'roll');                                 // the elephant rolls in
      at(5900, 'lift');
      timers.push(setTimeout(() => finish(false), 6500));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.kh-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
