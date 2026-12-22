// NYOTLY Invitation Engine — "Dabba" opening: a birthday told as a box of mithai, seen from above on a peacock-green
// block-printed tablecloth. Closed: a rani-pink sweet-shop box with gold borders and a cream label ("मिठाई"), tied with
// red-and-white string and a bow. A plaque above the stage carries the kicker. Tap (or Enter / Space) → the string slips
// off, the lid lifts away, and inside a gold foil tray of laddoos, barfi, kaju katli, pedas and jalebis sits round a small
// card with the birthday person's name and the date; the silver leaf glints, a caption says "मुँह मीठा कीजिए · Have a
// sweet", one laddoo and one katli are lifted out, and the tray gives way to the invitation. Music starts in the same tap.
// Skip · Escape · reduced motion (shown open with the name, then a fade). Every layer is a full-stage picture drawn in its
// final place (scripts/art/dabba_mithai.py). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/dabba.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, dateText }
 * config.opening: { type: 'dabba', tray, lid, string, takenA, takenB, kicker, kickerHi, lidHi, lidKick, cardKick,
 *                   caption, captionHi, prompt, label }
 */
export function mountDabba(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const names = (opts.names || []).map(n => String(n || '').trim()).filter(Boolean).join(' & ');
  const when = String(opts.dateText || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'db-ctrl db-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'db-ctrl db-skip' }, 'Skip');
  const layer = (cls, src) => src ? h('img', { class: 'db-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' }) : h('span', { class: 'db-l ' + cls });

  const nameEl = h('b', { class: 'db-name' }), whenEl = h('span', { class: 'db-when' });
  const card = h('div', { class: 'db-card', 'aria-hidden': 'true' },
    h('span', { class: 'db-ckick', text: o.cardKick || 'Happy birthday' }), nameEl, whenEl);
  const lid = h('div', { class: 'db-lid', 'aria-hidden': 'true' },
    layer('db-lidimg', o.lid),
    h('div', { class: 'db-label' },
      o.lidHi ? h('span', { class: 'db-lhi', lang: 'hi', text: o.lidHi }) : null,
      h('span', { class: 'db-lkick', text: o.lidKick || 'Fresh for the birthday' })),
    layer('db-string', o.string));
  const cap = h('p', { class: 'db-cap', 'aria-hidden': 'true' },
    o.captionHi ? h('span', { lang: 'hi', text: o.captionHi }) : null, h('span', { text: o.caption || 'Have a sweet' }));
  const glints = h('div', { class: 'db-glints', 'aria-hidden': 'true' },
    ...[[21, 68], [35.6, 66.5], [50, 69], [78.8, 67], [20, 46], [80, 55], [30, 24], [70, 35]].map(([x, y], i) => h('i', { style: `--x:${x}%;--y:${y}%;--dl:${i * 140}ms` })));
  const tap = h('button', { type: 'button', class: 'db-tap', 'aria-label': o.prompt || 'Open the box of sweets' });

  const overlay = h('div', { class: 'env db', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a box of sweets to open' },
    h('div', { class: 'db-plaque' },
      o.kickerHi ? h('span', { class: 'db-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'db-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'db-stage' },
      layer('db-tray', o.tray), layer('db-take db-ta', o.takenA), layer('db-take db-tb', o.takenB), card, glints, lid, cap, tap),
    h('p', { class: 'db-prompt' }, h('span', { class: 'db-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to open the box'),
    h('div', { class: 'db-ctrls' }, soundBtn, skip));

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
      nameEl.textContent = names || o.fallback || ''; whenEl.textContent = when;   // the name exists only once the guest taps
      nameEl.style.setProperty('--k', String(Math.min(1, 10 / Math.max(1, [...nameEl.textContent].length))));
      if (reduce()) { set('set'); at(2800, 'fade'); timers.push(setTimeout(() => finish(false), 3400)); return; }
      set('untie');                                     // the string slips off
      at(650, 'open');                                  // the lid lifts away
      at(1700, 'shine');                                // the silver leaf glints
      at(2500, 'take');                                 // a laddoo and a katli are lifted out; the caption
      at(5600, 'lift');
      timers.push(setTimeout(() => finish(false), 6200));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.db-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
