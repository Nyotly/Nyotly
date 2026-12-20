// NYOTLY Invitation Engine — "Vinyl" opening: a long-playing record to put on.
// Closed: on a walnut table lies a record sleeve with a sunburst on it (a kicker on its band, never the names), the
// black disc peeking out of its open side. Tap (or Enter / Space) → the sleeve slides away and the record comes to the
// middle, the tonearm swings in and sets down, the record spins with the kicker on its label, then lifts towards you
// and the invitation is underneath. Music starts in the same tap.
// Skip · Escape · reduced motion (no spin: the deck fades). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/vinyl.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(s => s.href && s.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, dateText, content, motion }
 * config.opening: { type: 'vinyl', sleeve, record, arm: '<svg urls>', kicker, kickerHi, side, prompt, label }
 */
export function mountVinyl(opts) {
  const { config, music } = opts;
  const o = config.opening || {};

  const soundBtn = h('button', { type: 'button', class: 'vy-ctrl vy-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'vy-ctrl vy-skip' }, 'Skip');
  const img = (cls, src, w, ht) => src ? h('img', { class: cls, src, alt: '', width: String(w), height: String(ht), decoding: 'async' }) : h('span', { class: cls });

  const deck = h('button', { type: 'button', class: 'vy-deck', 'aria-label': o.prompt || 'Play the record' },
    h('span', { class: 'vy-record', 'aria-hidden': 'true' },
      h('span', { class: 'vy-disc' }, img('vy-vinyl', o.record, 800, 800),
        h('span', { class: 'vy-lbl' },
          h('b', { class: 'vy-side', text: o.side || 'Side A' }),
          o.kickerHi ? h('span', { class: 'vy-lhi', lang: 'hi', text: o.kickerHi }) : null)),
      h('span', { class: 'vy-sheen' })),
    h('span', { class: 'vy-arm', 'aria-hidden': 'true' }, img('vy-armimg', o.arm, 200, 560)),
    h('span', { class: 'vy-sleeve', 'aria-hidden': 'true' }, img('vy-cover', o.sleeve, 800, 800),
      h('span', { class: 'vy-band' },
        o.kickerHi ? h('span', { class: 'vy-hi', lang: 'hi', text: o.kickerHi }) : null,
        h('b', { class: 'vy-kick', text: o.kicker || 'An invitation' }),
        h('span', { class: 'vy-rpm', text: '33⅓' }))));

  const overlay = h('div', { class: 'env vy', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a record to play' },
    h('div', { class: 'vy-stage' }, deck),
    h('p', { class: 'vy-prompt' }, h('span', { class: 'vy-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to play'),
    h('div', { class: 'vy-ctrls' }, soundBtn, skip));

  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  return loadCss(CSS).then(() => new Promise(resolve => {
    document.documentElement.classList.add('env-lock');
    document.body.append(overlay);
    requestAnimationFrame(() => deck.focus({ preventScroll: true, focusVisible: false }));
    let started = false, closed = false;
    const timers = [];
    const set = s => overlay.classList.add('s-' + s);
    const finish = fast => {
      if (closed) return; closed = true;
      timers.forEach(clearTimeout);
      set('done'); document.documentElement.classList.remove('env-lock');
      setTimeout(() => { overlay.remove(); resolve(); }, fast ? 250 : 480);
    };
    const open = () => {
      if (started) return; started = true;
      music?.start();                                    // same user gesture
      if (reduce()) { set('fade'); timers.push(setTimeout(() => finish(false), 600)); return; }
      set('out');                                        // the sleeve slides away, the record comes to the middle
      timers.push(setTimeout(() => set('arm'), 750));    // the tonearm swings in and sets down
      timers.push(setTimeout(() => set('spin'), 1300));  // the record plays
      timers.push(setTimeout(() => set('lift'), 2900));  // and lifts towards you
      timers.push(setTimeout(() => finish(false), 3550));
    };
    deck.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.vy-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
