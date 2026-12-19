// NYOTLY Invitation Engine — festive openings (Christmas & New Year's Eve collections, Dec 2026).
// One module, six different moments; each design picks one with config.opening.mode:
//   tree       — The Enchanted Christmas: tap to light the tree (ornaments glow bottom-up, the star ignites, snow keeps falling)
//   ribbon     — Christmas at the Manor: tap to untie the ribbon (the bow loosens, the ribbons slip away, the lid lifts)
//   bauble     — The Golden Christmas Soirée: tap the bauble (it turns to catch the light, then the view falls into its gold)
//   clock      — Midnight in Gold: tap the clock (the hands sweep to twelve, midnight chimes ring out in gold)
//   chandelier — The Midnight Gala: tap to light the chandelier (crystals light tier by tier, light pours into the ballroom)
//   fireworks  — A Night of Sparkle: tap the sky (fireworks over the city, metallic confetti)
// Contract (as every NYOTLY opening): the names are never shown before opening; music starts in the same tap;
// Skip and Escape always work; reduced motion → a plain fade. Artwork comes from the design's assets (config.opening.art).
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/festive.css';
function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(s => s.href && s.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}
const SVGNS = 'http://www.w3.org/2000/svg';

/* Inline an SVG (so its parts can be animated), falling back to an <img>. */
async function inlineSvg(url, cls) {
  try {
    const r = await fetch(url); if (!r.ok) throw 0;
    const t = await r.text(); const doc = new DOMParser().parseFromString(t, 'image/svg+xml'); const svg = doc.documentElement;
    if (svg.nodeName !== 'svg') throw 0;
    svg.querySelectorAll('script,foreignObject').forEach(n => n.remove());
    svg.setAttribute('class', cls); svg.setAttribute('aria-hidden', 'true'); svg.setAttribute('focusable', 'false');
    return document.importNode(svg, true);
  } catch { return h('img', { class: cls, src: url, alt: '' }); }
}

function snow(n = 46) {   // CSS snowflakes: a field of soft dots drifting down, each with its own speed and sway
  const box = h('div', { class: 'fx-snow', 'aria-hidden': 'true' });
  for (let i = 0; i < n; i++) {
    const s = 2 + Math.random() * 4;
    box.append(h('i', { style: `left:${(Math.random() * 100).toFixed(2)}%;width:${s.toFixed(1)}px;height:${s.toFixed(1)}px;--dur:${(7 + Math.random() * 8).toFixed(1)}s;--del:${(-Math.random() * 14).toFixed(1)}s;--sway:${(Math.random() * 40 - 20).toFixed(0)}px;opacity:${(.45 + Math.random() * .5).toFixed(2)}` }));
  }
  return box;
}

/* Fireworks on a canvas: bursts of gold, champagne and silver sparks with gravity and fade, then falling foil confetti. */
function fireworks(canvas, { bursts = 5, colors = ['#F4D58D', '#E8C063', '#FFF4D6', '#C9CED6', '#E9A86B'] } = {}) {
  const ctx = canvas.getContext('2d'); if (!ctx) return () => {};
  const dpr = Math.min(2, devicePixelRatio || 1);
  const fit = () => { canvas.width = canvas.clientWidth * dpr; canvas.height = canvas.clientHeight * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); };
  fit();
  const W = () => canvas.clientWidth, H = () => canvas.clientHeight;
  const parts = [], foil = [];
  const boom = (x, y, c) => {
    const n = 70 + Math.floor(Math.random() * 30), sp = 2.2 + Math.random() * 1.6;
    for (let i = 0; i < n; i++) { const a = (i / n) * Math.PI * 2, v = sp * (.55 + Math.random() * .6); parts.push({ x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, life: 1, c, r: 1.1 + Math.random() * 1.2 }); }
  };
  let t0 = performance.now(), raf = 0, fired = 0;
  const plan = Array.from({ length: bursts }, (_, i) => ({ at: i * 260 + Math.random() * 120, x: .2 + Math.random() * .6, y: .16 + Math.random() * .3, c: colors[i % colors.length] }));
  const loop = now => {
    const t = now - t0;
    while (fired < plan.length && t >= plan[fired].at) { const p = plan[fired++]; boom(p.x * W(), p.y * H(), p.c); }
    if (t > 700 && foil.length < 90 && Math.random() < .7) foil.push({ x: Math.random() * W(), y: -10, vy: 1 + Math.random() * 1.6, a: Math.random() * 6, va: .05 + Math.random() * .12, w: 4 + Math.random() * 5, c: colors[Math.floor(Math.random() * colors.length)] });
    ctx.globalCompositeOperation = 'source-over'; ctx.clearRect(0, 0, W(), H());
    ctx.globalCompositeOperation = 'lighter';
    for (let i = parts.length - 1; i >= 0; i--) {
      const p = parts[i]; p.vx *= .985; p.vy = p.vy * .985 + .035; p.x += p.vx; p.y += p.vy; p.life -= .012;
      if (p.life <= 0) { parts.splice(i, 1); continue; }
      ctx.globalAlpha = Math.max(0, p.life); ctx.fillStyle = p.c; ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 7); ctx.fill();
    }
    ctx.globalCompositeOperation = 'source-over';
    for (const f of foil) { f.y += f.vy; f.a += f.va; ctx.globalAlpha = .9; ctx.fillStyle = f.c; ctx.save(); ctx.translate(f.x, f.y); ctx.rotate(f.a); ctx.fillRect(-f.w / 2, -1.5 * Math.abs(Math.cos(f.a * 1.3)) - .5, f.w, 3 * Math.abs(Math.cos(f.a * 1.3)) + 1); ctx.restore(); }
    raf = requestAnimationFrame(loop);
  };
  raf = requestAnimationFrame(loop);
  return () => cancelAnimationFrame(raf);
}

/* Each mode: what the closed scene shows, and what the tap plays (returns the time until the overlay fades, in ms). */
const MODES = {
  async tree(stage, o) {
    const art = await inlineSvg(o.art, 'fx-art fx-tree');
    stage.append(snow(54), h('div', { class: 'fx-floor', 'aria-hidden': 'true' }), art);
    return { play(ov) { ov.classList.add('s-play'); return 2300; } };
  },
  async ribbon(stage, o) {
    const lid = h('div', { class: 'fx-wrap' },
      h('i', { class: 'fx-rib fx-rib-v' }), h('i', { class: 'fx-rib fx-rib-h' }));
    const bow = await inlineSvg(o.art, 'fx-art fx-bow');
    const tag = h('div', { class: 'fx-tag', 'aria-hidden': 'true' }, o.tagHi ? h('span', { text: o.tagHi }) : null, h('b', { text: o.tag || 'An invitation' }));
    lid.append(bow, tag);
    stage.append(lid);
    return { play(ov) { ov.classList.add('s-untie'); setTimeout(() => ov.classList.add('s-lift'), 900); return 1900; } };
  },
  async bauble(stage, o) {
    const hang = h('div', { class: 'fx-hang' }, await inlineSvg(o.art, 'fx-art fx-bauble'));
    stage.append(h('div', { class: 'fx-bokeh', 'aria-hidden': 'true' }, ...Array.from({ length: 14 }, (_, i) => h('i', { style: `--x:${(i * 37) % 100}%;--y:${(i * 53) % 100}%;--s:${18 + (i * 13) % 46}px;--d:${(i * .7) % 5}s` }))), hang);
    return { play(ov) { ov.classList.add('s-spin'); setTimeout(() => ov.classList.add('s-dive'), 1000); return 1900; } };
  },
  async clock(stage, o) {
    const art = await inlineSvg(o.art, 'fx-art fx-clock');
    stage.append(h('div', { class: 'fx-rays', 'aria-hidden': 'true' }), art, h('span', { class: 'fx-chimes', 'aria-hidden': 'true' }, h('i'), h('i'), h('i')));
    return { play(ov) { ov.classList.add('s-strike'); setTimeout(() => ov.classList.add('s-midnight'), 1250); return 2500; } };
  },
  async chandelier(stage, o) {
    const art = await inlineSvg(o.art, 'fx-art fx-chand');
    // number the crystals by height so they light from the top tier down
    const cr = [...art.querySelectorAll?.('.cr') || []].sort((a, b) => (+a.getAttribute('cy') || 0) - (+b.getAttribute('cy') || 0));
    cr.forEach((c, i) => c.style.setProperty('--i', i));
    stage.append(h('div', { class: 'fx-hall', 'aria-hidden': 'true' }), h('div', { class: 'fx-pour', 'aria-hidden': 'true' }), art);
    return { play(ov) { ov.classList.add('s-light'); return 2300; } };
  },
  async fireworks(stage, o) {
    const canvas = h('canvas', { class: 'fx-canvas', 'aria-hidden': 'true' });
    const sky = await inlineSvg(o.art, 'fx-art fx-city');
    stage.append(h('div', { class: 'fx-stars', 'aria-hidden': 'true' }), canvas, sky);
    let stop = () => {};
    return { play(ov) { ov.classList.add('s-burst'); stop = fireworks(canvas, { bursts: 6 }); setTimeout(() => stop(), 3200); return 2500; }, stop: () => stop() };
  }
};

/**
 * opts: { config, music, names, dateText, content, motion }
 * config.opening: { type: 'festive', mode, art, kicker, kickerSub, prompt, label, tag, tagHi }
 */
export async function mountFestive(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const mode = MODES[o.mode] ? o.mode : 'tree';
  await loadCss(CSS);

  const soundBtn = h('button', { type: 'button', class: 'fx-ctrl fx-sound', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'fx-ctrl fx-skip' }, 'Skip');
  const stage = h('div', { class: 'fx-stage' });
  const kick = h('p', { class: 'fx-kick', 'aria-hidden': 'true' }, h('b', { text: o.kicker || 'You are invited' }), o.kickerSub ? h('span', { text: o.kickerSub }) : null);
  const prompt = h('p', { class: 'fx-prompt' }, h('span', { class: 'fx-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to open');
  const hit = h('button', { type: 'button', class: 'fx-hit', 'aria-label': o.prompt || 'Open the invitation' });
  const overlay = h('div', { class: `env fx fxm-${mode}`, role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation' },
    stage, kick, hit, prompt, h('div', { class: 'fx-ctrls' }, soundBtn, skip), h('div', { class: 'fx-flash', 'aria-hidden': 'true' }));
  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  const m = await MODES[mode](stage, o);
  return new Promise(resolve => {
    document.documentElement.classList.add('env-lock');
    document.body.append(overlay);
    requestAnimationFrame(() => hit.focus({ preventScroll: true, focusVisible: false }));
    let started = false, closed = false; const timers = [];
    const finish = fast => {
      if (closed) return; closed = true; timers.forEach(clearTimeout);
      overlay.classList.add('s-done'); document.documentElement.classList.remove('env-lock');
      setTimeout(() => { m.stop?.(); overlay.remove(); resolve(); }, fast ? 250 : 750);
    };
    const go = () => {
      if (started) return; started = true;
      music?.start();                                   // same user gesture
      overlay.classList.add('s-go');
      if (reduce()) { timers.push(setTimeout(() => finish(false), 450)); return; }
      const ms = m.play(overlay);
      timers.push(setTimeout(() => finish(false), ms));
    };
    hit.addEventListener('click', e => { e.stopPropagation(); go(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.fx-ctrls')) go(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  });
}
