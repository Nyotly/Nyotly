// NYOTLY Invitation Engine — "Akshar" opening: a baby's name written in rice. At a Naamkaran the name is often written
// for the first time on a brass thali of rice, traced with a gold ring.
// Closed: a thali of rice on red silk, a bowl of kumkum, marigolds and a diya, a small plaque with the kicker (never the
// name). Tap (or Enter / Space) → a gold ring traces the baby's name across the rice, letter by letter, marigold petals
// fall, then the thali lifts away and the invitation is underneath. Music starts in the same tap.
// Skip · Escape · reduced motion (the name is shown written, then a fade). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/akshar.css';
const NS = 'http://www.w3.org/2000/svg';
const s = (tag, attrs = {}, ...kids) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); e.append(...kids); return e; };

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names }
 * config.opening: { type: 'akshar', thali, ring, diya, bowl, marigold, silk: '<svg urls>', kicker, kickerHi, fallback, prompt, label }
 */
export function mountAkshar(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const name = (String(opts.names?.[0] || '').trim() || o.fallback || 'शुभ नाम').slice(0, 24);

  const soundBtn = h('button', { type: 'button', class: 'ak-ctrl ak-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'ak-ctrl ak-skip' }, 'Skip');
  const img = (cls, src, w, ht) => src ? h('img', { class: cls, src, alt: '', width: String(w), height: String(ht), decoding: 'async' }) : h('span', { class: cls });

  // the name, as a groove in the rice with a lighter edge; a mask uncovers it from left to right
  const fs = Math.min(112, Math.max(54, 600 / Math.max(3, name.length)));
  const est = Math.min(470, name.length * fs * .5);
  const textAttrs = { x: '300', y: String(300 + fs * .32), 'text-anchor': 'middle', 'font-size': String(fs), class: 'ak-name' };
  if (name.length * fs * .5 > 470) Object.assign(textAttrs, { textLength: '470', lengthAdjust: 'spacingAndGlyphs' });
  const maskId = 'akm' + Math.random().toString(36).slice(2, 7);
  const sweep = s('rect', { x: String(300 - est / 2 - 30), y: '0', width: String(est + 60), height: '600', fill: '#fff', class: 'ak-sweep' });
  const write = s('svg', { class: 'ak-write', viewBox: '0 0 600 600', 'aria-hidden': 'true' },
    s('defs', {}, s('mask', { id: maskId }, sweep)),
    s('g', { mask: `url(#${maskId})` },
      s('text', { ...textAttrs, class: 'ak-name ak-edge', dx: '-1.6', dy: '-1.6' }),
      s('text', { ...textAttrs, class: 'ak-name ak-groove' })));
  const writeName = () => write.querySelectorAll('text').forEach(t => { t.textContent = name; });   // the name exists only once the guest taps
  const ring = img('ak-ring', o.ring, 120, 110);
  ring.style.setProperty('--ak-x0', ((300 - est / 2) / 6 - 10) + '%');
  ring.style.setProperty('--ak-x1', ((300 + est / 2) / 6 - 10) + '%');

  const thali = h('button', { type: 'button', class: 'ak-thali', 'aria-label': o.prompt || 'Write the name' },
    img('ak-plate', o.thali, 600, 600), write, ring);
  const petals = h('span', { class: 'ak-petals', 'aria-hidden': 'true' }, ...Array.from({ length: 9 }, (_, i) => h('i', { style: `--i:${i}` })));

  const overlay = h('div', { class: 'env ak', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a name written in rice' },
    h('div', { class: 'ak-silk ak-silk-t', 'aria-hidden': 'true' }), h('div', { class: 'ak-silk ak-silk-b', 'aria-hidden': 'true' }),
    h('div', { class: 'ak-plaque' },
      o.kickerHi ? h('span', { class: 'ak-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'ak-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'ak-stage' },
      img('ak-bowl', o.bowl, 100, 100), img('ak-mg ak-mg1', o.marigold, 80, 80), img('ak-mg ak-mg2', o.marigold, 80, 80), img('ak-mg ak-mg3', o.marigold, 80, 80),
      thali, img('ak-diya', o.diya, 160, 120), petals),
    h('p', { class: 'ak-prompt' }, h('span', { class: 'ak-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to write the name'),
    h('div', { class: 'ak-ctrls' }, soundBtn, skip));
  if (o.silk) overlay.style.setProperty('--ak-silk', `url("${o.silk}")`);

  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  return loadCss(CSS).then(() => new Promise(resolve => {
    document.documentElement.classList.add('env-lock');
    document.body.append(overlay);
    requestAnimationFrame(() => thali.focus({ preventScroll: true, focusVisible: false }));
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
      writeName();
      if (reduce()) { set('written'); timers.push(setTimeout(() => set('fade'), 1400)); timers.push(setTimeout(() => finish(false), 2000)); return; }
      set('ring');                                       // the ring comes to the rice
      timers.push(setTimeout(() => set('write'), 350));  // and writes the name, left to right
      timers.push(setTimeout(() => set('bless'), 2350)); // marigold petals fall on it
      timers.push(setTimeout(() => set('lift'), 3500));  // the thali lifts away
      timers.push(setTimeout(() => finish(false), 4150));
    };
    thali.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.ak-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
