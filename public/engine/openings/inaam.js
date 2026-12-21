// NYOTLY Invitation Engine — "Inaam" opening: a toy claw machine that wins the birthday prize.
// Closed: a candy-pink arcade cabinet with a marquee of bulbs, a glass case full of capsules and little plush toys, a golden
// capsule on top of the heap and the claw waiting at the top. A plaque carries the kicker (never the name). Tap (or Enter /
// Space) → the claw drops, closes on the golden capsule, lifts it, carries it across to the chute and lets go; a prize
// card pops out of the prize door with the birthday child's name and age, confetti falls, and the machine lifts away to
// the invitation. Music starts in the same tap. Skip · Escape · reduced motion (shown with the prize card, then a fade).
// Geometry matches scripts/art/inaam_claw.py (stage 400 x 600, glass 320 x 308). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/inaam.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, content }
 * config.opening: { type: 'inaam', back, pile, front, glass, claw, prong, cable, capsule: '<svg urls>', kicker, kickerHi, prize, prompt, label }
 */
export function mountInaam(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const name = String(opts.names?.[0] || '').trim();
  const line = String(opts.content?.cover?.subtitle || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'ia-ctrl ia-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'ia-ctrl ia-skip' }, 'Skip');
  const img = (cls, src, w, ht) => src ? h('img', { class: cls, src, alt: '', width: String(w), height: String(ht), decoding: 'async' }) : h('span', { class: cls });

  const claw = h('span', { class: 'ia-claw' }, img('ia-cable', o.cable, 6, 420), img('ia-head', o.claw, 60, 40), img('ia-prong ia-pl', o.prong, 16, 40), img('ia-prong ia-pr', o.prong, 16, 40));
  const win = h('div', { class: 'ia-win' }, img('ia-back', o.back, 320, 308), img('ia-pile', o.pile, 320, 104), img('ia-cap', o.capsule, 44, 44), claw, img('ia-glass', o.glass, 320, 308));
  const nameEl = h('b', { class: 'ia-name' }), lineEl = h('span', { class: 'ia-line' });
  const prize = h('div', { class: 'ia-prize', 'aria-hidden': 'true' }, h('span', { class: 'ia-kick2', text: o.prize || 'You won a party!' }), nameEl, lineEl);
  const tap = h('button', { type: 'button', class: 'ia-tap', 'aria-label': o.prompt || 'Play the claw machine' });
  const confetti = h('span', { class: 'ia-confetti', 'aria-hidden': 'true' },
    ...Array.from({ length: 22 }, (_, i) => h('i', { style: `--i:${i};--c:${['#FF5D8F', '#3CC8B4', '#FFC93C', '#6B4CE6', '#FF8A3D', '#4FA8F0'][i % 6]}` })));

  const overlay = h('div', { class: 'env ia', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a claw machine with a prize inside' },
    h('div', { class: 'ia-plaque' },
      o.kickerHi ? h('span', { class: 'ia-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'ia-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'ia-stage' }, win, img('ia-front', o.front, 400, 600), prize, confetti, tap),
    h('p', { class: 'ia-prompt' }, h('span', { class: 'ia-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to play'),
    h('div', { class: 'ia-ctrls' }, soundBtn, skip));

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
      nameEl.style.setProperty('--k', String(Math.min(1, 8 / Math.max(1, [...name].length))));
      if (reduce()) { set('set'); at(2600, 'fade'); timers.push(setTimeout(() => finish(false), 3200)); return; }
      set('down');                                      // the claw drops
      at(1000, 'grab');                                 // closes on the golden capsule
      at(1300, 'up');                                   // lifts it
      at(2300, 'across');                               // carries it to the chute
      at(3150, 'drop');                                 // lets go
      at(3750, 'prize');                                // the prize card pops out of the door
      at(3850, 'confetti');
      at(6000, 'lift');
      timers.push(setTimeout(() => finish(false), 6600));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.ia-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
