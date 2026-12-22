// NYOTLY Invitation Engine — "Naya Pata" opening: a housewarming told as a new address on a hand-drawn city map. A folded
// paper map with blocks, roads, a river, a park, a temple, a school, a market and a compass; a little moving truck waits
// at the old place. A plaque above the stage carries the kicker. Tap (or Enter / Space) → the truck drives to the new home
// along the roads, leaving a dotted trail; a red pin with a house in it drops on the new address with a ripple, and an
// address card on the map shows the family's names and the date (filled in only now); the map gives way to the
// invitation. Music starts in the same tap. Skip · Escape · reduced motion (shown arrived, with the card, then a fade).
// Every layer is a full-stage picture drawn in its final place (scripts/art/naya_pata_map.py). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/nayapata.css';
const ROUTE = [[40, 390], [210, 390], [210, 260], [320, 260], [320, 150]];   // the truck's way along the roads (stage units)
const DRIVE = 2800;

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

function trail(step = 13) {   // dots along the route, each with the moment the truck passes it
  const segs = ROUTE.slice(1).map((p, i) => [ROUTE[i], p]);
  const total = segs.reduce((a, [p, q]) => a + Math.hypot(q[0] - p[0], q[1] - p[1]), 0);
  const out = []; let run = 0;
  for (const [p, q] of segs) {
    const L = Math.hypot(q[0] - p[0], q[1] - p[1]), n = Math.floor(L / step);
    for (let k = 0; k < n; k++) { if (run || k) out.push([p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n, (run + L * k / n) / total * DRIVE]); }
    run += L;
  }
  return out;
}

/**
 * opts: { config, music, names, dateText }
 * config.opening: { type: 'nayapata', map, truck, pin, card, kicker, kickerHi, cardHi, cardKick, prompt, label }
 */
export function mountNayapata(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const names = (opts.names || []).map(n => String(n || '').trim()).filter(Boolean).join(' & ');
  const when = String(opts.dateText || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'np-ctrl np-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'np-ctrl np-skip' }, 'Skip');
  const layer = (cls, src) => src ? h('img', { class: 'np-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' }) : h('span', { class: 'np-l ' + cls });

  const dots = h('div', { class: 'np-dots', 'aria-hidden': 'true' },
    ...trail().map(([x, y, t]) => h('i', { style: `left:${x / 4}%;top:${y / 6}%;--dl:${Math.round(t)}ms` })));
  const nameEl = h('b', { class: 'np-names' }), whenEl = h('span', { class: 'np-when' });
  const card = h('div', { class: 'np-card', 'aria-hidden': 'true' },
    h('div', { class: 'np-cpre' }, o.cardHi ? h('span', { class: 'np-chi', lang: 'hi', text: o.cardHi }) : null, h('span', { class: 'np-ckick', text: o.cardKick || 'Our new address' })),
    h('div', { class: 'np-cpost' }, h('span', { class: 'np-ckick', text: o.cardKick || 'Our new address' }), nameEl, whenEl));
  const ripple = h('span', { class: 'np-ripple', 'aria-hidden': 'true' });
  const tap = h('button', { type: 'button', class: 'np-tap', 'aria-label': o.prompt || 'Drive to the new home' });

  const overlay = h('div', { class: 'env np', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a new address on the city map' },
    h('div', { class: 'np-plaque' },
      o.kickerHi ? h('span', { class: 'np-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'np-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'np-stage' }, layer('np-map', o.map), dots, layer('np-truck', o.truck), ripple, layer('np-pin', o.pin), layer('np-cardimg', o.card), card, tap),
    h('p', { class: 'np-prompt' }, h('span', { class: 'np-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to drive to the new home'),
    h('div', { class: 'np-ctrls' }, soundBtn, skip));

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
      set('drive');                                     // the truck drives the route, leaving dots
      at(DRIVE + 100, 'pin');                           // the pin drops on the new home
      at(DRIVE + 700, 'name');                          // the card shows the names and the date
      at(DRIVE + 4400, 'lift');
      timers.push(setTimeout(() => finish(false), DRIVE + 5000));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.np-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
