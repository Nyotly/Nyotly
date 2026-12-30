// NYOTLY Invitation Engine — the rules every opening keeps, for designs that direct their own (templates/<id>/own.js, opening.type 'own').
// It draws nothing itself. Closed until touched · no names before the touch · music in the same gesture · keyboard · Skip · Escape ·
// a still version for guests who ask for less motion · a clean exit. The design's own file draws the stage and decides what the touch is.
import { h } from '../render.js';
export const still = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
export const svg = (s, cls) => { const d = document.createElement('div'); d.innerHTML = s; const e = d.firstElementChild; if (cls) e.classList.add(...cls.split(' ')); return e; };   // only for a design's own drawings, never for words

/** build(s) draws into s.stage and returns { auto } — what Enter, or a touch anywhere that is not the act itself, does.
 *  s: begin() first touch (starts the music) · names, line · say(el) puts the words in · prompt(text) · after(ms, f) · leave(ms) hands over · finish() */
export function ownOpening({ config, music, names, content }, cls, build) {
  const o = config.opening || {}, who = (names || []).map(x => String(x || '').trim()).filter(Boolean), line = String(content?.cover?.subtitle || '').trim();
  const snd = on => on ? '♪ Music on' : '♪ Music off', sound = h('button', { type: 'button', class: 'ow-ctrl', 'aria-pressed': String(!!music?.wanted) }, snd(music?.wanted)); if (!music?.enabled) sound.hidden = true;
  const skip = h('button', { type: 'button', class: 'ow-ctrl' }, 'Skip'), stage = h('div', { class: 'ow-stage' }), promptEl = h('p', { class: 'ow-prompt', text: o.prompt || 'Tap to open' });
  const go = h('button', { type: 'button', class: 'ow-go', 'aria-label': o.prompt || 'Open the invitation' });
  const el = h('div', { class: `env ow ${cls}`, role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation' }, stage, promptEl, h('div', { class: 'ow-ctrls' }, sound, skip), go);
  sound.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); sound.setAttribute('aria-pressed', String(on)); sound.textContent = snd(on); });
  return new Promise(resolve => {
    let begun = false, closed = false, leaving = false; const timers = [], ends = [];
    const s = { el, stage, names: who, line, still: still(), get closed() { return closed; },
      after: (ms, f) => { timers.push(setTimeout(f, ms)); }, onEnd: f => ends.push(f), set: c => el.classList.add(c), prompt: t => { promptEl.textContent = t; },
      begin: () => { if (begun) return; begun = true; music?.start(); el.classList.add('is-begun'); },
      finish: (ms = 0) => { if (closed) return; closed = true; timers.forEach(clearTimeout); ends.forEach(f => f()); el.classList.add('is-done'); document.documentElement.classList.remove('env-lock'); setTimeout(() => { el.remove(); resolve(); }, ms); },
      leave: ms => { if (leaving || closed) return; leaving = true; el.classList.add('is-leaving'); document.dispatchEvent(new CustomEvent('nyotly:leaving')); s.after(ms, () => s.finish()); } };
    document.documentElement.classList.add('env-lock'); document.body.append(el);
    el.addEventListener('dragstart', e => e.preventDefault());   // a picture on the stage is never picked up in place of the act
    const act = build(s); requestAnimationFrame(() => go.focus({ preventScroll: true, focusVisible: false }));
    if (s.still) stage.addEventListener('click', () => { if (!closed) act.auto(); });   // with less motion, the guest's first tap opens it straight away
    go.addEventListener('click', e => { e.stopPropagation(); if (!e.detail) act.auto(); });
    skip.addEventListener('click', e => { e.stopPropagation(); s.finish(200); });   // Skip opens quietly
    el.addEventListener('keydown', e => { if (e.key === 'Escape') s.finish(200); });
  });
}
/** one frame loop; stops with the opening */
export const loop = (s, f) => { let id, l = performance.now(); const g = t => { if (s.closed) return; f(Math.min(40, t - l), t); l = t; id = requestAnimationFrame(g); }; id = requestAnimationFrame(g); return () => cancelAnimationFrame(id); };
/** how far the page is scrolled past an element: calls f(progress 0–1 of the whole page, y) at most once a frame while the page moves */
export const onScroll = (root, f, cleanups) => { const w = root.ownerDocument.defaultView || window; let q = 0; const run = () => { q = 0; if (!root.isConnected) return; f(w); }, ask = () => { q ||= w.requestAnimationFrame(run); }; w.addEventListener('scroll', ask, { passive: true }); w.addEventListener('resize', ask, { passive: true }); cleanups?.push(() => { w.removeEventListener('scroll', ask); w.removeEventListener('resize', ask); }); const wait = n => root.isConnected ? run() : n < 200 && w.requestAnimationFrame(() => wait(n + 1)); wait(0); };
