// NYOTLY Invitation Engine — "Kanjak" opening: a Kanya Pujan, the Navratri puja at which nine little girls are welcomed
// as the Devi and fed. Seen from above, a red chunri cloth with gold dots and a gota border holds eight empty sal-leaf
// pattals round a brass thali with an unlit diya, kumkum, rice and marigolds. A plaque above the stage carries the
// kicker; a card below the plates waits with the puja's name. Tap (or Enter / Space) → the diya lights, the plates are
// served one after another (puri, halwa and kala chana, a coin and a red thread on each), and the card shows the hosts'
// names and the date (filled in only now); the cloth gives way to the invitation. Music starts in the same tap. Skip ·
// Escape · reduced motion (shown served and lit, with the card, then a fade). Artwork: scripts/art/kanjak_pattal.py.
// Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/kanjak.css';
// the eight plates in serving order (stage units, the grid of scripts/art/kanjak_pattal.py) and a little turn for each
const PLATES = [[85, 112, -12], [200, 112, 8], [315, 112, -20], [315, 232, 15], [315, 352, -6], [200, 352, 22], [85, 352, -16], [85, 232, 10]];

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, dateText }
 * config.opening: { type: 'kanjak', mat, food, flame, kicker, kickerHi, cardHi, cardKick, prompt, label }
 */
export function mountKanjak(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const names = (opts.names || []).map(n => String(n || '').trim()).filter(Boolean).join(' & ');
  const when = String(opts.dateText || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'kj-ctrl kj-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'kj-ctrl kj-skip' }, 'Skip');

  const foods = PLATES.map(([x, y, r], i) => h('span', { class: 'kj-food', style: `left:${(x - 55) / 4}%;top:${(y - 55) / 6}%;--r:${r}deg;--d:${i * 300}ms` },
    h('img', { src: o.food, alt: '', width: '110', height: '110', decoding: 'async' })));
  const nameEl = h('b', { class: 'kj-names' }), whenEl = h('span', { class: 'kj-when' });
  const card = h('div', { class: 'kj-card', 'aria-hidden': 'true' },
    h('div', { class: 'kj-cpre' }, o.cardHi ? h('span', { class: 'kj-chi', lang: 'hi', text: o.cardHi }) : null, h('span', { class: 'kj-ckick', text: o.cardKick || 'Kanya Pujan' })),
    h('div', { class: 'kj-cpost' }, h('span', { class: 'kj-ckick', text: o.cardKick || 'Kanya Pujan' }), nameEl, whenEl));
  const tap = h('button', { type: 'button', class: 'kj-tap', 'aria-label': o.prompt || 'Light the diya and serve the plates' });

  const overlay = h('div', { class: 'env kj', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: nine plates for Kanya Pujan' },
    h('div', { class: 'kj-plaque' },
      o.kickerHi ? h('span', { class: 'kj-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'kj-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'kj-stage' },
      h('img', { class: 'kj-mat', src: o.mat, alt: '', width: '400', height: '600', decoding: 'async' }),
      ...foods,
      h('img', { class: 'kj-flame', src: o.flame, alt: '', width: '40', height: '60', decoding: 'async' }),
      card, tap),
    h('p', { class: 'kj-prompt' }, h('span', { class: 'kj-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to light the diya'),
    h('div', { class: 'kj-ctrls' }, soundBtn, skip));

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
      nameEl.style.setProperty('--k', String(Math.min(1, 13 / Math.max(1, [...names].length))));
      if (reduce()) { set('set'); at(2800, 'fade'); timers.push(setTimeout(() => finish(false), 3400)); return; }
      set('light');                                     // the diya lights
      at(400, 'serve');                                 // the plates are served one after another
      at(3200, 'name');                                 // the card shows the names and the date
      at(6900, 'lift');
      timers.push(setTimeout(() => finish(false), 7500));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.kj-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
