// NYOTLY Invitation Engine — "Joota" opening: a wedding told through joota chupai, the game in which the bride's sisters
// steal the groom's shoes and hand them back only for a ransom. Seen from above: a maroon carpet with a gold medallion at
// the edge of the mandap, a pair of embroidered mojaris left neatly in the middle. A plaque above the stage carries the
// kicker. Tap (or Enter / Space) → a pink chiffon dupatta with a gold border sweeps across, and when it has passed the
// shoes are gone; a ransom note drops into their place, signed by the bride's sisters, asking for the guest's presence
// at the wedding of the couple (names and date filled in only now); the carpet gives way to the invitation. Music starts
// in the same tap. Skip · Escape · reduced motion (shown with the note, then a fade). Every layer is a full-stage picture
// drawn in its final place (scripts/art/joota_mojari.py). Only transform and opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/joota.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/**
 * opts: { config, music, names, dateText }
 * config.opening: { type: 'joota', carpet, shoes, dupatta, note, kicker, kickerHi, noteHi, noteLine, noteAsk, sign, prompt, label }
 */
export function mountJoota(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const names = (opts.names || []).map(n => String(n || '').trim()).filter(Boolean).join(' & ');
  const when = String(opts.dateText || '').trim();

  const soundBtn = h('button', { type: 'button', class: 'jt-ctrl jt-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'jt-ctrl jt-skip' }, 'Skip');
  const layer = (cls, src) => src ? h('img', { class: 'jt-l ' + cls, src, alt: '', width: '400', height: '600', decoding: 'async' }) : h('span', { class: 'jt-l ' + cls });

  const nameEl = h('b', { class: 'jt-names' }), whenEl = h('span', { class: 'jt-when' });
  const words = h('div', { class: 'jt-words', 'aria-hidden': 'true' },
    o.noteHi ? h('span', { class: 'jt-nhi', lang: 'hi', text: o.noteHi }) : null,
    h('span', { class: 'jt-line', text: o.noteLine || 'We have the groom’s shoes.' }),
    h('span', { class: 'jt-ask', text: o.noteAsk || 'To get them back, come to the wedding of' }),
    nameEl, whenEl,
    h('span', { class: 'jt-sign', text: o.sign || '— the bride’s sisters' }));
  const note = h('div', { class: 'jt-note', 'aria-hidden': 'true' }, layer('jt-paper', o.note), words);
  const tap = h('button', { type: 'button', class: 'jt-tap', 'aria-label': o.prompt || 'Keep an eye on the groom’s shoes' });

  const overlay = h('div', { class: 'env jt', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: the groom’s shoes at the mandap' },
    h('div', { class: 'jt-plaque' },
      o.kickerHi ? h('span', { class: 'jt-hi', lang: 'hi', text: o.kickerHi }) : null,
      h('b', { class: 'jt-kick', text: o.kicker || 'An invitation' })),
    h('div', { class: 'jt-stage' }, layer('jt-carpet', o.carpet), layer('jt-shoes', o.shoes), note, layer('jt-dupatta', o.dupatta), tap),
    h('p', { class: 'jt-prompt' }, h('span', { class: 'jt-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to keep an eye on the shoes'),
    h('div', { class: 'jt-ctrls' }, soundBtn, skip));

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
      nameEl.style.setProperty('--k', String(Math.min(1, 15 / Math.max(1, [...names].length))));
      if (reduce()) { set('set'); at(3400, 'fade'); timers.push(setTimeout(() => finish(false), 4000)); return; }
      set('sweep');                                     // the dupatta sweeps across
      at(700, 'gone');                                  // and the shoes are gone
      at(1300, 'note');                                 // a ransom note drops in their place
      at(6900, 'lift');
      timers.push(setTimeout(() => finish(false), 7500));
    };
    tap.addEventListener('click', e => { e.stopPropagation(); open(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.jt-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  }));
}
