// NYOTLY Invitation Engine — ritual openings (Dec 2026): five small family rituals, one per design.
// Each design picks one with config.opening.mode:
//   wish    — Make a Wish (birthday): make a wish and tap; the five candles go out one by one, smoke curls up, streamers burst
//   key     — Pehli Chaabi (housewarming): tap to turn the first key; the shackle springs, the lock drops, we pass through the keyhole
//   petals  — Pushpanjali (puja): tap to offer flowers; marigold and rose petals shower over the kalash, which begins to glow
//   bangles — Kangan (godh bharai / baby shower): tap and the scattered bangles slide onto one wrist-stack, chiming, then shine
//   steps   — Nanhe Kadam (naamkaran / baby welcome): tap and little alta footprints walk up the page, toward the invitation
//   sky     — Midnight Lanterns v2 (birthday): tap to light the wick; the paper lantern glows, lifts off over the lake palace and a sky of lanterns follows
//   lori    — Moon Cradle v2 (baby): tap and the moon-cradle rocks to a lullaby, the stars hush on one by one, and night turns to a soft dawn
//   blueprint — Green Threshold v2 (housewarming): tap and the new home is drawn line by line on drafting paper, then washed with colour
// Contract (as every NYOTLY opening): the names are never shown before opening; music starts in the same tap;
// Skip and Escape always work; reduced motion → a plain fade. Artwork comes from the design's assets (config.opening.art).
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CSS = '/engine/openings/ritual.css';
function loadCss(href) {
  return new Promise(res => {
    if ([...document.styleSheets].some(s => s.href && s.href.endsWith(href))) return res();
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}
async function inlineSvg(url, cls) {
  try {
    const r = await fetch(url); if (!r.ok) throw 0;
    const doc = new DOMParser().parseFromString(await r.text(), 'image/svg+xml'); const svg = doc.documentElement;
    if (svg.nodeName !== 'svg') throw 0;
    svg.querySelectorAll('script,foreignObject').forEach(n => n.remove());
    svg.setAttribute('class', cls); svg.setAttribute('aria-hidden', 'true'); svg.setAttribute('focusable', 'false');
    return document.importNode(svg, true);
  } catch { return h('img', { class: cls, src: url, alt: '' }); }
}
const rnd = (a, b) => a + Math.random() * (b - a);

/* Petal shower on a canvas: marigold and rose petals that tumble, sway and settle out of view. */
function petalShower(canvas, ms = 2600) {
  const ctx = canvas.getContext('2d'); if (!ctx) return () => {};
  const dpr = Math.min(2, devicePixelRatio || 1);
  canvas.width = canvas.clientWidth * dpr; canvas.height = canvas.clientHeight * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  const W = canvas.clientWidth, H = canvas.clientHeight;
  const cols = ['#F39A1E', '#F7B733', '#E8781C', '#FBD36B', '#C8303C', '#E2475A'];
  const ps = []; let raf = 0; const t0 = performance.now();
  const loop = now => {
    const t = now - t0;
    if (t < ms * .7) for (let k = 0; k < 4; k++) ps.push({ x: rnd(-20, W + 20), y: rnd(-60, -10), vy: rnd(1.6, 3.4), sw: rnd(.6, 1.8), ph: rnd(0, 6), a: rnd(0, 6), va: rnd(-.08, .08), w: rnd(6, 11), c: cols[(Math.random() * cols.length) | 0] });
    ctx.clearRect(0, 0, W, H);
    for (let i = ps.length - 1; i >= 0; i--) {
      const p = ps[i]; p.y += p.vy; p.ph += .05; p.x += Math.sin(p.ph) * p.sw; p.a += p.va;
      if (p.y > H + 20) { ps.splice(i, 1); continue; }
      ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.a); ctx.scale(1, Math.abs(Math.cos(p.ph * .7)) * .6 + .4);
      ctx.fillStyle = p.c; ctx.beginPath(); ctx.ellipse(0, 0, p.w, p.w * .55, 0, 0, 7); ctx.fill(); ctx.restore();
    }
    raf = requestAnimationFrame(loop);
  };
  raf = requestAnimationFrame(loop);
  return () => cancelAnimationFrame(raf);
}

const MODES = {
  async wish(stage, o) {
    const art = await inlineSvg(o.art, 'rt-art rt-cake');
    const streamers = h('div', { class: 'rt-streamers', 'aria-hidden': 'true' },
      ...Array.from({ length: 26 }, (_, i) => h('i', { style: `--a:${(i * 360 / 26 + rnd(-6, 6)).toFixed(0)}deg;--d:${rnd(30, 52).toFixed(0)}vmax;--r:${rnd(-540, 540).toFixed(0)}deg;--c:${['#F28C7A', '#F6C26B', '#8FC9B9', '#C9A3D9', '#FFFFFF'][i % 5]};--w:${rnd(5, 9).toFixed(1)}px;--h:${rnd(12, 26).toFixed(0)}px` })));
    stage.append(h('div', { class: 'rt-bunting', 'aria-hidden': 'true' }, ...Array.from({ length: 11 }, () => h('i'))), art, streamers);
    return { play(ov) { ov.classList.add('s-blow'); setTimeout(() => ov.classList.add('s-pop'), 1350); return 2500; } };
  },
  async key(stage, o) {
    const art = await inlineSvg(o.art, 'rt-art rt-lock');
    stage.append(h('div', { class: 'rt-door', 'aria-hidden': 'true' }, h('i'), h('i')), h('div', { class: 'rt-plate', 'aria-hidden': 'true' }, h('span', { lang: o.plateLang || 'hi', text: o.plate || 'शुभ गृह प्रवेश' })), art, h('div', { class: 'rt-keyglow', 'aria-hidden': 'true' }));
    return { play(ov) { ov.classList.add('s-turn'); setTimeout(() => ov.classList.add('s-open'), 800); setTimeout(() => ov.classList.add('s-through'), 1450); return 2300; } };
  },
  async petals(stage, o) {
    const art = await inlineSvg(o.art, 'rt-art rt-kalash');
    const canvas = h('canvas', { class: 'rt-canvas', 'aria-hidden': 'true' });
    stage.append(h('div', { class: 'rt-arch', 'aria-hidden': 'true' }), h('div', { class: 'rt-aura', 'aria-hidden': 'true' }), art, h('div', { class: 'rt-strings', 'aria-hidden': 'true' }, h('i'), h('i'), h('i'), h('i')), canvas);
    let stop = () => {};
    return { play(ov) { ov.classList.add('s-offer'); stop = petalShower(canvas, 2700); return 2700; }, stop: () => stop() };
  },
  async bangles(stage) {
    const cols = [['#1F7A4C', '#5FC48D'], ['#D4A845', '#F7E1A0'], ['#B8264A', '#F27C9A'], ['#1F7A4C', '#5FC48D'], ['#D4A845', '#F7E1A0'], ['#B8264A', '#F27C9A'], ['#D4A845', '#F7E1A0']];
    const spots = [[-28, -30, -38], [30, -22, 26], [-34, 18, 14], [26, 30, -20], [0, -40, 8], [-6, 36, -30], [36, 2, 44]];
    const wrap = h('div', { class: 'rt-bangles', 'aria-hidden': 'true' },
      ...cols.map(([a, b], i) => h('i', { style: `--a:${a};--b:${b};--i:${i};--x:${spots[i][0]}vw;--y:${spots[i][1]}vh;--r:${spots[i][2]}deg;--s:${(i - 3) * 13}px` })));
    stage.append(h('div', { class: 'rt-satin', 'aria-hidden': 'true' }), wrap, h('div', { class: 'rt-glints', 'aria-hidden': 'true' }, ...Array.from({ length: 7 }, (_, i) => h('i', { style: `--i:${i}` }))));
    return { play(ov) { ov.classList.add('s-stack'); setTimeout(() => ov.classList.add('s-shine'), 1500); return 2500; } };
  },
  async blueprint(stage, o) {
    const art = await inlineSvg(o.art, 'rt-art rt-plan');
    // every stroked shape is drawn as one line from start to end; fills wash in afterwards
    const shapes = [...(art.querySelectorAll?.('path,line,rect,circle,ellipse,polyline,polygon') || [])];
    shapes.forEach((el, i) => { el.setAttribute('pathLength', '1'); el.style.setProperty('--i', String(Math.round(i * 60 / Math.max(1, shapes.length) * 10) / 10)); });
    stage.append(h('div', { class: 'rt-grid', 'aria-hidden': 'true' }),
      h('div', { class: 'rt-block', 'aria-hidden': 'true' }, h('span', { text: o.sheet || 'Sheet 01' }), h('b', { text: o.sheetTitle || 'Front elevation' }), h('span', { text: o.sheetNote || 'A new home' })),
      h('div', { class: 'rt-dim', 'aria-hidden': 'true' }), art);
    return { play(ov) { ov.classList.add('s-draw'); setTimeout(() => ov.classList.add('s-wash'), 1500); return 2700; } };
  },
  async sky(stage, o) {
    const art = await inlineSvg(o.art, 'rt-art rt-lantern');
    const far = h('div', { class: 'rt-far', 'aria-hidden': 'true' },
      ...Array.from({ length: 16 }, (_, i) => h('i', { style: `--x:${(4 + (i * 61) % 92).toFixed(0)}%;--s:${rnd(.45, 1).toFixed(2)};--d:${(i * 70 + rnd(0, 120)).toFixed(0)}ms;--sw:${rnd(-14, 14).toFixed(0)}px` })));
    stage.append(h('div', { class: 'rt-night', 'aria-hidden': 'true' }), o.backdrop ? h('img', { class: 'rt-lake', src: o.backdrop, alt: '', 'aria-hidden': 'true' }) : null,
      far, h('div', { class: 'rt-lift', 'aria-hidden': 'true' }, h('div', { class: 'rt-halo' }), art, h('i', { class: 'rt-ember' }), h('i', { class: 'rt-ember' }), h('i', { class: 'rt-ember' })));
    return { play(ov) { ov.classList.add('s-light'); setTimeout(() => ov.classList.add('s-rise'), 750); return 2800; } };
  },
  async lori(stage, o) {
    const art = await inlineSvg(o.art, 'rt-art rt-palna');
    const ring = h('div', { class: 'rt-hush', 'aria-hidden': 'true' },
      ...Array.from({ length: 9 }, (_, i) => { const a = 200 + i * 17.5, r = 42; return h('i', { style: `--x:${(50 + Math.cos(a * Math.PI / 180) * r).toFixed(1)}%;--y:${(40 + Math.sin(a * Math.PI / 180) * r * .55).toFixed(1)}%;--i:${i}` }); }));
    const notes = h('div', { class: 'rt-notes', 'aria-hidden': 'true' }, ...['♪', '♫', '♪', '♩', '♫'].map((n, i) => h('i', { style: `--i:${i};--x:${[34, 62, 44, 70, 52][i]}%`, text: n })));
    stage.append(h('div', { class: 'rt-dusk', 'aria-hidden': 'true' }), ring, h('div', { class: 'rt-swing', 'aria-hidden': 'true' }, art), notes, h('div', { class: 'rt-dawn', 'aria-hidden': 'true' }));
    return { play(ov) { ov.classList.add('s-rock'); setTimeout(() => ov.classList.add('s-dawn'), 1700); return 2700; } };
  },
  async steps(stage, o) {
    // a gentle S-curve of footprints from the bottom of the screen to the top, alternating left and right
    const n = 9, prints = [];
    for (let i = 0; i < n; i++) {
      const t = i / (n - 1), y = 92 - t * 78, x = 50 + Math.sin(t * Math.PI * 1.4) * 12 + (i % 2 ? 4.5 : -4.5);
      const rot = Math.cos(t * Math.PI * 1.4) * 18;
      prints.push(h('i', { class: i % 2 ? 'r' : 'l', style: `--x:${x.toFixed(1)}%;--y:${y.toFixed(1)}%;--rot:${rot.toFixed(0)}deg;--i:${i};--m:url(${o.art})` }));
    }
    stage.append(h('div', { class: 'rt-paper', 'aria-hidden': 'true' }), h('div', { class: 'rt-feet', 'aria-hidden': 'true' }, ...prints), h('div', { class: 'rt-bloom', 'aria-hidden': 'true' }));
    return { play(ov) { ov.classList.add('s-walk'); return 2500; } };
  }
};

/**
 * opts: { config, music }
 * config.opening: { type: 'ritual', mode, art, kicker, kickerSub, prompt, label, plate }
 */
export async function mountRitual(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const mode = MODES[o.mode] ? o.mode : 'wish';
  await loadCss(CSS);

  const soundBtn = h('button', { type: 'button', class: 'rt-ctrl', 'aria-pressed': String(!!music?.wanted) }, music?.wanted ? '♪ Music on' : '♪ Music off');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'rt-ctrl' }, 'Skip');
  const stage = h('div', { class: 'rt-stage' });
  const kick = h('p', { class: 'rt-kick', 'aria-hidden': 'true' }, h('b', { text: o.kicker || 'You are invited' }), o.kickerSub ? h('span', { text: o.kickerSub }) : null);
  const prompt = h('p', { class: 'rt-prompt' }, h('span', { class: 'rt-pulse', 'aria-hidden': 'true' }), o.prompt || 'Tap to open');
  const hit = h('button', { type: 'button', class: 'rt-hit', 'aria-label': o.prompt || 'Open the invitation' });
  const overlay = h('div', { class: `env rt rtm-${mode}`, role: 'dialog', 'aria-modal': 'true', 'aria-label': o.label || 'Invitation' },
    stage, kick, hit, prompt, h('div', { class: 'rt-ctrls' }, soundBtn, skip), h('div', { class: 'rt-flash', 'aria-hidden': 'true' }));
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
      timers.push(setTimeout(() => finish(false), m.play(overlay)));
    };
    hit.addEventListener('click', e => { e.stopPropagation(); go(); });
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.rt-ctrls')) go(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  });
}
