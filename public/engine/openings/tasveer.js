// NYOTLY Invitation Engine — "Tasveer" opening: an instant camera prints the birthday photo.
// Closed: a mint-and-cream instant camera in a little party hat on a peach backdrop scattered with confetti. A plaque carries
// the kicker (never the name). Tap (or Enter / Space) → the flash fires, a print slides up out of the camera's slot, flies
// forward and tilts, and develops from dark to a party photo with the birthday person's name written underneath; then
// the scene lifts away to the invitation. Music starts in the same tap. Skip · Escape · reduced motion (shown with the
// developed print, then a fade). Layers are full-stage pictures (scripts/art/tasveer_camera.py); only transform and
// opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/tasveer.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, content }
 * config.opening: { type: 'tasveer', scene, body, flash, photo: '<svg urls>', kicker, kickerHi, prompt, label }
 */
export function mountTasveer(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const name = String(opts.names?.[0] || '').trim();
  const line = String(opts.content?.cover?.subtitle || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'tv-ctrl tv-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'tv-ctrl tv-skip' }, 'Skip');
  const layer = (cls, src) => src ? h('img', { class: 'tv-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' }) : h('span', { class: 'tv-l ' + cls });

  const nameEl = h('b', { class: 'tv-name' }), lineEl = h('span', { class: 'tv-line' });
  const print = h('div', { class: 'tv-print', 'aria-hidden': 'true' },
    h('span', { class: 'tv-photo' }, o.photo ? h('img', { src: o.photo, alt: '', width: '300', height: '300', decoding: 'async' }) : null, h('i', { class: 'tv-dev' })),
    h('span', { class: 'tv-cap' }, nameEl, lineEl));
  const tap = h('button', { type: 'button', class: 'tv-tap', 'aria-label': o.prompt || 'Take the picture' });

  const overlay = h('div', { class: 'env tv', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: an instant camera with a birthday photo' },
    h('div', { class: 'tv-plaque' },
      o.kickerHi ? h('span', { class: 'tv-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'tv-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'tv-stage' },
      layer('tv-scene', o.scene), print, layer('tv-body', o.body), layer('tv-flash', o.flash), h('span', { class: 'tv-white', 'aria-hidden': 'true' }), tap),
    h('p', { class: 'tv-prompt' }, h('span', { class: 'tv-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to take the picture'),
    h('div', { class: 'tv-ctrls' }, soundBtn, skip));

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
      nameEl.textContent = name; lineEl.textContent = line;   // the name exists only once the guest taps
      nameEl.style.setProperty('--k', String(Math.min(1, 9 / Math.max(1, [...name].length))));
      if (reduce()) { set('set'); at(2800, 'fade'); timers.push(setTimeout(() => finish(false), 3400)); return; }
      set('flash');                                     // the flash fires
      at(450, 'eject');                                 // the print slides up out of the slot
      at(1450, 'pop');                                  // flies forward and tilts
      at(1900, 'develop');                              // and develops: the photo and the name appear
      at(6000, 'lift');
      timers.push(setTimeout(() => finish(false), 6600));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.tv-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
