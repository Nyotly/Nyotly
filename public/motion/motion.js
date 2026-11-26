// NYOTLY Motion System — one tiny module (no dependencies) that powers every effect.
//
//   import { Motion } from '/motion/motion.js';
//   Motion.init(document);                     // scans [data-motion] and [data-motion-in]
//   Motion.burst(x, y, { count: 40 });         // particle burst (e.g. wax seal break, RSVP success)
//   Motion.flap(el, '86 DAYS');                // split-flap text
//   Motion.applyPreset(rootEl, 'heritage');    // per-template / per-page presets (see PRESETS)
//
// Levels (on <html data-motion-level>): full · lite (low-end devices, Save-Data) · off (reduced motion or
// owner switched motion off). Effects are only started when visible and pause when off-screen.

const html = document.documentElement;
const reduce = matchMedia('(prefers-reduced-motion: reduce)');
const fine = matchMedia('(hover: hover) and (pointer: fine)');

function detectLevel() {
  if (reduce.matches) return 'off';
  const n = navigator, lowCpu = (n.hardwareConcurrency || 8) <= 4, lowMem = (n.deviceMemory || 8) <= 3, save = n.connection?.saveData;
  return save || (lowCpu && lowMem) ? 'lite' : 'full';
}
function setLevel(level) { html.dataset.motionLevel = level; Motion.level = level; }

/* ───────── Presets: which effects a page/template uses for each moment ─────────
   A template can declare config.motion = { preset: 'heritage', overrides: {...} } and the engine
   calls Motion.applyPreset(root, config.motion). Values are effect names from EFFECTS below. */
export const PRESETS = {
  heritage:    { reveal: 'particles', heading: 'kinetic', ambient: 'mesh', accent: 'holo', frame: 'deco', countdown: 'flip', transition: 'liquid' },   // royal / wedding / puja
  celebration: { reveal: 'particles', heading: 'kinetic', ambient: 'mesh', accent: 'neon', countdown: 'flip', transition: 'liquid' },                   // sangeet / cocktail / birthday nights
  gentle:      { reveal: 'particles', heading: 'kinetic', ambient: 'mesh', accent: 'clay', countdown: 'minimal', transition: 'fade' },                  // baby / naming / pastel
  home:        { reveal: 'draw', heading: 'kinetic', ambient: 'blueprint', accent: 'iso', countdown: 'flip', transition: 'fade' },                       // housewarming / griha pravesh
  playful:     { reveal: 'particles', heading: 'kinetic', ambient: 'halftone', accent: 'comic', countdown: 'flip', transition: 'pop' },                 // kids' themed parties
  modern:      { reveal: 'fade', heading: 'kinetic', ambient: 'bauhaus', accent: 'brutal', countdown: 'flip', transition: 'fade' },                    // corporate / minimal
  // homepage sections (per-section motion identity)
  exhibition:  { heading: 'kinetic', ambient: 'mesh' },
  stage:       { heading: 'kinetic', ambient: 'mesh', dust: 'particles' },
  blueprint:   { heading: 'kinetic' },
  editorial:   { heading: 'kinetic' },
  desk:        { heading: 'kinetic' },
  finale:      { heading: 'kinetic', ambient: 'mesh', dust: 'particles' },
  site:        { reveal: 'particles', heading: 'kinetic', ambient: 'mesh', accent: 'holo', glass: true, transition: 'liquid' }                          // NYOTLY website
};

/* ───────── JS effects (everything else is pure CSS in motion.css) ───────── */
const EFFECTS = {
  // 1 · Particles — gold dust drifting (ambient) or bursts on demand
  particles(el, o) {
    const cv = document.createElement('canvas'); cv.className = 'm-canvas'; cv.setAttribute('aria-hidden', 'true');
    Object.assign(cv.style, { position: 'absolute', inset: '0', width: '100%', height: '100%', pointerEvents: 'none' });
    if (getComputedStyle(el).position === 'static') el.style.position = 'relative';
    el.prepend(cv);
    const g = cv.getContext('2d'), dpr = Math.min(2, devicePixelRatio || 1);
    const colors = (o.colors || '#E4C98E,#F3DDA7,#FFFFFF,#B78A42').split(',');
    const count = Math.round((+o.count || 40) * (Motion.level === 'lite' ? .4 : 1));
    let W = 0, H = 0, ps = [], raf = 0, running = false;
    const size = () => { W = cv.clientWidth; H = cv.clientHeight; cv.width = W * dpr; cv.height = H * dpr; g.setTransform(dpr, 0, 0, dpr, 0, 0); };
    const spawn = (x, y, burst) => ({ x: x ?? Math.random() * W, y: y ?? H + 10, vx: burst ? (Math.random() - .5) * 6 : (Math.random() - .5) * .3, vy: burst ? -Math.random() * 6 - 1 : -Math.random() * .5 - .15,
      r: Math.random() * 2.2 + .6, a: burst ? 1 : Math.random() * .7 + .2, c: colors[(Math.random() * colors.length) | 0], life: burst ? 70 + Math.random() * 40 : Infinity, burst, tw: Math.random() * 6.28 });
    const frame = () => {
      g.clearRect(0, 0, W, H);
      for (const p of ps) {
        p.x += p.vx; p.y += p.vy; p.tw += .05;
        if (p.burst) { p.vy += .12; p.vx *= .985; p.life--; p.a = Math.max(0, p.life / 90); }
        else if (p.y < -10) Object.assign(p, spawn(null, H + 10));
        g.globalAlpha = p.a * (p.burst ? 1 : .6 + .4 * Math.sin(p.tw)); g.fillStyle = p.c;
        g.beginPath(); g.arc(p.x, p.y, p.r, 0, 6.283); g.fill();
      }
      ps = ps.filter(p => p.life > 0);
      raf = running || ps.some(p => p.burst) ? requestAnimationFrame(frame) : 0;
    };
    size(); if (o.ambient !== 'false') ps = Array.from({ length: count }, () => { const p = spawn(); p.y = Math.random() * H; return p; });
    const api = {
      start() { running = o.ambient !== 'false'; if (!raf) raf = requestAnimationFrame(frame); },
      stop() { running = false; },
      burst(x, y, n = 36) { const r = el.getBoundingClientRect(); for (let i = 0; i < n * (Motion.level === 'lite' ? .5 : 1); i++) ps.push(spawn(x - r.left, y - r.top, true)); if (!raf) raf = requestAnimationFrame(frame); },
      resize: size, destroy() { cancelAnimationFrame(raf); cv.remove(); }
    };
    if (o.burstOnTap === 'true') el.addEventListener('click', e => api.burst(e.clientX, e.clientY));
    return api;
  },

  // 3 · Holographic — pointer-driven foil (CSS does the drawing)
  holo(el) {
    if (!fine.matches) return {};
    const move = e => { const r = el.getBoundingClientRect(); el.style.setProperty('--mx', ((e.clientX - r.left) / r.width - .5).toFixed(3)); el.style.setProperty('--my', ((e.clientY - r.top) / r.height - .5).toFixed(3)); };
    el.addEventListener('pointermove', move); el.addEventListener('pointerleave', () => { el.style.setProperty('--mx', 0); el.style.setProperty('--my', 0); });
    return { destroy() { el.removeEventListener('pointermove', move); } };
  },

  // 7 · Kinetic typography — split into characters, reveal when visible
  kinetic(el) {
    if (!el.dataset.mSplit) {
      el.dataset.mSplit = '1'; const text = [...el.childNodes].map(n => n.nodeName === 'BR' ? '\u2028' : n.textContent).join('');   // <br> = deliberate line break
      const sr = document.createElement('span'); sr.className = 'm-sr'; sr.textContent = text.replace(/\u2028/g, ' ');   // what screen readers read
      // characters are grouped per word so lines only break between words
      let i = 0; const parts = [];
      text.split(/(\s+)/).forEach(tok => {
        if (!tok) return;
        if (tok.includes('\u2028')) { parts.push(document.createElement('br')); return; }
        if (/^\s+$/.test(tok)) { const sp = document.createElement('span'); sp.className = 'm-sp'; sp.setAttribute('aria-hidden', 'true'); sp.textContent = ' '; parts.push(sp); return; }
        const w = document.createElement('span'); w.className = 'm-w'; w.setAttribute('aria-hidden', 'true');
        for (const ch of tok) { const c = document.createElement('span'); c.className = 'm-ch'; c.textContent = ch; c.style.setProperty('--i', i++); w.append(c); }
        parts.push(w);
      });
      el.replaceChildren(sr, ...parts);
    }
    return { start() { el.classList.add('m-in'); } };
  },

  // 10 · ASCII art — characters render a soft shape (themed easter eggs, loading states)
  ascii(el, o) {
    const pre = document.createElement('pre'); pre.className = 'm-ascii-pre'; pre.setAttribute('aria-hidden', 'true');
    Object.assign(pre.style, { margin: 0, font: `${o.size || 10}px/1 ui-monospace,Menlo,monospace`, color: o.color || '#B78A42', whiteSpace: 'pre', letterSpacing: '1px' });
    el.append(pre);
    const cols = +o.cols || 36, rows = +o.rows || 18, ramp = ' .:-=+*#%@'; let t = 0, raf = 0, on = false;
    const shape = (x, y) => { const nx = (x / cols - .5) * 2.4, ny = (y / rows - .5) * -2.2; const heart = Math.pow(nx * nx + ny * ny - 1, 3) - nx * nx * Math.pow(ny, 3); return heart < 0 ? 1 : 0; };
    const frame = () => {
      t += .06; let s = '';
      for (let y = 0; y < rows; y++) { for (let x = 0; x < cols; x++) { const v = shape(x, y) * (.55 + .45 * Math.sin(t + (x + y) * .35)); s += ramp[Math.min(ramp.length - 1, Math.max(0, Math.floor(v * (ramp.length - 1))))]; } s += '\n'; }
      pre.textContent = s; if (on) raf = setTimeout(() => requestAnimationFrame(frame), 70);
    };
    return { start() { on = true; frame(); }, stop() { on = false; clearTimeout(raf); }, destroy() { on = false; pre.remove(); } };
  },

  // 13 · Split-flap — flips to the text in data-motion-text (dates, countdowns, names)
  flap(el, o) { return { start() { Motion.flap(el, o.text || el.textContent.trim()); } }; },

  // 18 · Blueprint / any line drawing — measures SVG strokes so they draw themselves
  draw(el) {
    el.classList.add('m-draw');
    el.querySelectorAll('path,rect,line,circle,polyline').forEach(s => { try { s.style.setProperty('--len', Math.ceil(s.getTotalLength())); } catch {} });
    el.classList.add('m-paused'); return { start() { el.classList.remove('m-paused'); } };
  }
};

/* ───────── core ───────── */
const live = new WeakMap();
let io = null;
function optionsOf(el) { const o = {}; for (const [k, v] of Object.entries(el.dataset)) if (k.startsWith('motion') && k !== 'motion' && k !== 'motionIn') o[k.slice(6, 7).toLowerCase() + k.slice(7)] = v; return o; }

export const Motion = {
  level: 'full', PRESETS,
  init(root = document) {
    if (!html.dataset.motionLevel) setLevel(detectLevel());
    html.dataset.pointer = fine.matches ? 'fine' : 'coarse';
    io ||= new IntersectionObserver(entries => entries.forEach(e => {
      const el = e.target, api = live.get(el);
      el.classList.toggle('m-off', !e.isIntersecting);
      if (e.isIntersecting) { el.classList.add('m-in'); api?.start?.(); } else api?.stop?.();
    }), { rootMargin: '60px 0px', threshold: .15 });
    root.querySelectorAll('[data-motion-in]').forEach((el, i) => { if (Motion.level === 'off') { el.classList.add('m-in'); return; } io.observe(el); });
    root.querySelectorAll('[data-motion]').forEach(el => {
      if (live.has(el)) return;
      const name = el.dataset.motion, fx = EFFECTS[name];
      if (Motion.level === 'off') { el.classList.add('m-in'); if (name === 'kinetic') EFFECTS.kinetic(el).start(); return; }
      live.set(el, fx ? fx(el, optionsOf(el)) || {} : {});
      io.observe(el);
    });
    return this;
  },
  get(el) { return live.get(el); },
  ensure() { if (!html.dataset.motionLevel) setLevel(detectLevel()); else Motion.level = html.dataset.motionLevel; return Motion.level; },
  /** One-off particle burst anywhere (reveals, seal break, RSVP success). */
  burst(x, y, opts = {}) {
    if (Motion.ensure() === 'off') return;
    let layer = document.getElementById('m-burst-layer');
    if (!layer) { layer = document.createElement('div'); layer.id = 'm-burst-layer'; Object.assign(layer.style, { position: 'fixed', inset: '0', pointerEvents: 'none', zIndex: '9999' }); layer.dataset.motionAmbient = 'false'; document.body.append(layer); live.set(layer, EFFECTS.particles(layer, { ambient: 'false', colors: opts.colors })); }
    const api = live.get(layer); api.resize(); api.burst(x, y, opts.count || 40);
  },
  /** Split-flap text: each character flips to its target. */
  flap(el, text) {
    Motion.ensure();
    const chars = [...String(text)]; const pool = ' 0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ·';
    if (!el.classList.contains('m-flap')) { el.classList.add('m-flap'); el.setAttribute('aria-label', text); }
    while (el.children.length < chars.length) { const s = document.createElement('span'); s.setAttribute('aria-hidden', 'true'); s.textContent = ' '; el.append(s); }
    while (el.children.length > chars.length) el.lastChild.remove();
    [...el.children].forEach((s, i) => {
      const target = chars[i].toUpperCase(); if (s.textContent === target) return;
      if (Motion.level === 'off') { s.textContent = target; return; }
      let steps = 3 + ((i * 7) % 5);
      const tick = () => { s.classList.remove('m-flip'); void s.offsetWidth; s.classList.add('m-flip');
        const set = /\d/.test(target) ? '0123456789' : pool; s.textContent = steps-- > 0 && pool.includes(target) ? set[(Math.random() * set.length) | 0] : target; if (steps >= 0) setTimeout(tick, 90); };
      setTimeout(tick, i * 45);
    });
  },
  /** Apply a preset (by name or object) to a container: sets data attributes on marked slots. */
  applyPreset(root, preset) {
    const p = typeof preset === 'string' ? PRESETS[preset] : { ...(PRESETS[preset?.preset] || {}), ...(preset?.overrides || {}) };
    if (!p) return;
    root.dataset.motionPreset = typeof preset === 'string' ? preset : preset?.preset || 'custom';
    root.querySelectorAll('[data-motion-slot]').forEach(el => { const fx = p[el.dataset.motionSlot]; if (fx && fx !== 'fade') el.dataset.motion = fx; else el.dataset.motionIn ||= 'up'; });
    this.init(root);
  },
  /** Owner/visitor switch (e.g. a "Reduce animations" toggle). */
  setEnabled(on) { setLevel(on ? detectLevel() : 'off'); }
};
reduce.addEventListener?.('change', () => setLevel(detectLevel()));
export default Motion;
