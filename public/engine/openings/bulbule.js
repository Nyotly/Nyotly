// NYOTLY Invitation Engine — "Bulbule" opening: a baby's welcome told with bath-time bubbles.
// Closed: a pastel bathroom with a clawfoot tub heaped with foam and a rubber duck floating in it. A plaque carries the
// kicker (never the name). Tap (or Enter / Space) → the foam puffs up, small bubbles drift into the air, then one bubble
// per letter of the baby's name rises from the tub and settles into a row that spells it; the line below the name
// appears, the duck gives a wiggle, and the bathroom lifts away to the invitation. Music starts in the same tap.
// Skip · Escape · reduced motion (shown with the name already spelt, then a fade). The room, tub, duck and front foam
// are full-stage layers drawn in their final place (scripts/art/bulbule_bath.py); the letter bubbles are HTML so any
// name fits. Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/bulbule.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

// Split a name into what a reader sees as letters (so a Devanagari conjunct stays in one bubble).
function letters(s) {
  if (typeof Intl !== 'undefined' && Intl.Segmenter) return [...new Intl.Segmenter(undefined, { granularity: 'grapheme' }).segment(s)].map(x => x.segment);
  return [...s];
}

/**
 * opts: { config, music, names, content }
 * config.opening: { type: 'bulbule', room, duck, foam, bubble: '<svg url>', kicker, kickerHi, nameKick, prompt, label }
 */
export function mountBulbule(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const name = String(opts.names?.[0] || '').trim();
  const line = String(opts.content?.cover?.subtitle || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'bb-ctrl bb-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'bb-ctrl bb-skip' }, 'Skip');
  const layer = (cls, src) => src ? h('img', { class: 'bb-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' }) : h('span', { class: 'bb-l ' + cls });

  const word = h('div', { class: 'bb-word', 'aria-hidden': 'true' });
  const kickEl = h('span', { class: 'bb-nkick', text: o.nameKick || 'Say hello to' }), lineEl = h('span', { class: 'bb-line' });
  const caption = h('div', { class: 'bb-cap', 'aria-hidden': 'true' }, kickEl, word, lineEl);
  const air = h('div', { class: 'bb-air', 'aria-hidden': 'true' },
    ...[[22, 0, 5], [34, 300, 3.5], [47, 120, 6], [58, 520, 4], [66, 220, 5.5], [76, 640, 3.5], [40, 820, 4.5], [70, 960, 5], [28, 1100, 3.5], [54, 1240, 4]]
      .map(([x, d, s]) => h('i', { style: `--x:${x}%;--dl:${d}ms;--z:${s}cqw` })));
  const tap = h('button', { type: 'button', class: 'bb-tap', 'aria-label': o.prompt || 'Blow the bubbles' });

  const overlay = h('div', { class: 'env bb', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: bath-time bubbles for a new baby' },
    h('div', { class: 'bb-plaque' },
      o.kickerHi ? h('span', { class: 'bb-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'bb-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'bb-stage' },
      layer('bb-room', o.room), air, layer('bb-duck', o.duck), layer('bb-foam', o.foam), caption, tap),
    h('p', { class: 'bb-prompt' }, h('span', { class: 'bb-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to blow the bubbles'),
    h('div', { class: 'bb-ctrls' }, soundBtn, skip));
  if (o.bubble) overlay.style.setProperty('--bb-img', `url("${o.bubble}")`);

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
      // the name exists only once the guest taps: one bubble per letter, each starting low in the foam
      const ls = letters(name), n = Math.max(1, ls.length), step = Math.min(220, Math.round(1500 / n));
      word.style.setProperty('--n', String(n));
      ls.forEach((ch, i) => {
        const sp = h('span', { class: ch.trim() ? 'bb-b' : 'bb-b bb-gap', text: ch });
        const mid = (i - (n - 1) / 2) / Math.max(1, (n - 1) / 2);   // -1 .. 1 across the row
        sp.style.cssText = `--sx:${(-mid * 22 + ((i * 37) % 11) - 5).toFixed(1)}cqw;--d:${400 + i * step}ms;--w:${(i % 2 ? -1 : 1) * (3 + (i % 3))}cqw`;
        word.append(sp);
      });
      lineEl.textContent = line;
      if (reduce()) { set('set'); at(2800, 'fade'); timers.push(setTimeout(() => finish(false), 3400)); return; }
      set('pop');                                       // the foam puffs, small bubbles drift up, the letters rise (CSS delays)
      const spelt = 400 + (n - 1) * step + 1200;
      at(spelt, 'name');                                // the line below the name appears and the duck wiggles
      at(spelt + 2300, 'lift');
      timers.push(setTimeout(() => finish(false), spelt + 2900));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.bb-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
