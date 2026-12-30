// NYOTLY Invitation Engine — "Moti Mahal" opening: a carved mother-of-pearl envelope sealed with wax.
// Closed: the whole screen is the envelope — lotus, kalka and mango-leaf relief carved into pearl paper, light that
// follows the guest's finger — tied with a satin ribbon whose bow sits over a wax seal pressed with the couple's
// initials (never their names). Two small rituals:
//  1. Pull the ribbon (tap or swipe the bow, or Enter / Space) → the knot loosens, the loops fall open, the tails drop
//     and both halves of the ribbon slide off the envelope. Music starts with this first touch.
//  2. Tap the seal → it cracks into three shards (a soft crack and a tiny vibration, only when sound is on) → the flap
//     turns open → the card rises out of the pocket → the envelope falls away → the names write in under a sweep of
//     light, with pearl dust and a few falling rose petals → the invitation.
// Skip · Escape · reduced motion (one tap opens straight to the written card, then fades).
// Art: scripts/art/moti_mahal.py (every layer is a full-stage picture drawn in its final place). Only transform and
// opacity move.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/moti.css';

function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/** The couple's initials for the seal: the closing monogram if the hosts set one, else the first letters of the names. */
export function motiInitials(content, names) {
  const mono = String(content?.closing?.monogram || '').trim();
  if (mono && [...mono].length <= 9) return mono;
  const first = s => [...String(s || '').trim()][0] || '';
  const a = first(names?.[0]), b = first(names?.[1]);
  return a && b ? `${a} & ${b}` : a;
}

/** A short, soft crack made on the spot (no audio file): filtered noise with a fast decay. */
function crackSound() {
  try {
    const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
    const ac = new AC(), len = Math.floor(ac.sampleRate * .16), buf = ac.createBuffer(1, len, ac.sampleRate), d = buf.getChannelData(0);
    for (let i = 0; i < len; i++) { const t = i / len; d[i] = (Math.random() * 2 - 1) * Math.pow(1 - t, 5) * (i % 97 < 4 ? 1 : .55); }
    const src = ac.createBufferSource(), bp = ac.createBiquadFilter(), g = ac.createGain();
    bp.type = 'bandpass'; bp.frequency.value = 2400; bp.Q.value = .8; g.gain.value = .22;
    src.buffer = buf; src.connect(bp).connect(g).connect(ac.destination); src.start();
    src.onended = () => ac.close().catch(() => {});
  } catch {}
}

/**
 * opts: { config, music, names, dateText, content }
 * config.opening: { type: 'moti', art: { back, card, pocket, flap, flapin, ribbonl, ribbonr, bow, seal }, prompt, label }
 */
export function mountMoti(opts) {
  const { config, music, content } = opts;
  const o = config.opening || {}, A = o.art || {};
  const names = (opts.names || []).map(s => String(s || '').trim());
  const ini = motiInitials(content, names);
  const c = content?.cover || {};

  const img = (cls, src) => h('img', { class: 'mm-l ' + cls, src, alt: '', width: '900', height: '1600', decoding: 'async' });
  const sealFace = () => h('span', { class: 'mm-seal-face' }, h('img', { src: A.seal, alt: '', width: '480', height: '480', decoding: 'async' }), h('b', { class: 'mm-ini', text: ini }));

  const nameA = h('span', { class: 'mm-n' }), nameB = h('span', { class: 'mm-n' });
  const words = h('div', { class: 'mm-words', 'aria-hidden': 'true' },
    h('p', { class: 'mm-kick', text: c.heading || 'Together with their families' }),
    nameA, names[1] ? h('span', { class: 'mm-amp', text: '&' }) : null, names[1] ? nameB : null,
    h('p', { class: 'mm-msg', text: c.message || '' }),
    h('p', { class: 'mm-date', text: opts.dateText || '' }),
    h('p', { class: 'mm-city', text: c.city || '' }));
  const dust = h('div', { class: 'mm-dust', 'aria-hidden': 'true' }, ...Array.from({ length: 22 }, (_, i) =>
    h('i', { style: `--x:${(i * 37) % 100}%;--y:${(i * 53) % 80 + 8}%;--d:${(i % 7) * 120}ms;--s:${.6 + (i % 4) * .25}` })));
  const cardw = h('div', { class: 'mm-cardw' }, img('mm-card', A.card), words, h('span', { class: 'mm-sweep', 'aria-hidden': 'true' }));
  // the satin ribbon tied round the envelope; the bow comes apart in five pieces
  const bowParts = A.bowParts || {};
  const tie = h('div', { class: 'mm-tie', 'aria-hidden': 'true' }, img('mm-rib mm-ribl', A.ribbonl), img('mm-rib mm-ribr', A.ribbonr),
    ...(bowParts.knot ? ['taill', 'tailr', 'loopl', 'loopr', 'knot'].map(k => img('mm-bp mm-bp-' + k, bowParts[k])) : [img('mm-bow', A.bow)]));
  const bowBtn = h('button', { type: 'button', class: 'mm-bowbtn', 'aria-label': o.ribbonPrompt || 'Pull the ribbon to untie it' });
  const petals = h('div', { class: 'mm-petals', 'aria-hidden': 'true' }, ...(A.petals || []).length ? Array.from({ length: 16 }, (_, i) =>
    h('img', { src: A.petals[i % A.petals.length], alt: '', width: '64', height: '64', decoding: 'async', style: `--x:${(i * 61) % 96 + 2}%;--d:${(i % 8) * 260}ms;--r:${(i * 47) % 360}deg;--s:${.55 + (i % 5) * .12};--w:${(i % 2 ? 1 : -1) * (18 + (i % 4) * 9)}px` })) : []);
  const flap = h('div', { class: 'mm-flap' }, img('mm-flap-out', A.flap), img('mm-flap-in', A.flapin));
  const crack = h('span', { class: 'mm-crack', 'aria-hidden': 'true' });
  crack.innerHTML = '<svg viewBox="0 0 100 100"><path d="M50 50 L52 38 L47 27 L49 14 L46 2"/><path d="M50 50 L61 54 L70 52 L83 59 L99 62"/><path d="M50 50 L43 60 L33 64 L22 73 L2 78"/></svg>';
  const seal = h('button', { type: 'button', class: 'mm-seal', 'aria-label': o.prompt || 'Break the seal to open' }, sealFace(), crack);
  const shards = [1, 2, 3].map(k => h('span', { class: `mm-shard mm-shard-${k}`, 'aria-hidden': 'true' }, sealFace()));

  const promptText = h('span', { class: 'mm-ptext', text: o.ribbonPrompt ? o.ribbonPrompt : (bowParts.knot ? 'Pull the ribbon to open' : (o.prompt || 'Tap the seal to open')) });
  const soundBtn = h('button', { type: 'button', class: 'mm-ctrl mm-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'mm-ctrl mm-skip' }, 'Skip');
  const light = h('span', { class: 'mm-light', 'aria-hidden': 'true' }), iri = h('span', { class: 'mm-iri', 'aria-hidden': 'true' });

  const stage = h('div', { class: 'mm-stage' }, img('mm-back', A.back), cardw, img('mm-pocket', A.pocket), flap, ...shards, seal, tie, bowBtn, iri, light, dust, petals);
  const overlay = h('div', { class: 'env mm', role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation: a carved pearl envelope with a wax seal' },
    h('div', { class: 'mm-backdrop', 'aria-hidden': 'true' }), stage,
    h('p', { class: 'mm-prompt', 'aria-live': 'polite' }, h('span', { class: 'mm-pulse', 'aria-hidden': 'true' }), promptText),
    h('div', { class: 'mm-ctrls' }, soundBtn, skip));
  overlay.style.setProperty('--paper', `url(${A.paper || A.back})`);

  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });
  // the light follows the finger (or mouse) across the pearl
  const move = e => {
    const r = stage.getBoundingClientRect(); if (!r.width) return;
    stage.style.setProperty('--lx', `${((e.clientX - r.left) / r.width * 100).toFixed(1)}%`);
    stage.style.setProperty('--ly', `${((e.clientY - r.top) / r.height * 100).toFixed(1)}%`);
    overlay.classList.add('has-pointer');
  };
  overlay.addEventListener('pointermove', move, { passive: true });
  overlay.addEventListener('pointerdown', move, { passive: true });

  return loadCss(CSS).then(() => new Promise(resolve => {
    document.documentElement.classList.add('env-lock');
    document.body.append(overlay);
    requestAnimationFrame(() => bowBtn.focus({ preventScroll: true, focusVisible: false }));
    let untied = false, started = false, closed = false, keyOff = () => {};
    const timers = [];
    const set = k => overlay.classList.add('s-' + k);
    const at = (ms, k) => timers.push(setTimeout(() => set(k), ms));
    const finish = fast => {
      if (closed) return; closed = true;
      timers.forEach(clearTimeout);
      overlay.removeEventListener('pointermove', move); overlay.removeEventListener('pointerdown', move); keyOff();
      set('done'); document.documentElement.classList.remove('env-lock');
      setTimeout(() => { overlay.remove(); resolve(); }, fast ? 260 : 700);
    };
    const untie = () => {
      if (untied || started) return; untied = true;
      music?.start();                                    // the first touch starts the music
      if (reduce()) return open();                       // calm version: one tap opens everything
      try { if (music?.wanted) navigator.vibrate?.(8); } catch {}
      set('untie');                                      // knot loosens, loops fall open, tails drop, ribbon slides off
      promptText.textContent = o.prompt || 'Now break the seal';
      timers.push(setTimeout(() => { bowBtn.remove(); set('sealed'); seal.focus({ preventScroll: true, focusVisible: false }); }, 1700));
    };
    const open = () => {
      if (started) return; started = true; untied = true;
      music?.start();                                    // same user gesture
      nameA.textContent = names[0] || ''; nameB.textContent = names[1] || '';   // the names exist only once the guest taps
      const long = Math.max([...names[0] || ''].length, [...names[1] || ''].length);
      words.style.setProperty('--k', String(Math.min(1, 9 / Math.max(1, long))));
      if (reduce()) { set('still'); at(3000, 'fade'); timers.push(setTimeout(() => finish(false), 3500)); return; }
      if (music?.wanted) { crackSound(); try { navigator.vibrate?.(18); } catch {} }
      set('crack');                                      // hairline cracks run across the wax
      at(420, 'break');                                  // the seal falls apart in three shards
      at(760, 'flap');                                   // the flap turns open
      at(1750, 'rise');                                  // the card rises out of the pocket
      at(2750, 'front');                                 // the envelope falls away, the card comes forward
      at(3700, 'write');                                 // the names write in under a sweep of light, petals fall
      at(7600, 'fade');
      timers.push(setTimeout(() => finish(false), 8100));
    };
    const next = () => (untied ? open() : untie());
    bowBtn.addEventListener('click', e => { e.stopPropagation(); untie(); });
    // a sideways pull on the bow unties it too
    let pull = null;
    bowBtn.addEventListener('pointerdown', e => { pull = e.clientX; });
    bowBtn.addEventListener('pointermove', e => { if (pull !== null && Math.abs(e.clientX - pull) > 36) { pull = null; untie(); } });
    bowBtn.addEventListener('pointerup', () => { pull = null; });
    seal.addEventListener('click', e => { e.stopPropagation(); next(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.mm-ctrls')) next(); });
    // listen on the whole page, so Escape / Enter work even before focus lands inside the envelope
    const onKey = e => {
      if (e.key === 'Escape') { started = true; finish(true); }
      else if ((e.key === 'Enter' || e.key === ' ') && !started && !e.target.closest?.('.mm-ctrls')) { e.preventDefault(); next(); }
    };
    document.addEventListener('keydown', onKey); keyOff = () => document.removeEventListener('keydown', onKey);
    skip.addEventListener('click', e => { e.stopPropagation(); started = true; finish(true); });
  }));
}
