// NYOTLY Invitation Engine — "Mehndi" opening: bridal mehndi drawn on a palm, the couple's initials hidden at its centre
// (in many families the partner's name is hidden in the bride's mehndi).
// Closed: a palm-coloured round on henna-green, the pattern only faintly traced, a mehndi cone resting at its edge, a
// small plaque with the kicker (never the names). Tap (or Enter / Space) → the cone circles the palm and the pattern is
// drawn ring by ring from the centre out, then the couple's initials appear in its middle, and the palm lifts away.
// Music starts in the same tap. Skip · Escape · reduced motion (the finished pattern, then a fade).
// Only stroke-dashoffset, transform and opacity move. The initials are added to the page only at the tap.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/mehndi.css';
const NS = 'http://www.w3.org/2000/svg';
const s = (tag, attrs = {}) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); return e; };
const RING_MS = 340, STROKE_MS = 500;

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}
const initial = n => (String(n || '').trim().match(/\p{L}/u) || [''])[0].toUpperCase();

/**
 * opts: { config, music, names }
 * config.opening: { type: 'mehndi', motif: '<json url>', skin, cone, leaf: '<svg urls>', kicker, kickerHi, prompt, label }
 */
export function mountMehndi(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const [a, b] = (opts.names || []).map(initial);
  const mono = a && b ? `${a} & ${b}` : (a || '♥');

  const soundBtn = h('button', { type: 'button', class: 'mh-ctrl mh-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'mh-ctrl mh-skip' }, 'Skip');
  const img = (cls, src, w, ht) => src ? h('img', { class: cls, src, alt: '', width: String(w), height: String(ht), decoding: 'async' }) : h('span', { class: cls });

  const art = s('svg', { class: 'mh-art', viewBox: '0 0 600 600', 'aria-hidden': 'true' });
  const ink = s('g', { class: 'mh-ink' }); const guide = s('g', { class: 'mh-guide' });
  const mono$ = s('text', { x: '300', y: '318', 'text-anchor': 'middle', class: 'mh-mono' });
  art.append(guide, ink, mono$);
  const motif = fetch(o.motif).then(r => r.ok ? r.json() : null).catch(() => null).then(m => {
    if (!m) return null;
    for (const st of m.strokes) {
      guide.append(s('path', { d: st.d, 'stroke-width': String(st.w) }));
      ink.append(s('path', { d: st.d, 'stroke-width': String(st.w), 'data-ring': String(st.ring), class: 'mh-stroke' }));
    }
    for (const [x, y, r, ring] of m.dots) ink.append(s('circle', { cx: String(x), cy: String(y), r: String(r), 'data-ring': String(ring), class: 'mh-dot' }));
    return m;
  });

  const palm = h('button', { type: 'button', class: 'mh-palm', 'aria-label': o.prompt || 'Draw the mehndi' },
    img('mh-skin', o.skin, 600, 600), art,
    h('span', { class: 'mh-orbit', 'aria-hidden': 'true' }, img('mh-cone', o.cone, 120, 230)));

  const overlay = h('div', { class: 'env mh', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: bridal mehndi with our initials hidden in it' },
    h('div', { class: 'mh-leaves', 'aria-hidden': 'true' }),
    h('div', { class: 'mh-plaque' },
      o.kickerHi ? h('span', { class: 'mh-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'mh-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'mh-stage' }, palm),
    h('p', { class: 'mh-prompt' }, h('span', { class: 'mh-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to draw the mehndi'),
    h('div', { class: 'mh-ctrls' }, soundBtn, skip));
  if (o.leaf) overlay.style.setProperty('--mh-leaf', `url("${o.leaf}")`);

  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  return Promise.all([loadCss(CSS), motif]).then(() => new Promise(resolve => {
    document.documentElement.classList.add('env-lock');
    document.body.append(overlay);
    requestAnimationFrame(() => palm.focus({ preventScroll: true, focusVisible: false }));
    // each stroke hidden by its own dash: offset = length, drawn by moving the offset to 0
    const strokes = [...ink.querySelectorAll('.mh-stroke')];
    strokes.forEach(p => { let len = 0; try { len = p.getTotalLength(); } catch { /* no layout */ } len = Math.ceil(len || 2000) + 2; p.style.strokeDasharray = `${len} ${len}`; p.style.strokeDashoffset = String(len); });
    let started = false, closed = false;
    const timers = [];
    const set = c => overlay.classList.add('s-' + c);
    const finish = fast => {
      if (closed) return; closed = true;
      timers.forEach(clearTimeout);
      set('done'); document.documentElement.classList.remove('env-lock');
      setTimeout(() => { overlay.remove(); resolve(); }, fast ? 250 : 520);
    };
    const open = () => {
      if (started) return; started = true;
      music?.start();                                    // same user gesture
      mono$.textContent = mono;
      if (reduce()) { strokes.forEach(p => { p.style.strokeDashoffset = '0'; }); set('drawn'); set('mono'); timers.push(setTimeout(() => set('fade'), 1400)); timers.push(setTimeout(() => finish(false), 2000)); return; }
      set('draw');                                       // the cone circles the palm
      const inRing = {};
      strokes.forEach(p => { const r = +p.dataset.ring; const k = inRing[r] = (inRing[r] || 0) + 1;
        p.style.transition = `stroke-dashoffset ${STROKE_MS}ms ease-out ${r * RING_MS + Math.min(k * 6, 260)}ms`; });
      ink.querySelectorAll('.mh-dot').forEach(d => { d.style.transitionDelay = `${+d.dataset.ring * RING_MS + STROKE_MS}ms`; });
      requestAnimationFrame(() => requestAnimationFrame(() => { strokes.forEach(p => { p.style.strokeDashoffset = '0'; }); set('drawn'); }));
      const end = 6 * RING_MS + STROKE_MS;
      timers.push(setTimeout(() => set('mono'), end + 100));      // the initials hidden at the centre appear
      timers.push(setTimeout(() => set('lift'), end + 1500));     // the palm lifts away
      timers.push(setTimeout(() => finish(false), end + 2150));
    };
    palm.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.mh-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
