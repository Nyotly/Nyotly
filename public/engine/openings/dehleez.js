// NYOTLY Invitation Engine — "Dehleez" opening: the guests' shoes pile up at the door of a new home.
// Closed: a teak front door under a marigold toran in a sage corridor, a rangoli in front of the threshold, a doormat, two
// unlit diyas on the step and a blank brass nameplate on the wall. A plaque carries the kicker (never the names). Tap (or
// Enter / Space) → the diyas light, the door swings open on a warm, lamp-lit room, light spills onto the floor, pairs of
// shoes arrive one after another outside the door (kolhapuris, sneakers, heels, juttis, a child's sandals), the nameplate
// gets its names and the invitation's words appear on the wall above; then the doorway lifts away to the invitation.
// Music starts in the same tap. Skip · Escape · reduced motion (shown open, with the shoes and the names, then a fade).
// Layers are full-stage pictures (scripts/art/dehleez_door.py); only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/dehleez.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, content }
 * config.opening: { type: 'dehleez', scene, interior, door, toran, spill, flames, shoes: ['<svg url>' x6], kicker, kickerHi, sayKick, prompt, label }
 */
export function mountDehleez(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const names = (opts.names || []).map(n => String(n || '').trim()).filter(Boolean).join(' & ');

  const soundBtn = h('button', { type: 'button', class: 'dz-ctrl dz-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'dz-ctrl dz-skip' }, 'Skip');
  const layer = (cls, src, style) => src ? h('img', { class: 'dz-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async', style }) : h('span', { class: 'dz-l ' + cls });

  const shoes = (o.shoes || []).slice(0, 6).map((src, i) => layer('dz-shoe', src, `--d:${i * 220}ms`));
  const plateEl = h('b', { class: 'dz-plate', 'aria-hidden': 'true' });
  const nameEl = h('b', { class: 'dz-names' });
  const say = h('div', { class: 'dz-say', 'aria-hidden': 'true' }, h('span', { class: 'dz-skick', text: o.sayKick || 'Come home with us' }), nameEl);
  const tap = h('button', { type: 'button', class: 'dz-tap', 'aria-label': o.prompt || 'Open the door' });

  const overlay = h('div', { class: 'env dz', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: the front door of a new home' },
    h('div', { class: 'dz-plaque' },
      o.kickerHi ? h('span', { class: 'dz-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'dz-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'dz-stage' },
      layer('dz-scene', o.scene), layer('dz-room', o.interior), layer('dz-door', o.door), layer('dz-toran', o.toran),
      layer('dz-spill', o.spill), layer('dz-flames', o.flames), ...shoes, plateEl, say, tap),
    h('p', { class: 'dz-prompt' }, h('span', { class: 'dz-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to open the door'),
    h('div', { class: 'dz-ctrls' }, soundBtn, skip));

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
      plateEl.textContent = names; nameEl.textContent = names;   // the names exist only once the guest taps
      const n = Math.max(1, [...names].length);
      plateEl.style.setProperty('--k', String(Math.min(1, 12 / n)));
      nameEl.style.setProperty('--k', String(Math.min(1, 16 / n)));
      if (reduce()) { set('set'); at(2800, 'fade'); timers.push(setTimeout(() => finish(false), 3400)); return; }
      set('light');                                     // the diyas on the step light
      at(500, 'open');                                  // the door swings open on a lamp-lit room
      at(1200, 'shoes');                                // the guests' shoes arrive, pair by pair (CSS delays)
      at(2700, 'names');                                // the nameplate gets its names; the words appear on the wall
      at(6000, 'lift');
      timers.push(setTimeout(() => finish(false), 6600));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.dz-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
