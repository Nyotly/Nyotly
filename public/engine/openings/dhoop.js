// NYOTLY Invitation Engine — "Dhoop" opening: an evening puja told through incense. A low wooden chowki draped in red
// cloth with a gold border stands against a deep peacock-blue wall with a faint carved arch; on it, a brass lotus stand
// with three agarbattis, a clay dish with a dhoop cone, a small brass diya and a string of jasmine. A plaque above the
// stage carries the kicker. Tap (or Enter / Space) → the incense tips and the dhoop glow, the diya lights, three ribbons
// of smoke rise and gather into a soft cloud under the arch, and the puja's name and the date appear in it; the room
// gives way to the invitation. Music starts in the same tap.
// Skip · Escape · reduced motion (shown lit with the smoke and the name, then a fade). Every layer is a full-stage picture
// drawn in its final place (scripts/art/dhoop_smoke.py). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/dhoop.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, dateText }
 * config.opening: { type: 'dhoop', room, glow, flame, wisps: [3], cloud, kicker, kickerHi, sayKick, prompt, label }
 */
export function mountDhoop(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const names = (opts.names || []).map(n => String(n || '').trim()).filter(Boolean).join(' & ');
  const when = String(opts.dateText || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'dh-ctrl dh-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'dh-ctrl dh-skip' }, 'Skip');
  const layer = (cls, src) => src ? h('img', { class: 'dh-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' }) : h('span', { class: 'dh-l ' + cls });

  const wisps = (o.wisps || []).slice(0, 3).map((src, i) => { const el = layer('dh-wisp dh-w' + (i + 1), src); el.style.setProperty('--dl', `${i * 700}ms`); return el; });
  const nameEl = h('b', { class: 'dh-name' }), whenEl = h('span', { class: 'dh-when' });
  const say = h('div', { class: 'dh-say', 'aria-hidden': 'true' },
    o.kickerHi ? h('span', { class: 'dh-shi', lang: 'hi', text: o.kickerHi }) : null,
    h('span', { class: 'dh-skick', text: o.sayKick || 'You are invited to' }), nameEl, whenEl);
  const tap = h('button', { type: 'button', class: 'dh-tap', 'aria-label': o.prompt || 'Light the incense' });

  const overlay = h('div', { class: 'env dh', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: incense lit for an evening puja' },
    h('div', { class: 'dh-plaque' }, h('b', { class: 'dh-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'dh-stage' },
      layer('dh-room', o.room), layer('dh-glow', o.glow), layer('dh-flame', o.flame), layer('dh-cloud', o.cloud), ...wisps, say, tap),
    h('p', { class: 'dh-prompt' }, h('span', { class: 'dh-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to light the incense'),
    h('div', { class: 'dh-ctrls' }, soundBtn, skip));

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
      nameEl.style.setProperty('--k', String(Math.min(1, 16 / Math.max(1, [...names].length))));
      if (reduce()) { set('set'); at(2800, 'fade'); timers.push(setTimeout(() => finish(false), 3400)); return; }
      set('lit');                                       // the tips glow and the diya lights
      at(500, 'smoke');                                 // three ribbons of smoke rise
      at(2100, 'cloud');                                // and gather under the arch
      at(2800, 'name');                                 // the puja's name appears in the smoke
      at(6800, 'lift');
      timers.push(setTimeout(() => finish(false), 7400));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.dh-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
