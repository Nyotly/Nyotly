// NYOTLY Invitation Engine — "Kitaab" opening: the closed front cover of a book (for book-layout designs).
// Closed: the cover fills the screen, cloth-bound, with a paper label (an emblem, a kicker; never the names), the
// page edges showing along the right and the spine shaded on the left. Tap (or Enter / Space) → the cover swings
// open on its spine, the first page of the invitation is already lying underneath, and the cover is gone.
// Music starts in the same tap. Skip · Escape · reduced motion (the cover fades). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/kitaab.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(s => s.href && s.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, dateText, content, motion }
 * config.opening: { type: 'kitaab', cloth: '<tile url>', emblem: '<svg url>', kicker, kickerHi, prompt, label, openMs }
 */
export function mountKitaab(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const openMs = Math.max(700, Math.min(2000, o.openMs || 1250));

  const soundBtn = h('button', { type: 'button', class: 'kb-ctrl kb-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'kb-ctrl kb-skip' }, 'Skip');
  const cover = h('button', { type: 'button', class: 'kb-cover', style: o.cloth ? `--cloth:url("${o.cloth}")` : null, 'aria-label': o.prompt || 'Open the book' },
    h('span', { class: 'kb-spine', 'aria-hidden': 'true' }),
    h('span', { class: 'kb-label', 'aria-hidden': 'true' },
      o.emblem ? h('img', { class: 'kb-emblem', src: o.emblem, alt: '', width: '240', height: '220', decoding: 'async' }) : null,
      o.kickerHi ? h('span', { class: 'kb-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'kb-kick', text: o.kicker || 'An invitation' })),
    h('span', { class: 'kb-sheen', 'aria-hidden': 'true' }));

  const overlay = h('div', { class: 'env kb', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a book to open', style: `--open:${openMs}ms` },
    h('div', { class: 'kb-edges', 'aria-hidden': 'true' }),
    cover,
    h('p', { class: 'kb-prompt' }, h('span', { class: 'kb-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to open the book'),
    h('div', { class: 'kb-ctrls' }, soundBtn, skip));

  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  return loadCss(CSS).then(() => new Promise(resolve => {
    document.documentElement.classList.add('env-lock');
    document.body.append(overlay);
    requestAnimationFrame(() => cover.focus({ preventScroll: true, focusVisible: false }));
    let started = false, closed = false;
    const timers = [];
    const set = s => overlay.classList.add('s-' + s);
    const finish = fast => {
      if (closed) return; closed = true;
      timers.forEach(clearTimeout);
      set('done'); document.documentElement.classList.remove('env-lock');
      setTimeout(() => { overlay.remove(); resolve(); }, fast ? 250 : 420);
    };
    const open = () => {
      if (started) return; started = true;
      music?.start();                                   // same user gesture
      if (reduce()) { set('fade'); timers.push(setTimeout(() => finish(false), 500)); return; }
      set('press');                                     // the cover lifts a little at its edge
      timers.push(setTimeout(() => set('open'), 140));  // and swings open on its spine
      timers.push(setTimeout(() => finish(false), 140 + openMs));
    };
    cover.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.kb-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
