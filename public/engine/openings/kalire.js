// NYOTLY Invitation Engine — "Kalire" opening: a Punjabi wedding told through the chooda ceremony. The bride's maternal
// uncles give her red and ivory bangles and her friends tie golden kaleere to them; she shakes the kaleere over the
// unmarried girls, and whoever a piece falls on is said to marry next. A band of bangles runs across the top of a
// maroon phulkari with three golden kaleere hanging from it and one gold leaf loose at the bottom of the middle one. A
// plaque above the stage carries the kicker; a card waits below. Tap (or Enter / Space) → the kaleere swing, the leaf
// comes loose and falls onto the card ("it fell on you"), and the card shows the couple's names and the date (filled
// in only now); the phulkari gives way to the invitation. Music starts in the same tap. Skip · Escape · reduced motion
// (shown with the leaf on the card and the names, then a fade). Every layer is a full-stage picture drawn in its final
// place (scripts/art/kalire_chooda.py). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/kalire.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, dateText }
 * config.opening: { type: 'kalire', bg, chooda, left, centre, right, leaf, kicker, kickerHi, kickerLang, cardHi, cardKick, fellLine, prompt, label }
 */
export function mountKalire(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const names = (opts.names || []).map(n => String(n || '').trim()).filter(Boolean).join(' & ');
  const when = String(opts.dateText || '').trim();
  const lang = o.kickerLang || 'hi';

  const soundBtn = h('button', { type: 'button', class: 'kl-ctrl kl-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'kl-ctrl kl-skip' }, 'Skip');
  const layer = (cls, src) => src ? h('img', { class: 'kl-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' }) : h('span', { class: 'kl-l ' + cls });

  const nameEl = h('b', { class: 'kl-names' }), whenEl = h('span', { class: 'kl-when' });
  const card = h('div', { class: 'kl-card', 'aria-hidden': 'true' },
    h('div', { class: 'kl-cpre' }, o.cardHi ? h('span', { class: 'kl-chi', lang, text: o.cardHi }) : null, h('span', { class: 'kl-ckick', text: o.cardKick || 'The chooda ceremony' })),
    h('div', { class: 'kl-cpost' }, h('span', { class: 'kl-fell', text: o.fellLine || 'It fell on you. You’re next!' }), h('span', { class: 'kl-ckick', text: o.cardKick || 'The chooda ceremony' }), nameEl, whenEl));
  const leaf = h('span', { class: 'kl-leafw' }, layer('kl-leaf', o.leaf));
  const tap = h('button', { type: 'button', class: 'kl-tap', 'aria-label': o.prompt || 'Shake the kaleere' });

  const overlay = h('div', { class: 'env kl', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: the kaleere of the chooda ceremony' },
    h('div', { class: 'kl-plaque' },
      o.kickerHi ? h('span', { class: 'kl-hi', lang, text: o.kickerHi }) : null,
      h('b', { class: 'kl-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'kl-stage' }, layer('kl-bg', o.bg), card,
      layer('kl-k kl-kl', o.left), layer('kl-k kl-kc', o.centre), layer('kl-k kl-kr', o.right), layer('kl-chooda', o.chooda), leaf, tap),
    h('p', { class: 'kl-prompt' }, h('span', { class: 'kl-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to shake the kaleere'),
    h('div', { class: 'kl-ctrls' }, soundBtn, skip));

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
      nameEl.style.setProperty('--k', String(Math.min(1, 14 / Math.max(1, [...names].length))));
      if (reduce()) { set('set'); at(3000, 'fade'); timers.push(setTimeout(() => finish(false), 3600)); return; }
      set('shake');                                     // the kaleere swing; the leaf comes loose and falls onto the card
      at(1700, 'name');                                 // it fell on you: the names and the date
      at(6300, 'lift');
      timers.push(setTimeout(() => finish(false), 6900));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.kl-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
