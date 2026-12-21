// NYOTLY Invitation Engine — "Mandap" opening: the wedding canopy dressed for the evening.
// Closed: an ivory-and-gold mandap on a crimson platform under a night sky, a peach drape behind, the couple's two
// seats, unlit brass lanterns at the corners and a bare frieze. A plaque carries the kicker (never the names). Tap (or
// Enter / Space) → strings of marigolds drop from the frieze one by one, the lanterns light, rose and marigold petals
// fall, and a card with the couple's names and the date appears between the pillars; then the mandap lifts away to the
// invitation. Music starts in the same tap. Skip · Escape · reduced motion (shown dressed with the card, then a fade).
// Layers are full-stage pictures (scripts/art/mandap_strings.py); only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/mandap.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, dateText }
 * config.opening: { type: 'mandap', scene, glow, strings: ['<svg url>' x9], kicker, kickerHi, cardKick, prompt, label }
 */
export function mountMandap(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const names = (opts.names || []).map(n => String(n || '').trim()).filter(Boolean).join(' & ');
  const when = String(opts.dateText || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'md-ctrl md-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'md-ctrl md-skip' }, 'Skip');
  const layer = (cls, src, style) => src ? h('img', { class: 'md-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async', style }) : h('span', { class: 'md-l ' + cls });

  const strings = (o.strings || []).slice(0, 9).map((src, i) => layer('md-str', src, `--d:${i * 140}ms`));
  const nameEl = h('b', { class: 'md-names' }), whenEl = h('span', { class: 'md-when' });
  const card = h('div', { class: 'md-card', 'aria-hidden': 'true' }, h('span', { class: 'md-ckick', text: o.cardKick || 'Shubh Vivah' }), nameEl, whenEl);
  const petals = h('span', { class: 'md-petals', 'aria-hidden': 'true' },
    ...Array.from({ length: 20 }, (_, i) => h('i', { style: `--i:${i};--x:${(i * 37) % 100}%;--c:${['#C2185B', '#F29A1D', '#F7B733', '#E0457B'][i % 4]}` })));
  const tap = h('button', { type: 'button', class: 'md-tap', 'aria-label': o.prompt || 'Dress the mandap' });

  const overlay = h('div', { class: 'env md', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: the wedding mandap' },
    h('div', { class: 'md-plaque' },
      o.kickerHi ? h('span', { class: 'md-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'md-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'md-stage' },
      layer('md-scene', o.scene), h('div', { class: 'md-hang' }, ...strings), layer('md-glow', o.glow), petals, card, tap),
    h('p', { class: 'md-prompt' }, h('span', { class: 'md-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to dress the mandap'),
    h('div', { class: 'md-ctrls' }, soundBtn, skip));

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
      nameEl.textContent = names; whenEl.textContent = when;   // the names exist only once the guest taps
      nameEl.style.setProperty('--k', String(Math.min(1, 15 / Math.max(1, [...names].length))));
      if (reduce()) { set('set'); at(2800, 'fade'); timers.push(setTimeout(() => finish(false), 3400)); return; }
      set('dress');                                     // the marigold strings drop, one after another (CSS delays)
      at(1700, 'lamps');                                // the lanterns light
      at(1900, 'petals');                               // petals fall
      at(2300, 'card');                                 // the couple's names appear between the pillars
      at(6000, 'lift');
      timers.push(setTimeout(() => finish(false), 6600));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.md-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
