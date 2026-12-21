// NYOTLY Invitation Engine — "Patang" opening: a child's birthday as a kite flown from the terrace.
// Closed: a clear afternoon over the rooftops of an old city; on our own terrace a paper kite leans against the parapet
// next to a wooden charkhi of pink manja. A plaque carries the kicker (never the name).
// Tap (or Enter / Space) → the kite lifts and climbs into the sky on its string, little paper flags along its tail spell
// the birthday child's name, two friends' kites come up beside it, then the sky gives way to the invitation.
// Music starts in the same tap. Skip · Escape · reduced motion (the kite is shown flying with the name, then a fade).
// The flight is drawn in JS (one transform and one SVG path per frame) because the string has to stay tied to the reel.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/patang.css';
const NS = 'http://www.w3.org/2000/svg';
const s = (tag, attrs = {}, ...kids) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); e.append(...kids); return e; };
// stage units: 400 x 600
const KW = 96, KH = 115.2;                         // the kite
const REST = { x: 112, y: 468, r: -20 };           // leaning on the parapet
const SKY = { x: 214, y: 168, r: 8 };              // where it flies
const REEL = { x: 278, y: 486 };                   // the charkhi's spool
const FLIGHT = 2300, FLAG_GAP = 95;
const FLAG_COLS = ['#E8457A', '#F2B705', '#3E8FD8', '#5BB36A', '#F07A2A', '#9A5BD6'];

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}
const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
const back = t => { const c = 1.6; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };

/**
 * opts: { config, music, names }
 * config.opening: { type: 'patang', kite, kiteB, kiteC, charkhi, skyline, parapet, cloud: '<svg urls>', kicker, kickerHi, fallback, prompt, label }
 */
export function mountPatang(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const name = (String(opts.names?.[0] || '').trim() || o.fallback || 'Happy Birthday');
  const letters = [...name.toUpperCase()].slice(0, 12);

  const soundBtn = h('button', { type: 'button', class: 'pt-ctrl pt-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'pt-ctrl pt-skip' }, 'Skip');
  const img = (cls, src, w, ht) => src ? h('img', { class: cls, src, alt: '', width: String(w), height: String(ht), decoding: 'async' }) : h('span', { class: cls });

  const string = s('path', { class: 'pt-string', d: '' });
  const thread = s('path', { class: 'pt-thread', d: '' });
  const flagsG = s('g', { class: 'pt-flags' });
  const friends = s('g', { class: 'pt-fs' },
    s('path', { d: 'M70 132 Q40 330 -10 610', class: 'pt-fstring' }), s('path', { d: 'M338 92 Q380 300 420 610', class: 'pt-fstring' }));
  const sky = s('svg', { class: 'pt-svg', viewBox: '0 0 400 600', 'aria-hidden': 'true' }, friends, string, thread, flagsG);

  const kite = h('button', { type: 'button', class: 'pt-kite', 'aria-label': o.prompt || 'Fly the kite' }, img('pt-kite-img', o.kite, 200, 240));
  const overlay = h('div', { class: 'env pt', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a kite to fly' },
    h('div', { class: 'pt-plaque' },
      o.kickerHi ? h('span', { class: 'pt-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'pt-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'pt-stage' },
      img('pt-cloud pt-cloud1', o.cloud, 300, 110), img('pt-cloud pt-cloud2', o.cloud, 300, 110),
      img('pt-friend pt-friend1', o.kiteB, 200, 240), img('pt-friend pt-friend2', o.kiteC, 200, 240),
      img('pt-skyline', o.skyline, 800, 240), img('pt-parapet', o.parapet, 800, 290), img('pt-charkhi', o.charkhi, 160, 120),
      sky, kite),
    h('p', { class: 'pt-prompt' }, h('span', { class: 'pt-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to fly the kite'),
    h('div', { class: 'pt-ctrls' }, soundBtn, skip));
  const stage = overlay.querySelector('.pt-stage');

  // the flags along the tail; letters go in only once the guest taps
  const flags = [];
  const makeFlags = () => letters.forEach((ch, i) => {
    if (ch === ' ') { flags.push(null); return; }
    const g = s('g', { class: 'pt-flag', opacity: '0' },
      s('path', { d: 'M-14 0 L14 0 L0 29 Z', fill: FLAG_COLS[i % FLAG_COLS.length] }),
      s('text', { x: '0', y: '14', 'text-anchor': 'middle', class: 'pt-letter' }, ch));
    flagsG.append(g); flags.push(g);
  });

  // draw one frame: kite at (x, y, r); flags shown up to a time
  const tailOf = k => { const a = k.r * Math.PI / 180, d = KH * .49; return { x: k.x - Math.sin(a) * d, y: k.y + Math.cos(a) * d }; };
  const draw = (k, now, flagT) => {
    const px = stage.clientWidth / 400;
    kite.style.transform = `translate(${(k.x - KW / 2) * px}px,${(k.y - KH / 2) * px}px) rotate(${k.r}deg)`;
    const p = tailOf(k);
    const cx = (p.x + REEL.x) / 2 - 18, cy = Math.max(p.y, REEL.y) - 10 + Math.abs(p.x - REEL.x) * .1;
    string.setAttribute('d', `M${p.x.toFixed(1)} ${p.y.toFixed(1)} Q${cx.toFixed(1)} ${cy.toFixed(1)} ${REEL.x} ${REEL.y}`);
    if (flagT == null) return;
    const n = flags.length, gap = n > 8 ? 24 : 30;
    let d = `M${p.x.toFixed(1)} ${p.y.toFixed(1)}`;
    flags.forEach((g, i) => {
      const sway = Math.sin(now / 420 + i * .75) * (3 + i * .8);
      const x = p.x - (i + 1) * 5 + sway, y = p.y + (i + 1) * gap;
      d += ` L${x.toFixed(1)} ${y.toFixed(1)}`;
      if (!g) return;
      const t = Math.min(1, Math.max(0, (flagT - i * FLAG_GAP) / 260));
      g.setAttribute('opacity', t ? '1' : '0');
      g.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${(sway * 1.4).toFixed(1)}) scale(${(t ? back(t) : 0).toFixed(3)})`);
    });
    thread.setAttribute('d', d);
  };

  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  return loadCss(CSS).then(() => new Promise(resolve => {
    document.documentElement.classList.add('env-lock');
    document.body.append(overlay);
    requestAnimationFrame(() => { draw(REST, 0, null); kite.focus({ preventScroll: true, focusVisible: false }); });
    const onResize = () => { if (!started) draw(REST, 0, null); };
    window.addEventListener('resize', onResize);
    let started = false, closed = false, raf = 0, t0 = 0;
    const timers = [];
    const set = c => overlay.classList.add('s-' + c);
    const finish = fast => {
      if (closed) return; closed = true;
      timers.forEach(clearTimeout); cancelAnimationFrame(raf); window.removeEventListener('resize', onResize);
      set('done'); document.documentElement.classList.remove('env-lock');
      setTimeout(() => { overlay.remove(); resolve(); }, fast ? 250 : 520);
    };
    const frame = now => {
      const el = now - t0, f = Math.min(1, el / FLIGHT), e = ease(f);
      const k = {
        x: REST.x + (SKY.x - REST.x) * e + Math.sin(f * Math.PI * 3) * 26 * (1 - f) + Math.sin(now / 900) * 4 * f,
        y: REST.y + (SKY.y - REST.y) * e - Math.sin(f * Math.PI) * 30,
        r: REST.r + (SKY.r - REST.r) * e + Math.sin(f * Math.PI * 5) * 10 * (1 - f) + Math.sin(now / 650) * 4 * f
      };
      draw(k, now, el > FLIGHT - 150 ? el - (FLIGHT - 150) : null);
      raf = requestAnimationFrame(frame);
    };
    const open = () => {
      if (started) return; started = true;
      music?.start();                                   // same user gesture
      makeFlags();
      if (reduce()) { set('flown'); draw(SKY, 0, 1e6); timers.push(setTimeout(() => set('fade'), 1800)); timers.push(setTimeout(() => finish(false), 2400)); return; }
      set('fly');                                       // the kite lifts and climbs
      t0 = performance.now(); raf = requestAnimationFrame(frame);
      timers.push(setTimeout(() => set('friends'), FLIGHT + 500));     // two more kites come up beside it
      timers.push(setTimeout(() => set('lift'), FLIGHT + 1300 + letters.length * FLAG_GAP));   // the sky gives way
      timers.push(setTimeout(() => finish(false), FLIGHT + 1950 + letters.length * FLAG_GAP));
    };
    kite.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.pt-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
