// NYOTLY Invitation Engine — "Lekh" opening: a Chhathi, the sixth night after a baby is born, when the family leaves a pen,
// ink and a blank book by the child so that Vidhata can come and write the child's fortune. At night, by a clay diya,
// a red bahi rests closed on a carved wooden rehal, a reed pen stands in a brass inkpot, aripan on the floor and the moon
// in the window. A plaque above the stage carries the kicker. Tap (or Enter / Space) → the diya brightens, the book
// opens, the pen writes four lines of fortune on the left page and then the child's name on the right (filled in only
// now), with the date; the room gives way to the invitation. Music starts in the same tap. Skip · Escape · reduced
// motion (shown open and written, then a fade). Every layer is a full-stage picture drawn in its final place
// (scripts/art/lekh_chhathi.py). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/lekh.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, dateText }
 * config.opening: { type: 'lekh', room, pageLeft, pageRight, cover, script, pen, inkpot, flame, glow, kicker, kickerHi, pageHi, pageKick, prompt, label }
 */
export function mountLekh(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const names = (opts.names || []).map(n => String(n || '').trim()).filter(Boolean).join(' & ');
  const when = String(opts.dateText || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'lk-ctrl lk-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'lk-ctrl lk-skip' }, 'Skip');
  const layer = (cls, src) => src ? h('img', { class: 'lk-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' }) : h('span', { class: 'lk-l ' + cls });

  const veil = h('div', { class: 'lk-veil', 'aria-hidden': 'true' }, h('i', { class: 'lk-slab' }), h('i', { class: 'lk-slab' }), h('i', { class: 'lk-slab' }), h('i', { class: 'lk-slab' }));
  const nameEl = h('b', { class: 'lk-name' }), whenEl = h('span', { class: 'lk-when' });
  const page = h('div', { class: 'lk-page', 'aria-hidden': 'true' },
    o.pageHi ? h('span', { class: 'lk-phi', lang: 'hi', text: o.pageHi }) : null,
    h('span', { class: 'lk-pkick', text: o.pageKick || 'The sixth night' }), nameEl, whenEl);
  const pen = h('span', { class: 'lk-pen' }, layer('lk-penimg', o.pen));
  const tap = h('button', { type: 'button', class: 'lk-tap', 'aria-label': o.prompt || 'Open the book' });

  const overlay = h('div', { class: 'env lk', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a book for the sixth night' },
    h('div', { class: 'lk-plaque' },
      o.kickerHi ? h('span', { class: 'lk-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'lk-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'lk-stage' },
      layer('lk-room', o.room), layer('lk-left', o.pageLeft), layer('lk-right', o.pageRight), layer('lk-script', o.script), veil, page,
      layer('lk-cover', o.cover), pen, layer('lk-ink', o.inkpot), layer('lk-glow', o.glow), layer('lk-flame', o.flame), tap),
    h('p', { class: 'lk-prompt' }, h('span', { class: 'lk-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to open the book'),
    h('div', { class: 'lk-ctrls' }, soundBtn, skip));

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
      nameEl.style.setProperty('--k', String(Math.min(1, 7 / Math.max(1, [...names].length))));
      if (reduce()) { set('set'); at(2800, 'fade'); timers.push(setTimeout(() => finish(false), 3400)); return; }
      set('open');                                      // the diya brightens and the book opens
      at(1100, 'write');                                // the pen writes four lines, then goes to the right page
      at(4700, 'name');                                 // the name and the date on the right page
      at(8000, 'lift');
      timers.push(setTimeout(() => finish(false), 8600));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.lk-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
