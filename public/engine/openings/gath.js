// NYOTLY Invitation Engine — "Gath" opening: the gathbandhan, the knot that ties the bride's chunri to the groom's patka.
// Closed: on maroon silk with a quiet zari jaal, the end of a red bandhani chunri reaches in from one corner and the end
// of a cream-gold patka from the other, not yet touching. A plaque carries the kicker (never the names).
// Tap (or Enter / Space) → the two cloths come together, the knot is tied (a coin, a betel nut, rice and durva in it),
// a gold medallion with the couple's initials drops from it on a red thread, rice and petals fall, and the knot lifts
// away to the invitation. Music starts in the same tap. Skip · Escape · reduced motion (shown tied, then a fade).
// Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/gath.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names }
 * config.opening: { type: 'gath', chunri, patka, knot, jaal: '<svg urls>', kicker, kickerHi, prompt, label }
 */
export function mountGath(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const initial = s => (String(s || '').trim()[0] || '').toUpperCase();
  const mono = [initial(opts.names?.[0]), initial(opts.names?.[1])].filter(Boolean).join(' & ') || '♥';

  const soundBtn = h('button', { type: 'button', class: 'gt-ctrl gt-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'gt-ctrl gt-skip' }, 'Skip');
  const img = (cls, src, w, ht) => src ? h('img', { class: cls, src, alt: '', width: String(w), height: String(ht), decoding: 'async' }) : h('span', { class: cls });

  const medal = h('span', { class: 'gt-medal', 'aria-hidden': 'true' }, h('span', { class: 'gt-thread' }), h('span', { class: 'gt-disc' }, h('b', { class: 'gt-mono' })));
  const tie = h('button', { type: 'button', class: 'gt-tie', 'aria-label': o.prompt || 'Tie the knot' });
  const shower = h('span', { class: 'gt-shower', 'aria-hidden': 'true' },
    ...Array.from({ length: 16 }, (_, i) => h('i', { class: i % 3 ? 'gt-rice' : 'gt-petal', style: `--i:${i}` })));

  const overlay = h('div', { class: 'env gt', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: the knot that ties two families' },
    h('div', { class: 'gt-plaque' },
      o.kickerHi ? h('span', { class: 'gt-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'gt-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'gt-stage' },
      img('gt-cloth gt-chunri', o.chunri, 700, 150), img('gt-cloth gt-patka', o.patka, 700, 150),
      h('span', { class: 'gt-glow', 'aria-hidden': 'true' }),
      medal, img('gt-knot', o.knot, 240, 220), tie, shower),
    h('p', { class: 'gt-prompt' }, h('span', { class: 'gt-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to tie the knot'),
    h('div', { class: 'gt-ctrls' }, soundBtn, skip));
  if (o.jaal) overlay.style.setProperty('--gt-jaal', `url("${o.jaal}")`);

  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  return loadCss(CSS).then(() => new Promise(resolve => {
    document.documentElement.classList.add('env-lock');
    document.body.append(overlay);
    requestAnimationFrame(() => tie.focus({ preventScroll: true, focusVisible: false }));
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
      medal.querySelector('.gt-mono').textContent = mono;   // the initials exist only once the guest taps
      if (reduce()) { set('tied'); at(1800, 'fade'); timers.push(setTimeout(() => finish(false), 2400)); return; }
      set('draw');                                      // the two cloths come together
      at(1150, 'knot');                                 // the knot is tied
      at(1750, 'mono');                                 // the medallion drops with the initials
      at(2250, 'shower');                               // rice and petals
      at(3900, 'lift');                                 // the knot lifts away
      timers.push(setTimeout(() => finish(false), 4550));
    };
    tie.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.gt-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
