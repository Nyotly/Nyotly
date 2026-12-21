// NYOTLY Invitation Engine — "Saamaan" opening: the first moving box opened in a new home.
// Closed: a sunny, still-empty room with a window, a curtain and a monstera; a stack of kraft moving boxes, the top one
// taped shut, a small open box on the floor beside it and a string of fairy lights not yet switched on. A plaque carries
// the kicker (never the names). Tap (or Enter / Space) → the tape peels off, the flaps spring open, a kraft label rises out
// of the box with the family's names ("Handle with love"), a cat pops its head out of the small box and the fairy lights
// come on; then the room lifts away to the invitation. Music starts in the same tap. Skip · Escape · reduced motion (shown
// open with the label, then a fade). Every layer is drawn at stage size (400 x 600, scripts/art/saamaan_boxes.py) so they
// stack exactly; only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/saamaan.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, content }
 * config.opening: { type: 'saamaan', room, back, flaps, front, flap, lid, tape, cat, boxC, wire, glow: '<svg urls>',
 *                   kicker, kickerHi, labelKick, prompt, label }
 */
export function mountSaamaan(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const names = (opts.names || []).map(n => String(n || '').trim()).filter(Boolean).join(' & ');
  const line = String(opts.content?.cover?.subtitle || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'sm-ctrl sm-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'sm-ctrl sm-skip' }, 'Skip');
  const layer = (cls, src) => src ? h('img', { class: 'sm-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' }) : h('span', { class: 'sm-l ' + cls });

  const nameEl = h('b', { class: 'sm-names' }), lineEl = h('span', { class: 'sm-line' });
  const card = h('div', { class: 'sm-card', 'aria-hidden': 'true' }, h('i', { class: 'sm-hole' }), h('span', { class: 'sm-stamp', text: o.labelKick || 'Handle with love' }), nameEl, lineEl);
  const tap = h('button', { type: 'button', class: 'sm-tap', 'aria-label': o.prompt || 'Open the first box' });

  const overlay = h('div', { class: 'env sm', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: the first box in a new home' },
    h('div', { class: 'sm-plaque' },
      o.kickerHi ? h('span', { class: 'sm-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'sm-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'sm-stage' },
      layer('sm-room', o.room), layer('sm-back', o.back), layer('sm-flaps', o.flaps),
      h('div', { class: 'sm-rise' }, card),
      layer('sm-front', o.front), layer('sm-flap', o.flap), layer('sm-lid', o.lid), layer('sm-tape', o.tape),
      layer('sm-cat', o.cat), layer('sm-boxc', o.boxC), layer('sm-wire', o.wire), layer('sm-glow', o.glow), tap),
    h('p', { class: 'sm-prompt' }, h('span', { class: 'sm-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to open the first box'),
    h('div', { class: 'sm-ctrls' }, soundBtn, skip));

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
      nameEl.textContent = names; lineEl.textContent = line;   // the names exist only once the guest taps
      nameEl.style.setProperty('--k', String(Math.min(1, 13 / Math.max(1, [...names].length))));
      if (reduce()) { set('set'); at(2800, 'fade'); timers.push(setTimeout(() => finish(false), 3400)); return; }
      set('peel');                                      // the tape comes off
      at(520, 'open');                                  // the flaps spring open
      at(1050, 'rise');                                 // the label rises out of the box
      at(2000, 'cat');                                  // the cat looks out of the small box
      at(2350, 'lights');                               // the fairy lights run across the wall
      at(3000, 'glow');                                 // and come on
      at(5800, 'lift');
      timers.push(setTimeout(() => finish(false), 6400));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.sm-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
