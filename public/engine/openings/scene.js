// NYOTLY Invitation Engine — "scene" opening: a designed picture that comes alive under the guest's finger.
// The picture is one inline SVG (config.opening.scene) whose parts carry classes; the design's own theme.css says how those
// parts move in each stage. This file only handles the rules every opening keeps: closed until touched, no names before the
// touch, music in the same gesture, keyboard, Skip, Escape, reduced motion, and a clean exit.
//
// config.opening: {
//   type:'scene', scene:'<svg url>',
//   act: 'tap'            one touch
//      | 'each'           touch every [data-tap] part (each gets .on; any touch elsewhere, or Enter, does the next one)
//      | 'hold'           press and hold (sets --p 0→1; a plain tap or Enter finishes it by itself)
//      | 'pull'           drag (sets --p 0→1; tap or Enter finishes it) — pull: { axis:'y'|'x', by: 220, dir: 1|-1 }
//   holdMs, pull,
//   steps: [[ms,'stage'], …]   classes s-<stage> added after the act is complete; 's-go' is always added at 0
//   nameAt, leaveAt            ms: when the name appears (s-name) and when the picture leaves (s-leave)
//   bits: { n, cls }           n small <i> for petals, sparks, confetti: --i --r --q (0–1, fixed "random" numbers)
//   letters                    each letter of the name in its own <i class="sc-l"> (--l), for names spelled in bubbles, blocks, beads
//   kicker, kickerHi, sayKick, prompt, label }
import { h } from '../render.js';
const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/scene.css';
const loadCss = href => new Promise(res => {
  if ([...document.styleSheets].some(x => x.href && x.href.endsWith(href))) return res();
  const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
});
const rnd = (i, k) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return (x - Math.floor(x)).toFixed(3); };

export async function mountScene({ config, music, names, content }) {
  const o = config.opening || {}, act = o.act || 'tap';
  const who = (names || []).map(x => String(x || '').trim()).filter(Boolean), line = String(content?.cover?.subtitle || '').trim();
  const [art] = await Promise.all([fetch(o.scene).then(r => { if (!r.ok) throw 0; return r.text(); }).catch(() => ''), loadCss(CSS)]);
  const pic = h('div', { class: 'sc-pic', 'aria-hidden': 'true' });
  const svg = art && new DOMParser().parseFromString(art, 'image/svg+xml').documentElement;
  if (svg?.nodeName === 'svg') { svg.setAttribute('preserveAspectRatio', 'xMidYMid slice'); pic.append(document.importNode(svg, true)); }

  const snd = on => on ? '♪ Music on' : '♪ Music off';
  const sound = h('button', { type: 'button', class: 'sc-ctrl', 'aria-pressed': String(!!music?.wanted) }, snd(music?.wanted)); if (!music?.enabled) sound.hidden = true;
  const skip = h('button', { type: 'button', class: 'sc-ctrl sc-skip' }, 'Skip');
  const nameEl = h('b', { class: 'sc-name' }), lineEl = h('span', { class: 'sc-line' });
  const say = h('div', { class: 'sc-say', 'aria-hidden': 'true' }, h('span', { class: 'sc-sk', text: o.sayKick || 'You are invited to' }), nameEl, lineEl);
  const bits = o.bits?.n ? h('div', { class: 'sc-bits ' + (o.bits.cls || ''), 'aria-hidden': 'true' }, ...Array.from({ length: Math.min(40, o.bits.n) }, (_, i) => h('i', { style: `--i:${i};--r:${rnd(i, 1)};--q:${rnd(i, 2)}` }))) : null;
  const tap = h('button', { type: 'button', class: 'sc-tap', 'aria-label': o.prompt || 'Open the invitation' });
  const promptEl = h('span', { text: o.prompt || 'Tap to open' });
  const stage = h('div', { class: 'sc-stage' }, pic, bits, say, tap);
  const overlay = h('div', { class: 'env sc', 'data-act': act, role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation' },
    o.kicker || o.kickerHi ? h('div', { class: 'sc-plaque' }, o.kickerHi ? h('span', { class: 'sc-hi', lang: o.kickerLang || 'hi', text: o.kickerHi }) : null, o.kicker ? h('b', { class: 'sc-kick', text: o.kicker }) : null) : null,
    stage, h('p', { class: 'sc-prompt' }, h('i', { 'aria-hidden': 'true' }), promptEl), h('div', { class: 'sc-ctrls' }, sound, skip));
  const into = !reduce() && config.acts?.leave;   // the picture moves into one of its own points and the page arrives behind it (acts.js)
  if (into) { overlay.classList.add('s-into'); ['--ix', '--iy', '--ik'].forEach((k, i) => stage.style.setProperty(k, i < 2 ? `${into[i] / (i ? 8.2 : 4)}%` : into[2])); }
  sound.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); sound.setAttribute('aria-pressed', String(on)); sound.textContent = snd(on); });

  return new Promise(resolve => {
    document.documentElement.classList.add('env-lock'); document.body.append(overlay);
    requestAnimationFrame(() => tap.focus({ preventScroll: true, focusVisible: false }));
    let begun = false, went = false, closed = false; const timers = [], later = (ms, f) => timers.push(setTimeout(f, ms));
    const set = c => overlay.classList.add('s-' + c), P = v => overlay.style.setProperty('--p', v.toFixed(3));
    const finish = fast => { if (closed) return; closed = true; timers.forEach(clearTimeout); cancelAnimationFrame(raf); set('done'); document.documentElement.classList.remove('env-lock'); setTimeout(() => { overlay.remove(); resolve(); }, fast ? 250 : 520); };
    const begin = () => { if (!begun) { begun = true; music?.start(); set('begun'); } };
    const spell = t => {
      if (!o.letters) { nameEl.textContent = t; return; }
      let n = 0; const cut = w => globalThis.Intl?.Segmenter ? [...new Intl.Segmenter(undefined, { granularity: 'grapheme' }).segment(w)].map(x => x.segment) : [...w];
      nameEl.replaceChildren(...t.split(/\s+/).map(w => h('span', { class: 'sc-w' }, ...cut(w).map(x => h('i', { class: 'sc-l', style: `--l:${n++}`, text: x })))));
    };
    const go = () => {
      if (went || closed) return; went = true; begin(); P(1);
      spell(who.join(' & ')); lineEl.textContent = line;          // the name exists only once the guest acts
      nameEl.style.setProperty('--k', String(Math.max(.5, Math.min(1, 17 / Math.max(1, [...who.join(' & ')].length)))));
      parts.forEach(x => x.classList.add('on'));
      if (reduce()) { set('go'); (o.steps || []).forEach(s => set(s[1])); set('still'); set('name'); later(2600, () => finish(false)); return; }
      set('go'); (o.steps || []).forEach(([ms, c]) => later(ms, () => set(c)));
      const n = o.nameAt ?? 1500, l = o.leaveAt ?? n + 3000;
      later(n, () => set('name')); later(l, () => { set('leave'); document.dispatchEvent(new CustomEvent('nyotly:leaving')); if (into) document.documentElement.classList.add('inv-arrive'); }); later(l + (into ? 1000 : 650), () => finish(false));
    };
    /* the act */
    const parts = [...pic.querySelectorAll('[data-tap]')]; let raf = 0, p = 0, down = null, moved = false;
    const next = () => parts.find(x => !x.classList.contains('on'));
    const touch = el => { begin(); (el && !el.classList.contains('on') ? el : next())?.classList.add('on');
      const left = parts.filter(x => !x.classList.contains('on')).length; if (left && o.count !== false) promptEl.textContent = `${left} more`;
      if (!left) later(reduce() ? 0 : o.eachWait ?? 500, go); };
    const run = (to, ms, done) => { cancelAnimationFrame(raf); const from = p, t0 = performance.now(); const f = t => { const k = Math.min(1, (t - t0) / ms); p = from + (to - from) * k; P(p); if (k < 1) raf = requestAnimationFrame(f); else done?.(); }; raf = requestAnimationFrame(f); };
    const auto = () => { begin(); if (act === 'each') return parts.length ? touch() : go(); if (act === 'tap' || reduce()) return go(); run(1, act === 'hold' ? (o.holdMs || 1100) * (1 - p) : 600 * (1 - p), go); };
    const at = e => { tap.style.pointerEvents = 'none'; const el = document.elementFromPoint(e.clientX, e.clientY); tap.style.pointerEvents = ''; return el?.closest?.('[data-tap]') || null; };
    if (act === 'each') tap.addEventListener('click', e => { e.stopPropagation(); if (!went) touch(e.detail ? at(e) : null); });
    else if (act === 'tap') tap.addEventListener('click', e => { e.stopPropagation(); go(); });
    else {
      const pull = { axis: 'y', by: 200, dir: 1, ...o.pull };
      tap.addEventListener('pointerdown', e => { if (went) return; tap.setPointerCapture?.(e.pointerId); down = [e.clientX, e.clientY, p, performance.now()]; moved = false; overlay.classList.add('is-down'); if (act === 'hold') { run(1, (o.holdMs || 1100) * (1 - p), go); } });
      tap.addEventListener('pointermove', e => { if (!down || went || act !== 'pull') return; const d = (pull.axis === 'y' ? e.clientY - down[1] : e.clientX - down[0]) * (pull.dir || 1); if (Math.abs(d) > 6) moved = true; cancelAnimationFrame(raf); p = Math.max(0, Math.min(1, down[2] + d / pull.by)); P(p); if (p >= .98) { down = null; go(); } });
      const up = () => { if (!down || went) return; const quick = performance.now() - down[3] < 260; down = null; overlay.classList.remove('is-down'); if (quick && !moved) return auto(); if (act === 'pull') p > .45 ? run(1, 300, go) : run(0, 300); else run(0, 400); };
      tap.addEventListener('pointerup', up); tap.addEventListener('pointercancel', up);
      tap.addEventListener('click', e => { e.stopPropagation(); if (!e.detail) auto(); });    // keyboard
    }
    overlay.addEventListener('click', e => { if (!went && !e.target.closest('.sc-ctrls,.sc-tap')) auto(); });
    skip.addEventListener('click', e => { e.stopPropagation(); finish(true); });   // Skip opens quietly; the player on the page starts the music
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') finish(true); });
  });
}
