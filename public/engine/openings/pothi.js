// NYOTLY Invitation Engine — "Pothi" opening: a palm-leaf manuscript to untie (for book-layout designs).
// Closed: on a red puja cloth lies a pothi, a stack of long golden leaves between two wooden boards, the top board
// painted, a cord of red-and-saffron kalava thread wound round it twice and knotted, its two ends hanging with tassels. A blessing above, a prompt below.
// Tap (or Enter / Space) → the cord unwinds, turn by turn; the top board lifts away; the leaves rise and fill the
// screen, and the first page of the invitation is what lies underneath. Music starts in the same tap.
// Skip · Escape · reduced motion (no unwinding: the pothi fades). Only transform, opacity and the cord's dash move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/pothi.css';
const NS = 'http://www.w3.org/2000/svg';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(s => s.href && s.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}
const svgEl = (tag, attrs) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); return e; };

/* The cord, in the bundle's own units (1000 x 400; the top board spans y 20–320, the leaves 300–360, the base 352–392).
   Each turn round the bundle is its own path, so each can unwind on its own. Then the knot and the two hanging ends. */
function cordSvg() {
  const svg = svgEl('svg', { viewBox: '0 0 1000 400', class: 'pt-cord', 'aria-hidden': 'true', focusable: 'false' });
  const turns = [];
  // two bands of three turns, each turn slanting a little as a wound cord does
  for (const x0 of [262, 700]) for (let k = 0; k < 3; k++) {
    const x = x0 + k * 17;
    turns.push(`M${x} 14 C${x + 3} 120 ${x + 6} 280 ${x + 10} 396`);
  }
  const ends = [
    'M734 210 C760 250 770 320 752 420',   // the knot's two ends, hanging over the board's edge and down
    'M734 210 C716 262 700 330 712 430'
  ];
  const g = svgEl('g', { class: 'pt-turns' });
  turns.forEach((d, i) => {
    g.append(svgEl('path', { d, class: 'pt-turn pt-shade', 'data-i': String(i) }));
    g.append(svgEl('path', { d, class: 'pt-turn pt-twist', 'data-i': String(i) }));
  });
  const knot = svgEl('g', { class: 'pt-knot' });
  ends.forEach(d => { knot.append(svgEl('path', { d, class: 'pt-end pt-shade' })); knot.append(svgEl('path', { d, class: 'pt-end pt-twist' })); knot.append(svgEl('path', { d, class: 'pt-end pt-stripe' })); });
  knot.append(svgEl('ellipse', { cx: '734', cy: '210', rx: '22', ry: '17', class: 'pt-knotball' }));
  knot.append(svgEl('path', { d: 'M720 204 Q734 196 748 206 M722 216 Q736 224 748 214', class: 'pt-knotline' }));
  for (const [x, y] of [[752, 420], [712, 430]]) {          // tassels: a cap and a fringe
    knot.append(svgEl('rect', { x: String(x - 8), y: String(y - 6), width: '16', height: '12', rx: '3', class: 'pt-tcap' }));
    knot.append(svgEl('path', { d: `M${x - 9} ${y + 4} L${x - 13} ${y + 44} L${x + 13} ${y + 44} L${x + 9} ${y + 4} Z`, class: 'pt-fringe' }));
  }
  svg.append(g, knot);
  return svg;
}

/**
 * opts: { config, music, names, dateText, content, motion }
 * config.opening: { type: 'pothi', board: '<svg url>', leaf: '<tile url>', kicker, kickerHi, prompt, label }
 */
export function mountPothi(opts) {
  const { config, music } = opts;
  const o = config.opening || {};

  const soundBtn = h('button', { type: 'button', class: 'pt-ctrl pt-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'pt-ctrl pt-skip' }, 'Skip');
  const cord = cordSvg();
  const bundle = h('button', { type: 'button', class: 'pt-bundle', 'aria-label': o.prompt || 'Untie the pothi', style: o.leaf ? `--leaf:url("${o.leaf}")` : null },
    h('span', { class: 'pt-base', 'aria-hidden': 'true' }),
    h('span', { class: 'pt-leaves', 'aria-hidden': 'true' }),
    o.board ? h('img', { class: 'pt-board', src: o.board, alt: '', width: '1000', height: '300', decoding: 'async' }) : h('span', { class: 'pt-board' }),
    cord);

  const overlay = h('div', { class: 'env pt', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a palm-leaf pothi to untie' },
    h('p', { class: 'pt-kicker' },
      o.kickerHi ? h('span', { class: 'pt-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('span', { class: 'pt-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'pt-stage' }, bundle),
    h('p', { class: 'pt-prompt' }, h('span', { class: 'pt-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to untie the pothi'),
    h('div', { class: 'pt-ctrls' }, soundBtn, skip));

  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  return loadCss(CSS).then(() => new Promise(resolve => {
    document.documentElement.classList.add('env-lock');
    document.body.append(overlay);
    requestAnimationFrame(() => bundle.focus({ preventScroll: true, focusVisible: false }));

    // each turn of the cord: a dash as long as itself, so that it can be pulled back off the bundle
    const T = 150, GAP = 110;   // one turn unwinds in T ms, the next starts GAP ms later
    const order = [5, 4, 3, 0, 1, 2];   // the band by the knot first, then the far band
    cord.querySelectorAll('.pt-turn').forEach(p => {
      let l = 400; try { l = p.getTotalLength() || 400; } catch { /* jsdom */ }
      p.style.strokeDasharray = `${l + 2} ${l + 2}`; p.style.strokeDashoffset = '0';
      const k = order.indexOf(+p.dataset.i);
      p.dataset.l = String(l + 2); p.dataset.t = `stroke-dashoffset ${T}ms cubic-bezier(.5,0,.8,.6) ${k * GAP}ms, opacity 1ms linear ${k * GAP + T}ms`;
    });
    const untieMs = 5 * GAP + T + 80;

    let started = false, closed = false;
    const timers = [];
    const set = s => overlay.classList.add('s-' + s);
    const finish = fast => {
      if (closed) return; closed = true;
      timers.forEach(clearTimeout);
      set('done'); document.documentElement.classList.remove('env-lock');
      setTimeout(() => { overlay.remove(); resolve(); }, fast ? 250 : 480);
    };
    const open = () => {
      if (started) return; started = true;
      music?.start();                                    // same user gesture
      if (reduce()) { set('fade'); timers.push(setTimeout(() => finish(false), 600)); return; }
      set('press');                                      // the knot comes loose: its ends fall away
      timers.push(setTimeout(() => {
        cord.querySelectorAll('.pt-turn').forEach(p => { p.style.transition = p.dataset.t; });
        cord.getBoundingClientRect();                    // the transitions are on before the dash moves
        set('untie');                                    // each turn is pulled off in turn
        cord.querySelectorAll('.pt-turn').forEach(p => { p.style.strokeDashoffset = `-${p.dataset.l}`; });
      }, 260));
      timers.push(setTimeout(() => set('lift'), 260 + untieMs));          // the top board lifts away
      timers.push(setTimeout(() => set('rise'), 260 + untieMs + 700));    // the leaves rise and fill the screen
      timers.push(setTimeout(() => finish(false), 260 + untieMs + 1350));
    };
    bundle.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.pt-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
