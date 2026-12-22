// NYOTLY Invitation Engine — "Gathri" opening: a birthday told as a gift bundle. A square of red bandhani cloth, its four
// corners folded in and knotted in the middle, sits on an indigo dhurrie. A plaque above the stage carries the kicker.
// Tap (or Enter / Space) → the knot comes undone and the four corners fall open one after another, and inside lie a
// birthday card with the birthday person's name and the date (filled in only now), marigolds, a wooden lattu and a few
// toffees; confetti flies; the bundle gives way to the invitation. Music starts in the same tap.
// Skip · Escape · reduced motion (shown open with the name, then a fade). Every layer is a full-stage picture drawn in
// its final place (scripts/art/gathri_bundle.py). Only transform and opacity move (the corners turn in 3D about their edges).
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/gathri.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, dateText }
 * config.opening: { type: 'gathri', base, flaps: { top, right, bottom, left }, knot, kicker, kickerHi, cardHi, cardKick, prompt, label }
 */
export function mountGathri(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const names = (opts.names || []).map(n => String(n || '').trim()).filter(Boolean).join(' & ');
  const when = String(opts.dateText || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'gt-ctrl gt-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'gt-ctrl gt-skip' }, 'Skip');
  const layer = (cls, src) => src ? h('img', { class: 'gt-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' }) : h('span', { class: 'gt-l ' + cls });

  const fl = o.flaps || {};
  const flaps = ['top', 'right', 'bottom', 'left'].map((k, i) => { const el = layer('gt-flap gt-f-' + k, fl[k]); el.style.setProperty('--d', `${400 + i * 250}ms`); return el; });
  const nameEl = h('b', { class: 'gt-name' }), whenEl = h('span', { class: 'gt-when' });
  const card = h('div', { class: 'gt-card', 'aria-hidden': 'true' },
    o.cardHi ? h('span', { class: 'gt-chi', lang: 'hi', text: o.cardHi }) : null,
    h('span', { class: 'gt-ckick', text: o.cardKick || 'Happy birthday' }), nameEl, whenEl);
  const confetti = h('div', { class: 'gt-conf', 'aria-hidden': 'true' },
    ...Array.from({ length: 16 }, (_, i) => { const a = i / 16 * Math.PI * 2; return h('i', { style: `--tx:${Math.round(Math.cos(a) * 44)}cqw;--ty:${Math.round(Math.sin(a) * 52 + 18)}cqw;--r:${(i * 67) % 360}deg;--dl:${(i % 4) * 60}ms;--c:${['#F6C21C', '#2F6DB5', '#3E7A34', '#FFF4E0', '#F29A1D'][i % 5]}` }); }));
  const tap = h('button', { type: 'button', class: 'gt-tap', 'aria-label': o.prompt || 'Untie the bundle' });

  const overlay = h('div', { class: 'env gt', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a gift bundle to untie' },
    h('div', { class: 'gt-plaque' },
      o.kickerHi ? h('span', { class: 'gt-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'gt-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'gt-stage' }, layer('gt-base', o.base), card, ...flaps, layer('gt-knot', o.knot), confetti, tap),
    h('p', { class: 'gt-prompt' }, h('span', { class: 'gt-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to untie the bundle'),
    h('div', { class: 'gt-ctrls' }, soundBtn, skip));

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
      nameEl.textContent = names; whenEl.textContent = when;   // the name exists only once the guest taps
      nameEl.style.setProperty('--k', String(Math.min(1, 10 / Math.max(1, [...names].length))));
      if (reduce()) { set('set'); at(2800, 'fade'); timers.push(setTimeout(() => finish(false), 3400)); return; }
      set('untie');                                     // the knot comes undone; the corners fall open one by one (CSS delays)
      at(1900, 'card');                                 // the card with the name, and confetti
      at(6400, 'lift');
      timers.push(setTimeout(() => finish(false), 7000));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.gt-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
