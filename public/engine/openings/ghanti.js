// NYOTLY Invitation Engine — "Ghanti" opening: ring the temple bell to enter (Diya Aarti, puja).
// Closed: a carved sandstone wall, a brass ghanti hanging on its chain from the top, a kicker (never the names).
// Tap (or Enter / Space) → the bell swings in a decaying arc, rings of sound spread from its mouth and a soft chime
// plays (synthesised, only when sound is on), warm light floods the stone, then the bell is drawn up out of frame and
// the wall fades to the invitation. Music starts in the same tap. Skip · Escape · reduced motion (a plain fade).
// Only transform and opacity animate.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/ghanti.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(s => s.href && s.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

// A temple-bell strike: a few inharmonic partials with long exponential decays. ~3 s, quiet, no file to download.
function chime() {
  try {
    const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
    const ac = new AC(), t = ac.currentTime, out = ac.createGain();
    out.gain.value = .16; out.connect(ac.destination);
    [[392, 1, 3.2], [784.5, .5, 2.4], [1083, .35, 1.8], [1568, .18, 1.2], [2117, .1, .8]].forEach(([f, a, d]) => {
      const o = ac.createOscillator(), g = ac.createGain();
      o.type = 'sine'; o.frequency.value = f;
      g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(a, t + .006); g.gain.exponentialRampToValueAtTime(.0001, t + d);
      o.connect(g).connect(out); o.start(t); o.stop(t + d + .05);
    });
    setTimeout(() => ac.close?.(), 3600);
  } catch { /* sound is a nicety */ }
}

/**
 * opts: { config, music, names, dateText, content, motion }
 * config.opening: { type: 'ghanti', bell: '<svg url>', kicker, kickerHi, prompt, label }
 */
export function mountGhanti(opts) {
  const { config, music } = opts;
  const o = config.opening || {};

  const soundBtn = h('button', { type: 'button', class: 'gh-ctrl gh-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'gh-ctrl gh-skip' }, 'Skip');
  const bell = h('button', { type: 'button', class: 'gh-bell', 'aria-label': o.prompt || 'Ring the bell to enter' },
    h('img', { src: o.bell, alt: '', width: '200', height: '360', decoding: 'async', draggable: 'false' }));
  const rings = h('span', { class: 'gh-rings', 'aria-hidden': 'true' }, h('i'), h('i'), h('i'));

  const overlay = h('div', { class: 'env gh', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: ring the temple bell' },
    h('div', { class: 'gh-wall', 'aria-hidden': 'true' }),
    h('div', { class: 'gh-light', 'aria-hidden': 'true' }),
    h('p', { class: 'gh-kick', 'aria-hidden': 'true' }, o.kickerHi ? h('span', { lang: 'hi', text: o.kickerHi }) : null, h('b', { text: o.kicker || 'An invitation' })),
    h('div', { class: 'gh-hang' }, bell, rings),
    h('p', { class: 'gh-prompt' }, h('span', { class: 'gh-pulse', 'aria-hidden': 'true' }), o.prompt || 'Ring the bell to enter'),
    h('div', { class: 'gh-ctrls' }, soundBtn, skip));

  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  return loadCss(CSS).then(() => new Promise(resolve => {
    document.documentElement.classList.add('env-lock');
    document.body.append(overlay);
    requestAnimationFrame(() => bell.focus({ preventScroll: true, focusVisible: false }));
    let started = false, closed = false;
    const timers = [];
    const set = s => overlay.classList.add('s-' + s);
    const finish = fast => {
      if (closed) return; closed = true;
      timers.forEach(clearTimeout);
      set('done'); document.documentElement.classList.remove('env-lock');
      setTimeout(() => { overlay.remove(); resolve(); }, fast ? 250 : 700);
    };
    const ring = () => {
      if (started) return; started = true;
      if (music?.wanted !== false) chime();
      music?.start();                                    // same user gesture
      if (reduce()) { set('fade'); timers.push(setTimeout(() => finish(false), 450)); return; }
      set('ring');                                       // swing + sound rings
      timers.push(setTimeout(() => set('glow'), 500));   // warm light floods the stone
      timers.push(setTimeout(() => set('rise'), 1500));  // the bell is drawn up out of frame
      timers.push(setTimeout(() => finish(false), 2100));
    };
    bell.addEventListener('click', e => { e.stopPropagation(); ring(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.gh-ctrls')) ring(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
