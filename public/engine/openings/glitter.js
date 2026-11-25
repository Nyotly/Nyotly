// NYOTLY Invitation Engine — “Glitter & curtain” opening (reusable by any template).
// The screen is covered in glitter. The guest wipes it away with a finger (or taps once) →
// the rest dissolves → velvet curtains part → spotlights on the stage → the names are written on.
// Music starts on the guest's first touch-release/click (a real user gesture).
//
// config.opening: { type: 'glitter', glitter: ['#hex', ...] (2–4 colours), kicker, prompt, hint,
//                   curtain: '#hex', stage: '#hex', line }   (all optional)
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const GRID_X = 18, GRID_Y = 32, CLEAR_AT = .36;   // wipe ~36% of the screen and the rest dissolves

function hexToRgb(x) { const n = parseInt(String(x).replace('#', ''), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; }
const mix = (a, b, t) => a.map((v, i) => Math.round(v + (b[i] - v) * t));

/* Paint the glitter sheet once: dense metallic flakes, a few bright sparkles. */
function paintGlitter(cv, colours) {
  const g = cv.getContext('2d'), W = cv.width, H = cv.height;
  const base = colours.map(hexToRgb), dark = mix(base[0], [0, 0, 0], .55), light = [255, 236, 214];
  const bg = g.createLinearGradient(0, 0, W, H);
  bg.addColorStop(0, `rgb(${mix(base[0], [0, 0, 0], .25)})`); bg.addColorStop(.5, `rgb(${base[0]})`); bg.addColorStop(1, `rgb(${dark})`);
  g.fillStyle = bg; g.fillRect(0, 0, W, H);
  const n = Math.min(120000, Math.round(W * H / 20)), k = Math.min(2, W / 600 + .5);
  for (let i = 0; i < n; i++) {
    const c = base[(Math.random() * base.length) | 0], r = Math.random();
    const col = r > .985 ? light : r > .8 ? mix(c, light, .45) : r < .25 ? mix(c, [0, 0, 0], .45) : c;
    g.fillStyle = `rgb(${col})`;
    const s = 1 + Math.random() * 2.4 * k;
    g.fillRect(Math.random() * W, Math.random() * H, s, s);
  }
  // soft sheen bands, like light on sequins
  for (let i = 0; i < 4; i++) {
    const y = Math.random() * H, band = g.createLinearGradient(0, y - H * .2, W, y + H * .2);
    band.addColorStop(0, 'rgba(255,240,220,0)'); band.addColorStop(.5, 'rgba(255,240,220,.10)'); band.addColorStop(1, 'rgba(255,240,220,0)');
    g.fillStyle = band; g.fillRect(0, 0, W, H);
  }
}

/**
 * opts: { config, music, names: [a, b], dateText }
 */
export function mountGlitter(opts) {
  const { config, music } = opts;
  const o = config.opening || {};
  const colours = (o.glitter && o.glitter.length ? o.glitter : ['#B3122E', '#D6283F', '#7E0A1E']).slice(0, 4);
  const [a, b] = opts.names;

  const canvas = h('canvas', { class: 'gl-canvas', 'aria-hidden': 'true' });
  const twinkle = h('canvas', { class: 'gl-twinkle', 'aria-hidden': 'true' });
  const reveal = h('button', { type: 'button', class: 'gl-reveal', 'aria-label': 'Reveal the invitation' });
  const soundBtn = h('button', { type: 'button', class: 'env-ctrl env-sound', 'aria-pressed': String(!!music?.wanted) }, music?.enabled ? (music.wanted ? '♪ Music on' : '♪ Music off') : '');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'env-ctrl env-skip' }, 'Skip');
  const nameA = h('span', { class: 'gl-name', text: a }), nameB = h('span', { class: 'gl-name', text: b });

  const overlay = h('div', { class: 'env gl', tabindex: '-1', role: 'dialog', 'aria-modal': 'true', 'aria-label': 'Invitation under the glitter', 'data-stage': 'idle',
    style: [o.curtain ? `--curtain:${o.curtain}` : '', o.stage ? `--stage:${o.stage}` : ''].filter(Boolean).join(';') || null },
    // stage (behind everything)
    h('div', { class: 'gl-stage' },
      h('div', { class: 'gl-beam gl-beam-l' }), h('div', { class: 'gl-beam gl-beam-r' }), h('div', { class: 'gl-beam gl-beam-c' }),
      h('div', { class: 'gl-haze' }), h('div', { class: 'gl-floor' }), h('div', { class: 'gl-dust' }),
      h('div', { class: 'gl-title' },
        h('p', { class: 'gl-names', 'aria-label': `${a} and ${b}` }, nameA, h('span', { class: 'gl-amp', 'aria-hidden': 'true', text: '&' }), nameB),
        h('p', { class: 'gl-line', text: o.line || 'invite you to celebrate their wedding' }),
        opts.dateText ? h('p', { class: 'gl-date', text: opts.dateText }) : null)),
    // curtains
    h('div', { class: 'gl-curtain gl-curtain-l' }), h('div', { class: 'gl-curtain gl-curtain-r' }), h('div', { class: 'gl-valance' }),
    // glitter sheet + message
    canvas, twinkle,
    h('div', { class: 'gl-msg' },
      h('p', { class: 'gl-kicker', text: o.kicker || 'An invitation is hiding under the glitter' }),
      h('p', { class: 'gl-initials', text: `${a?.[0] || ''} & ${b?.[0] || ''}` })),
    h('p', { class: 'gl-prompt' }, h('span', { class: 'env-pulse', 'aria-hidden': 'true' }), o.prompt || 'Swipe away the glitter', h('small', { text: o.hint || 'or simply tap' })),
    reveal,
    h('div', { class: 'env-ctrls' }, soundBtn, skip));

  document.documentElement.classList.add('env-lock');
  document.body.append(overlay);

  // canvas sizing (DPR capped for speed)
  const dpr = Math.min(1.5, devicePixelRatio || 1);
  let W = 0, H = 0;
  const size = () => {
    W = Math.round(innerWidth * dpr); H = Math.round(innerHeight * dpr);
    for (const c of [canvas, twinkle]) { c.width = W; c.height = H; }
    paintGlitter(canvas, colours); cleared.fill(0); clearedCount = 0;
  };
  const cleared = new Uint8Array(GRID_X * GRID_Y); let clearedCount = 0;
  size();
  requestAnimationFrame(() => overlay.focus({ preventScroll: true }));   // keyboard: Enter/Space reveals; Tab reaches the reveal button
  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  // twinkles: a few stars that glint only where glitter remains
  let twRaf = 0;
  const stars = Array.from({ length: 70 }, () => ({ x: Math.random(), y: Math.random(), p: Math.random() * Math.PI * 2, s: .6 + Math.random() }));
  const tg = twinkle.getContext('2d');
  const drawTwinkle = t => {
    tg.clearRect(0, 0, W, H);
    for (const st of stars) {
      const cell = Math.min(GRID_Y - 1, (st.y * GRID_Y) | 0) * GRID_X + Math.min(GRID_X - 1, (st.x * GRID_X) | 0);
      if (cleared[cell]) continue;
      const a2 = Math.max(0, Math.sin(t / 420 + st.p)) ** 6; if (a2 < .05) continue;
      const x = st.x * W, y = st.y * H, r = (5 + 9 * st.s) * dpr * a2;
      tg.globalAlpha = a2; tg.fillStyle = '#FFF4E0';
      tg.beginPath(); tg.moveTo(x - r, y); tg.lineTo(x, y - r * .18); tg.lineTo(x + r, y); tg.lineTo(x, y + r * .18); tg.closePath(); tg.fill();
      tg.beginPath(); tg.moveTo(x, y - r); tg.lineTo(x + r * .18, y); tg.lineTo(x, y + r); tg.lineTo(x - r * .18, y); tg.closePath(); tg.fill();
    }
    tg.globalAlpha = 1;
    twRaf = requestAnimationFrame(drawTwinkle);
  };
  if (!reduce()) twRaf = requestAnimationFrame(drawTwinkle);

  return new Promise(resolve => {
    let started = false, finished = false;
    const set = s => { overlay.dataset.stage = s; overlay.classList.add('s-' + s); };
    const timers = [];
    const later = (fn, ms) => timers.push(setTimeout(fn, ms));
    const cleanup = () => { cancelAnimationFrame(twRaf); removeEventListener('resize', onResize); timers.forEach(clearTimeout); };
    const finish = fast => {
      if (finished) return; finished = true; cleanup();
      set('done'); document.documentElement.classList.remove('env-lock');
      setTimeout(() => { overlay.remove(); resolve(); }, fast ? 250 : 1000);
    };
    const play = () => {
      if (started) return; started = true;
      music?.start();
      if (reduce()) return finish(true);
      set('dissolve');                        // remaining glitter melts away
      later(() => set('part'), 650);          // curtains part
      later(() => set('stage'), 1500);        // spotlights + names write on
      later(() => set('line'), 3300);         // invite line + date
      later(() => finish(false), 5200);
    };

    // wiping
    const brush = () => Math.max(26, Math.min(W, H) * .085);
    const g = canvas.getContext('2d');
    let last = null, moved = 0, downAt = 0, wiping = false;
    const wipe = (x, y) => {
      x *= dpr; y *= dpr;
      g.globalCompositeOperation = 'destination-out';
      g.lineCap = 'round'; g.lineJoin = 'round'; g.lineWidth = brush() * 2;
      g.beginPath(); g.moveTo(last ? last[0] : x, last ? last[1] : y); g.lineTo(x, y); g.stroke();
      g.globalCompositeOperation = 'source-over';
      if (last) moved += Math.hypot(x - last[0], y - last[1]) / dpr;
      last = [x, y];
      // mark grid cells under the brush
      const r = brush(), cw = W / GRID_X, ch = H / GRID_Y;
      for (let gy = Math.max(0, ((y - r) / ch) | 0); gy <= Math.min(GRID_Y - 1, ((y + r) / ch) | 0); gy++)
        for (let gx = Math.max(0, ((x - r) / cw) | 0); gx <= Math.min(GRID_X - 1, ((x + r) / cw) | 0); gx++) {
          const i = gy * GRID_X + gx; if (!cleared[i] && Math.hypot((gx + .5) * cw - x, (gy + .5) * ch - y) < r + cw * .35) { cleared[i] = 1; clearedCount++; }
        }
      const f = clearedCount / cleared.length;
      overlay.style.setProperty('--cleared', f.toFixed(3));
      if (moved > 30) overlay.classList.add('is-wiping');
      if (f >= CLEAR_AT) play();
    };
    overlay.addEventListener('pointerdown', e => {
      if (started || e.target.closest('.env-ctrls')) return;
      wiping = true; last = null; moved = 0; downAt = performance.now();
      overlay.setPointerCapture?.(e.pointerId); wipe(e.clientX, e.clientY);
    });
    overlay.addEventListener('pointermove', e => { if (wiping && !started) wipe(e.clientX, e.clientY); });
    const up = e => {
      if (!wiping) return; wiping = false; last = null;
      music?.start();                                                     // first release is a real gesture
      if (!started && moved < 12 && performance.now() - downAt < 600 && !e.target.closest?.('.env-ctrls')) play();   // a tap reveals everything
    };
    overlay.addEventListener('pointerup', up); overlay.addEventListener('pointercancel', () => { wiping = false; last = null; });
    reveal.addEventListener('click', e => { if (e.detail === 0) play(); });   // keyboard (Enter/Space) on the focused button
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => {
      if (e.key === 'Escape') { started = true; finish(true); }
      else if ((e.key === 'Enter' || e.key === ' ') && e.target === overlay) { e.preventDefault(); play(); }
    });
    const onResize = () => { if (!started) size(); };
    addEventListener('resize', onResize);
  });
}
