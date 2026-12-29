// NYOTLY video invitation maker. Everything happens on the customer's phone: the design's film plays into a canvas, our
// own scroll with their details is drawn on top of it, and (after a verified payment) the browser records that canvas
// and the soundtrack into a video file. Nothing is uploaded; the server only sells the clean version (src/video.ts).
import { VIDEO_PRICE } from '../prices.js';
import { DESIGNS, CATS, lengthOf } from './designs.js';
import { openPdf } from '../pdf/go.js';

const W = 720, H = 1280, FORM = 'ny_video_form';
let D = DESIGNS[0];
const BASE = () => `/engine/video/${D.id}/`, TOTAL = () => lengthOf(D), KEY = () => `ny_video_${D.id}`;
const $ = (t, a = {}, ...kids) => { const e = document.createElement(t); for (const [k, v] of Object.entries(a)) { if (k === 'text') e.textContent = v; else if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else if (v !== false && v != null) e.setAttribute(k, v === true ? '' : v); } e.append(...kids.filter(Boolean)); return e; };
const E = (a, b, t) => t <= a ? 0 : t >= b ? 1 : (t - a) / (b - a), out = x => 1 - (1 - x) ** 3, io = x => x < .5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2;
const store = { get: k => { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } }, set: (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} } };

/* ───────── the customer's words ───────── */
const DEF = { lang: 'hi', bride: '', groom: '', date: '', time: '', venue: '', city: '', family: '' };
const EX = {
  hi: { bride: 'आदिति', groom: 'रोहन', time: 'सायं 7 बजे', venue: 'शुभ वाटिका लॉन्स', city: 'बेली रोड, पटना', family: 'शर्मा एवं वर्मा परिवार' },
  en: { bride: 'Aditi', groom: 'Rohan', time: '7:00 pm', venue: 'Shubh Vatika Lawns', city: 'Bailey Road, Patna', family: 'the Sharma & Verma families' },
};
const S = { ...DEF, ...(store.get(FORM) || {}) };
D = DESIGNS.find(d => d.id === S.design) || DESIGNS[0];
const val = k => (S[k] || '').trim() || EX[S.lang][k] || '';
const dateText = () => {
  const d = S.date ? new Date(S.date + 'T12:00:00') : new Date(Date.now() + 60 * 864e5);
  return d.toLocaleDateString(S.lang === 'hi' ? 'hi-IN' : 'en-IN', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
};
function lines() {   // [text, font, size, colour, top (px from the paper's top)]
  const hi = S.lang === 'hi', T = 'Tiro Devanagari Hindi', Y = 'Yatra One', C = 'Cinzel', G = 'Cormorant Garamond';
  return hi ? [
    ['॥ श्री गणेशाय नमः ॥', T, 17, '#7a1d24', 60],
    ['शुभ विवाह', Y, 44, '#b3202f', 86],
    ['हमारे परिवार में मंगल प्रसंग पर', T, 14, '#5b3a1e', 152], ['आपको सपरिवार सादर आमंत्रित करते हैं', T, 14, '#5b3a1e', 173],
    [val('bride'), Y, 56, '#b3202f', 206], ['संग', T, 20, '#9b6b1f', 276], [val('groom'), Y, 56, '#b3202f', 302],
    ['—', 'rule', 0, '', 386],
    [`दिनांक: ${dateText()}`, T, 16, '#3d2a14', 402], [`शुभ मुहूर्त: ${val('time')}`, T, 16, '#3d2a14', 428],
    [`स्थान: ${val('venue')}`, T, 15, '#3d2a14', 466], [val('city'), T, 15, '#3d2a14', 490],
    [`विनीत: ${val('family')}`, T, 14, '#7a5a2a', 532],
  ] : [
    ['॥ Shri Ganeshaya Namah ॥', T, 17, '#7a1d24', 60],
    ['SHUBH VIVAH', C, 32, '#b3202f', 92],
    ['With the blessings of our elders,', `italic 500 ${17}px`, 17, '#5b3a1e', 148], ['we warmly invite you and your family', `italic 500 ${17}px`, 17, '#5b3a1e', 170],
    [val('bride').toUpperCase(), C, 46, '#b3202f', 210], ['weds', `italic 500 ${24}px`, 24, '#9b6b1f', 270], [val('groom').toUpperCase(), C, 46, '#b3202f', 300],
    ['—', 'rule', 0, '', 380],
    [dateText(), G, 19, '#b3202f', 398], [`Shubh Muhurat · ${val('time')}`, G, 18, '#3d2a14', 424],
    [`Venue: ${val('venue')}`, G, 18, '#3d2a14', 462], [val('city'), G, 18, '#3d2a14', 486],
    [`With love: ${val('family')}`, `italic 500 ${16}px`, 16, '#7a5a2a', 530],
  ];
}

/* ───────── drawing ───────── */
const img = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; });
const PETALS = [...Array(14)].map((_, i) => ({ x: 40 + (i * 97) % 640, s: .6 + ((i * 37) % 10) / 12, o: (i * .43) % 3, r: (i * 53) % 360 }));
function fontOf(l) { const [, f, size] = l; if (f.startsWith('italic')) return `${f} "Cormorant Garamond"`; return `${f === 'Cinzel' ? 600 : f === 'Cormorant Garamond' ? 600 : 400} ${size}px "${f}"`; }
function fitText(c, l, x, y, max) {
  c.font = fontOf(l); let w = c.measureText(l[0]).width;
  if (w > max) { const k = max / w; c.font = fontOf([l[0], l[1].startsWith('italic') ? l[1].replace(/\d+px/, Math.floor(l[2] * k) + 'px') : l[1], Math.floor(l[2] * k)]); }
  c.fillText(l[0], x, y);
}
function rod(c, y, sheen) {
  const x = 108, w = 504, h = 46, g = c.createLinearGradient(0, y, 0, y + h);
  [[0, '#7a5410'], [.22, '#f7d77a'], [.34, '#fff1b8'], [.55, '#e0aa3a'], [.8, '#9b6a14'], [1, '#5e3d08']].forEach(([o, col]) => g.addColorStop(o, col));
  c.save(); c.shadowColor = 'rgba(0,0,0,.35)'; c.shadowBlur = 18; c.shadowOffsetY = 10; c.fillStyle = g; c.beginPath(); c.roundRect(x, y, w, h, 23); c.fill(); c.restore();
  const knob = (cx, r) => { const k = c.createRadialGradient(cx - r * .2, y + h / 2 - r * .3, 1, cx, y + h / 2, r); k.addColorStop(0, '#fff1b8'); k.addColorStop(.55, '#d39a2a'); k.addColorStop(1, '#6e4a0c'); c.fillStyle = k; c.beginPath(); c.arc(cx, y + h / 2, r, 0, 7); c.fill(); };
  knob(x - 5, 17); knob(x + w + 5, 17); knob(360, 21);
  if (sheen > 0 && sheen < 1) { const sx = x - 100 + sheen * (w + 200), s = c.createLinearGradient(sx - 60, 0, sx + 60, 0); s.addColorStop(0, 'rgba(255,255,255,0)'); s.addColorStop(.5, 'rgba(255,255,255,.7)'); s.addColorStop(1, 'rgba(255,255,255,0)'); c.save(); c.beginPath(); c.roundRect(x, y, w, h, 23); c.clip(); c.fillStyle = s; c.fillRect(x, y, w, h); c.restore(); }
}
function scroll(c, A, s, opt = {}) {
  const z = 1 + .04 * E(0, 2, s) + .26 * io(E(3.4, 6.4, s)), ty = -io(E(3.4, 6.4, s)) * 30;
  c.save(); c.translate(360, 600 + ty); c.scale(z, z); c.translate(-360, -600);
  c.drawImage(A.bg, 0, 0, W, H);
  if (opt.topRod) { const v = c.createLinearGradient(0, 0, 0, H); v.addColorStop(0, 'rgba(0,0,0,.25)'); v.addColorStop(.5, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.3)'); c.fillStyle = v; c.fillRect(0, 0, W, H); }
  const u = out(E(.2, 2, s)), px = 152, py = 282, pw = 416, ph = 640;
  c.save(); c.beginPath(); c.rect(px, py, pw, ph * u); c.clip();
  const g = c.createRadialGradient(360, py + ph * .4, 20, 360, py + ph * .4, 420); g.addColorStop(0, '#fffaf0'); g.addColorStop(.6, '#fbf0d9'); g.addColorStop(1, '#efdcb4');
  c.fillStyle = g; c.fillRect(px, py, pw, ph);
  c.strokeStyle = '#c9932c'; c.lineWidth = 2; c.strokeRect(px + 14, py + 10, pw - 28, ph - 20);
  for (let yy = py + 10; yy < py + ph; yy += 20) for (const xx of [px + 31, px + pw - 31]) { c.fillStyle = '#e85d04'; c.beginPath(); c.arc(xx, yy, 10, 0, 7); c.fill(); c.fillStyle = '#ffb000'; c.beginPath(); c.arc(xx, yy, 7, 0, 7); c.fill(); }
  for (let xx = px + 42; xx < px + pw - 40; xx += 24) { c.fillStyle = '#e85d04'; c.beginPath(); c.arc(xx, py + 2, 10, 0, 7); c.fill(); c.fillStyle = '#ffb000'; c.beginPath(); c.arc(xx, py + 2, 7, 0, 7); c.fill(); }
  c.textAlign = 'center'; c.textBaseline = 'top';
  lines().forEach((l, i) => {
    const k = out(E(1.5 + i * .16, 2.2 + i * .16, s)); if (!k) return;
    c.globalAlpha = k;
    if (l[1] === 'rule') { const r = c.createLinearGradient(px + 60, 0, px + pw - 60, 0); r.addColorStop(0, 'rgba(201,147,44,0)'); r.addColorStop(.5, '#c9932c'); r.addColorStop(1, 'rgba(201,147,44,0)'); c.fillStyle = r; c.fillRect(px + 60, py + l[4], pw - 120, 2); }
    else { c.fillStyle = l[3]; fitText(c, l, 360, py + l[4] + (1 - k) * 10, pw - 110); }
  });
  c.globalAlpha = out(E(3.2, 4, s)); c.drawImage(A.logo, 360 - 66, py + 552, 132, 42); c.fillStyle = '#7a5a2a'; c.font = '500 11px "Cormorant Garamond"'; c.fillText('Made with NYOTLY · nyotly.com', 360, py + 596);
  c.globalAlpha = 1; c.restore();
  if (opt.topRod) rod(c, 258, E(2, 3, s));
  rod(c, 268 + u * 634, E(2, 3, s));
  c.restore();
  c.fillStyle = 'rgba(224,36,94,.85)';
  for (const p of PETALS) { const y = -40 + ((s * 90 * p.s + p.o * 400) % 1360), x = p.x + Math.sin(s * 1.5 + p.o) * 30; c.save(); c.translate(x, y); c.rotate((p.r + s * 90) * Math.PI / 180); c.beginPath(); c.ellipse(0, 0, 7, 5, 0, 0, 7); c.fill(); c.restore(); }
}
/* the Retro TV design: the customer's words appear on the old television, one screen after another */
function tvScreens() {
  const hi = S.lang === 'hi', T = 'Tiro Devanagari Hindi', Y = 'Yatra One', C = 'Cinzel', G = 'Cormorant Garamond', it = n => `italic 500 ${n}px`;
  const d = S.date ? new Date(S.date + 'T12:00:00') : new Date(Date.now() + 60 * 864e5), loc = hi ? 'hi-IN' : 'en-IN';
  const day = d.toLocaleDateString(loc, { weekday: 'long' }), date = d.toLocaleDateString(loc, { day: 'numeric', month: 'long', year: 'numeric' });
  return hi ? [
    [1.3, [['शुभ विवाह', Y, 40, '#7a1d24']]],
    [4.0, [['आप सपरिवार', T, 20, '#5b3a1e'], ['सादर आमंत्रित हैं', T, 20, '#5b3a1e']]],
    [6.6, [[val('bride'), Y, 34, '#b3202f'], ['संग', T, 18, '#9b6b1f'], [val('groom'), Y, 34, '#b3202f']]],
    [9.8, [[day, T, 18, '#5b3a1e'], [date, Y, 24, '#7a1d24'], [val('time'), T, 17, '#5b3a1e']]],
    [12.4, [[val('venue'), Y, 21, '#7a1d24'], [val('city'), T, 16, '#5b3a1e'], [`विनीत: ${val('family')}`, T, 13, '#7a5a2a']]],
  ] : [
    [1.3, [['Save the', it(34), 34, '#7a1d24'], ['Date', it(46), 46, '#7a1d24']]],
    [4.0, [['FOR THE WEDDING', C, 18, '#5b3a1e'], ['CEREMONY OF', C, 18, '#5b3a1e']]],
    [6.6, [[val('bride').toUpperCase(), C, 28, '#b3202f'], ['&', it(26), 26, '#9b6b1f'], [val('groom').toUpperCase(), C, 28, '#b3202f']]],
    [9.8, [[day.toUpperCase(), C, 15, '#5b3a1e'], [date, G, 24, '#7a1d24'], [val('time'), G, 18, '#5b3a1e']]],
    [12.4, [[val('venue'), G, 22, '#7a1d24'], [val('city'), G, 17, '#5b3a1e'], [`With love: ${val('family')}`, it(14), 14, '#7a5a2a']]],
  ];
}
function tv(c, plate, s) {
  const z = 1 + .42 * io(E(.2, 4.2, s)), cx = 358, cy = 735;
  c.save(); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy);
  c.drawImage(plate, 0, 0, W, H);
  const x = 243, y = 636, w = 230, h = 194, r = 28;
  const on = E(.8, 1.3, s);
  if (on > 0) {
    c.save(); c.beginPath(); c.roundRect(x, y, w, h, r); c.clip();
    const bh = on < 1 ? Math.max(2, h * on ** 2) : h;
    c.beginPath(); c.rect(x, y + (h - bh) / 2, w, bh); c.clip();
    const g = c.createRadialGradient(x + w / 2, y + h / 2, 10, x + w / 2, y + h / 2, w * .72); g.addColorStop(0, '#fbf1da'); g.addColorStop(.7, '#ecd9b3'); g.addColorStop(1, '#c9ab78');
    c.fillStyle = g; c.fillRect(x, y, w, h);
    c.strokeStyle = 'rgba(139,94,40,.45)'; c.lineWidth = 1; c.strokeRect(x + 12, y + 10, w - 24, h - 20);
    const L = tvScreens(); let i = L.length - 1; while (i > 0 && s < L[i][0]) i--;
    const [st, rows] = L[i], nx = (L[i + 1]?.[0] ?? 15) - st, k = Math.min(out(E(st, st + .5, s)), 1 - E(st + nx - .35, st + nx, s));
    c.textAlign = 'center'; c.textBaseline = 'middle'; c.globalAlpha = Math.max(0, k);
    const gap = 8, hs = rows.map(rw => rw[2] * 1.15), tot = hs.reduce((a, b) => a + b, 0) + gap * (rows.length - 1); let yy = y + h / 2 - tot / 2;
    rows.forEach((rw, j) => { c.fillStyle = rw[3]; fitText(c, rw, x + w / 2, yy + hs[j] / 2, w - 34); yy += hs[j] + gap; });
    c.globalAlpha = 1;
    const cut = L.find(l => s >= l[0] - .12 && s < l[0] + .1);   // a flash of static between screens
    if (cut || on < 1) { for (let n = 0; n < 160; n++) { const q = (Math.sin(n * 91.7 + s * 733) + 1) / 2, q2 = (Math.sin(n * 37.3 + s * 911) + 1) / 2; c.fillStyle = `rgba(${q > .5 ? 255 : 40},${q > .5 ? 250 : 30},${q > .5 ? 240 : 20},.5)`; c.fillRect(x + q * w, y + q2 * h, 3 + q * 14, 2); } }
    c.fillStyle = 'rgba(60,35,10,.07)'; for (let l = y; l < y + h; l += 3) c.fillRect(x, l, w, 1);
    c.fillStyle = `rgba(255,240,210,${.05 + .04 * Math.sin(s * 23)})`; c.fillRect(x, y, w, h);
    const v = c.createRadialGradient(x + w / 2, y + h / 2, w * .3, x + w / 2, y + h / 2, w * .75); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(40,20,5,.45)'); c.fillStyle = v; c.fillRect(x, y, w, h);
    c.restore();
    c.save(); c.globalCompositeOperation = 'screen'; const glow = c.createRadialGradient(x + w / 2, y + h / 2, 40, x + w / 2, y + h / 2, 260); glow.addColorStop(0, 'rgba(255,220,160,.16)'); glow.addColorStop(1, 'rgba(255,220,160,0)'); c.fillStyle = glow; c.fillRect(x - 200, y - 200, w + 400, h + 400); c.restore();
  }
  c.restore();
}
/* the Train Journey design: the customer's words float past the window like the view outside */
function train(c, p, s) {
  const bob = Math.sin(s * 9) * 1.2 + Math.sin(s * 2.3) * .8, x = 88, y = 440, w = 538, h = 337;
  c.save(); c.translate(0, bob); c.drawImage(p.im, 0, 0, W, H);
  c.save(); c.beginPath(); c.roundRect(x, y, w, h, 14); c.clip();
  const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#93b6ea'); g.addColorStop(.6, '#b9d0f1'); g.addColorStop(1, '#e6eefa'); c.fillStyle = g; c.fillRect(x, y, w, h);
  const sun = c.createRadialGradient(x + 40, y + 90, 10, x + 40, y + 90, 260); sun.addColorStop(0, 'rgba(255,255,255,.85)'); sun.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = sun; c.fillRect(x, y, w, h);
  c.fillStyle = 'rgba(255,255,255,.75)';
  for (let i = 0; i < 6; i++) { const cx = x + w + 120 - ((s * (40 + i * 9) + i * 170) % (w + 260)), cy = y + 40 + (i * 53) % 150, r = 26 + (i * 17) % 22; c.beginPath(); c.ellipse(cx, cy, r * 1.8, r * .7, 0, 0, 7); c.ellipse(cx + r, cy - r * .35, r, r * .6, 0, 0, 7); c.ellipse(cx - r * .9, cy - r * .2, r * .8, r * .5, 0, 0, 7); c.fill(); }
  c.fillStyle = 'rgba(90,120,90,.55)'; for (let i = 0; i < 9; i++) { const tx = x + w + 60 - ((s * 160 + i * 97) % (w + 120)); c.beginPath(); c.ellipse(tx, y + h - 6, 30 + (i * 13) % 26, 26 + (i * 7) % 18, 0, Math.PI, 0); c.fill(); }
  const pole = (s * 330) % 900; if (pole < w + 40) { c.fillStyle = 'rgba(70,60,55,.75)'; c.fillRect(x + w - pole, y, 7, h); c.fillRect(x + w - pole - 30, y + 26, 66, 4); }
  const L = tvScreens(); let i = L.length - 1; while (i > 0 && s < L[i][0]) i--;
  const [st, rows] = L[i], end = L[i + 1]?.[0] ?? 15, kin = out(E(st, st + .7, s)), kout = io(E(end - .55, end, s)), dx = (1 - kin) * (w * .8) - kout * (w * .9);
  if (s >= 1.3) {
    c.textAlign = 'center'; c.textBaseline = 'middle'; c.globalAlpha = Math.min(1, kin * 1.4) * (1 - kout * .6);
    const big = rows.map(r => [r[0], r[1].startsWith('italic') ? r[1].replace(/\d+px/, Math.round(r[2] * 1.45) + 'px') : r[1], Math.round(r[2] * 1.45), r[3]]);
    const gap = 8, hs = big.map(r => r[2] * 1.12), tot = hs.reduce((a, b) => a + b, 0) + gap * (big.length - 1); let yy = y + 125 - tot / 2;
    c.shadowColor = 'rgba(255,255,255,.9)'; c.shadowBlur = 14;
    big.forEach((r, j) => { c.fillStyle = r[3]; fitText(c, r, x + w / 2 + dx, yy + hs[j] / 2, w - 70); yy += hs[j] + gap; });
    c.shadowBlur = 0; c.globalAlpha = 1;
  }
  c.restore();
  c.drawImage(p.fg, 80, 540);
  c.restore();
}
function card(c, A, s) {
  const g = c.createRadialGradient(360, 580, 40, 360, 580, 800); g.addColorStop(0, '#fffaf0'); g.addColorStop(1, '#f3e3c3'); c.fillStyle = g; c.fillRect(0, 0, W, H);
  const k = out(E(0, .8, s)), z = .94 + .06 * k + s * .01; c.save(); c.globalAlpha = k; c.translate(360, 600); c.scale(z, z);
  c.drawImage(A.logo, -260, -150, 520, 165); c.textAlign = 'center'; c.textBaseline = 'top';
  c.fillStyle = '#7a1d24'; c.font = 'italic 500 30px "Cormorant Garamond"'; c.fillText(S.lang === 'hi' ? 'अपना वीडियो निमंत्रण बनाएँ' : 'Make your own video invitation', 0, 50);
  c.fillStyle = '#b3202f'; c.font = '600 34px Cinzel'; c.fillText('NYOTLY.COM', 0, 100); c.restore();
}
function brand(c, t, locked) {
  if (t > 1 && t < TOTAL() - D.parts.at(-1)[1]) { c.save(); c.globalAlpha = .9; c.fillStyle = 'rgba(255,250,240,.85)'; c.beginPath(); c.roundRect(W - 168, H - 56, 150, 34, 17); c.fill(); c.fillStyle = '#7a1d24'; c.font = '600 15px Cinzel'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('NYOTLY.com', W - 93, H - 38); c.restore(); }
  if (locked) { c.save(); c.translate(360, 640); c.rotate(-Math.PI / 6); c.fillStyle = 'rgba(255,255,255,.28)'; c.strokeStyle = 'rgba(101,13,37,.25)'; c.lineWidth = 1.5; c.font = '600 54px Cinzel'; c.textAlign = 'center'; c.textBaseline = 'middle';
    for (let i = -3; i <= 3; i++) { c.fillText('PREVIEW · NYOTLY', 0, i * 210); c.strokeText('PREVIEW · NYOTLY', 0, i * 210); } c.restore(); }
}

/* ───────── playing (and recording) the film ───────── */
const CACHE = {}; let A = null, fontsReady = null;
const FONTS = [['Tiro Devanagari Hindi', 'tiro-deva', 'U+0900-097F, U+1CD0-1CF9, U+200C-200D, U+20A8, U+20B9, U+25CC, U+A830-A839, U+A8E0-A8FF'], ['Tiro Devanagari Hindi', 'tiro-latin'], ['Yatra One', 'yatra-deva', 'U+0900-097F, U+1CD0-1CF9, U+200C-200D, U+20A8, U+20B9, U+25CC, U+A830-A839, U+A8E0-A8FF'], ['Yatra One', 'yatra-latin'], ['Cinzel', 'cinzel-600', null, { weight: '600' }], ['Cormorant Garamond', 'cormorant', null, { weight: '500 600' }], ['Cormorant Garamond', 'cormorant-500i', null, { style: 'italic', weight: '500' }]];
async function assets(note) {
  if (CACHE[D.id]) return (A = CACHE[D.id]);
  note('Loading the film… (once)');
  fontsReady ||= Promise.all(FONTS.map(async ([fam, file, range, d = {}]) => { const f = new FontFace(fam, `url(/engine/video/fonts/${file}.woff2)`, { ...d, ...(range ? { unicodeRange: range } : {}) }); document.fonts.add(await f.load()); }));
  await fontsReady;
  const box = document.querySelector('.vm-films') || document.body.appendChild($('div', { class: 'vm-films', 'aria-hidden': 'true' }));
  const vid = (src) => new Promise((ok, no) => { const v = $('video', { src, muted: true, playsinline: true, 'webkit-playsinline': true, preload: 'auto' }); v.muted = true; box.append(v); v.onloadedmetadata = () => ok(v); v.onerror = () => no(new Error('The film could not load. Please check your connection.')); v.load(); });
  const base = BASE(); let at = 0;
  const parts = await Promise.all(D.parts.map(async p => {
    const start = at; at += p[0] === 'clip' ? p[2] : p[1];
    if (p[0] === 'clip') return { k: 'clip', start, len: p[2], v: await vid(base + p[1]) };
    const o = p[2] || {}; return { k: p[0], start, len: p[1], o, im: o.bg || o.plate ? await img(base + (o.bg || o.plate)) : null, fg: o.people ? await img(base + o.people) : null };
  }));
  const sound = new Audio(base + 'sound.v1.m4a'); sound.preload = 'auto';
  return (A = CACHE[D.id] = { parts, logo: await img('/logo-t.webp'), sound, id: D.id });
}
const partAt = t => A.parts.find(p => t < p.start + p.len) || A.parts.at(-1);
function frame(c, t, locked) {
  const p = partAt(t), s = t - p.start;
  if (p.k === 'clip') c.drawImage(p.v, 0, 0, W, H);
  else if (p.k === 'scroll') scroll(c, { ...A, bg: p.im }, s, p.o);
  else if (p.k === 'tv') tv(c, p.im, s);
  else if (p.k === 'train') train(c, p, s);
  else card(c, A, s);
  brand(c, t, locked);
}
let run = null;
function stop() { if (!run) return; run.cancel = true; A?.sound.pause(); A?.parts.forEach(p => p.v?.pause()); run = null; }
/** Plays the film into the canvas from the start. With `record`, also returns the recorded file. */
async function play(c, locked, record, onTime) {
  stop(); const me = run = {};
  const { sound } = A; A.parts.forEach(p => { if (p.v) { p.v.pause(); p.v.currentTime = 0; } }); sound.currentTime = 0;
  let rec = null, chunks = [], type = '';
  if (record) {
    const ac = A.ac ||= new AudioContext(); A.src ||= ac.createMediaElementSource(sound); A.dest ||= ac.createMediaStreamDestination();
    A.src.disconnect(); A.src.connect(ac.destination); A.src.connect(A.dest); await ac.resume();
    type = ['video/mp4;codecs=avc1.42E01F,mp4a.40.2', 'video/mp4;codecs=avc1,mp4a.40.2', 'video/mp4', 'video/webm;codecs=vp9,opus', 'video/webm'].find(m => MediaRecorder.isTypeSupported?.(m)) || '';
    const stream = new MediaStream([...c.canvas.captureStream(30).getVideoTracks(), ...A.dest.stream.getAudioTracks()]);
    rec = new MediaRecorder(stream, { ...(type ? { mimeType: type } : {}), videoBitsPerSecond: 3_500_000, audioBitsPerSecond: 128_000 });
    rec.ondataavailable = e => e.data.size && chunks.push(e.data); rec.start(1000);
  }
  frame(c, 0, locked);
  const first = A.parts[0].v; await Promise.all([sound.play(), first?.play()]);
  return new Promise(done => {
    const tick = () => {
      if (me.cancel) { rec?.stop(); return done(null); }
      const t = sound.currentTime;
      const p = partAt(t);   // keep the film with the music
      for (const q of A.parts) if (q.v && q !== p && !q.v.paused) q.v.pause();
      if (p.v) { if (p.v.paused) { p.v.currentTime = Math.max(0, t - p.start); p.v.play().catch(() => {}); } else if (Math.abs(p.v.currentTime - (t - p.start)) > .3) p.v.currentTime = t - p.start; }
      frame(c, t, locked); onTime(t);
      if (t >= TOTAL() - .05 || sound.ended) {
        run = null;
        if (!rec) return done(null);
        rec.onstop = () => done(new Blob(chunks, { type: (type || 'video/mp4').split(';')[0] })); rec.stop(); return;
      }
      requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  });
}

/* ───────── payment (server-verified) ───────── */
const post = (p, body) => fetch(`/api/video/${p}`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) }).then(async r => ({ ok: r.ok, status: r.status, j: await r.json().catch(() => ({})) }));
let rzpLoad = null;
const loadRazorpay = () => rzpLoad ||= new Promise((ok, no) => { if (globalThis.Razorpay) return ok(); const s = $('script', { src: 'https://checkout.razorpay.com/v1/checkout.js', async: true }); s.onload = ok; s.onerror = () => { rzpLoad = null; no(new Error('The payment window could not load. Please check your connection.')); }; document.head.append(s); });
const paidKey = () => store.get(KEY())?.key || null;
async function checkPaid() {   // a payment started earlier (tab closed before it finished)
  const s = store.get(KEY()); if (!s?.orderId || s.key) return !!s?.key;
  const r = await post('status', { orderId: s.orderId }).catch(() => null);
  if (r?.ok && r.j.paid && r.j.key) { store.set(KEY(), { orderId: s.orderId, key: r.j.key }); return true; }
  return false;
}
async function pay(say) {
  await loadRazorpay();
  const r = await post('checkout', { design: D.id });
  if (!r.ok) throw new Error(r.j.error || 'Could not start the payment. Please try again.');
  store.set(KEY(), { orderId: r.j.orderId });
  return new Promise((ok, no) => {
    const rz = new globalThis.Razorpay({ key: r.j.keyId, order_id: r.j.orderId, amount: r.j.amount, currency: r.j.currency, name: r.j.name, description: r.j.description,
      image: `${location.origin}/icon-192.png`, theme: { color: '#650D25' }, notes: { product: 'video' },
      modal: { ondismiss: () => no(new Error('Payment window closed. Nothing was charged.')) },
      handler: async res => {
        say('Confirming your payment with the bank…');
        const v = await post('verify', res).catch(() => null);
        if (v?.ok && v.j.paid && v.j.key) { store.set(KEY(), { orderId: r.j.orderId, key: v.j.key }); return ok(true); }
        if (v?.ok && v.j.paid && !v.j.live) return no(new Error('Practice payment successful (test mode). Nothing was charged, so the video stays a preview.'));
        no(new Error(v?.j?.error || 'We could not confirm the payment yet. Tap "Check my payment" in a few minutes.'));
      } });
    rz.open();
  });
}

/* ───────── the page ───────── */
export async function mount(root) {
  const canvas = $('canvas', { width: W, height: H, class: 'vm-canvas', 'aria-label': 'Video preview' }), c = canvas.getContext('2d');
  const note = $('p', { class: 'vm-note', role: 'status', 'aria-live': 'polite' }); const say = t => note.textContent = t;
  const bar = $('div', { class: 'vm-bar' }, $('i'));
  const field = (k, label, attrs = {}) => { const id = `vm-${k}`, i = $('input', { id, value: S[k], placeholder: EX[S.lang][k] || '', autocomplete: 'off', ...attrs, oninput: e => { S[k] = e.target.value; store.set(FORM, S); paintPoster(); } }); return $('div', { class: 'vm-f' }, $('label', { for: id, text: label }), i); };
  const form = $('form', { class: 'vm-form', onsubmit: e => e.preventDefault() });
  const paintPoster = () => { if (!A || A.id !== D.id || run) return; const p = A.parts.find(q => ['scroll', 'tv', 'train'].includes(q.k)); if (p.k === 'scroll') scroll(c, { ...A, bg: p.im }, 7.9, p.o); else if (p.k === 'tv') tv(c, p.im, 8); else train(c, p, 8); brand(c, 5, !paidKey()); };
  let cat = new URLSearchParams(location.search).get('category') || 'all';
  if (!CATS.some(([k]) => k === cat)) cat = 'all';
  const cards = DESIGNS.map(d => $('label', { class: 'vm-d', 'data-cats': d.cats.join(' ') }, $('input', { type: 'radio', name: 'design', value: d.id, checked: d.id === D.id, onchange: () => choose(d) }),
      $('span', {}, $('img', { src: `/img/video/${d.id}.webp`, alt: '', width: 120, height: 180, loading: 'lazy' }), $('b', { text: d.name }), $('small', { text: d.about }))));
  const filter = () => { cards.forEach(l => { l.hidden = cat !== 'all' && !l.dataset.cats.split(' ').includes(cat); }); cats.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.c === cat))); };
  const cats = $('div', { class: 'vm-cats', role: 'group', 'aria-label': 'Category' }, ...CATS.map(([k, l]) => { const n = k === 'all' ? DESIGNS.length : DESIGNS.filter(d => d.cats.includes(k)).length;
    return n ? $('button', { type: 'button', 'data-c': k, onclick: () => { cat = k; filter(); const u = new URL(location.href); if (k === 'all') u.searchParams.delete('category'); else u.searchParams.set('category', k); history.replaceState(null, '', u); const first = cards.find(c => !c.hidden && c.querySelector('input').value === D.id) || cards.find(c => !c.hidden); if (first && first.querySelector('input').value !== D.id) { first.querySelector('input').checked = true; choose(DESIGNS.find(d => d.id === first.querySelector('input').value)); } } }, l, $('small', { text: String(n) }))
      : null; }).filter(Boolean));
  const pick = $('fieldset', { class: 'vm-designs' }, $('legend', { text: 'Choose a design' }), ...cards);
  requestAnimationFrame(() => cats.querySelector('[aria-pressed="true"]')?.scrollIntoView({ block: 'nearest', inline: 'center' }));
  filter(); if (cat !== 'all' && !D.cats.includes(cat)) { D = DESIGNS.find(d => d.cats.includes(cat)); S.design = D.id; cards.forEach(l => { const i = l.querySelector('input'); i.checked = i.value === D.id; }); }
  const choose = async d => { stop(); D = d; S.design = d.id; store.set(FORM, S); setBuy(); progress(0); c.fillStyle = '#2a1a12'; c.fillRect(0, 0, W, H); try { await assets(say); say(''); paintPoster(); } catch (e) { say(e.message); } };
  const draw = () => {
    form.replaceChildren(
      $('fieldset', { class: 'vm-lang' }, $('legend', { text: 'Language of the scroll' }),
        ...[['hi', 'हिन्दी Hindi'], ['en', 'English']].map(([v, l]) => $('label', {}, $('input', { type: 'radio', name: 'lang', value: v, checked: S.lang === v, onchange: () => { S.lang = v; store.set(FORM, S); draw(); paintPoster(); } }), $('span', { text: l })))),
      $('p', { class: 'vm-hint', text: S.lang === 'hi' ? 'Type in Hindi (हिन्दी) for the best look, or in English letters.' : 'Type the names as they should appear.' }),
      $('div', { class: 'vm-two' }, field('bride', "Bride's name", { maxlength: 24 }), field('groom', "Groom's name", { maxlength: 24 })),
      $('div', { class: 'vm-two' }, field('date', 'Wedding date', { type: 'date' }), field('time', 'Muhurat / time', { maxlength: 28 })),
      field('venue', 'Venue', { maxlength: 40 }), field('city', 'Area and city', { maxlength: 40 }),
      field('family', S.lang === 'hi' ? 'Invited by (विनीत)' : 'Invited by', { maxlength: 44 }));
  };
  draw();
  const prev = $('button', { type: 'button', class: 'vm-btn vm-quiet' }, '▶ Play preview');
  const buy = $('button', { type: 'button', class: 'vm-btn' }, `Get HD video · ₹${VIDEO_PRICE}`);
  const check = $('button', { type: 'button', class: 'vm-link', hidden: true }, 'Check my payment');
  const busy = on => [prev, buy].forEach(b => b.disabled = on);
  const setBuy = () => { const k = !!paidKey(); buy.textContent = k ? '⬇ Make & save my HD video' : `Get HD video · ₹${VIDEO_PRICE}`; check.hidden = k || !store.get(KEY())?.orderId; };
  const progress = t => bar.firstChild.style.width = `${Math.min(100, t / TOTAL() * 100)}%`;
  prev.onclick = async () => {
    if (run) { stop(); prev.textContent = '▶ Play preview'; return; }
    busy(true);
    try { await assets(say); say('Playing the preview. The PREVIEW mark goes away in the paid video.'); prev.textContent = '■ Stop'; prev.disabled = false; await play(c, !paidKey(), false, progress); say(''); }
    catch (e) { say(e.message); } finally { busy(false); prev.textContent = '▶ Play preview'; paintPoster(); }
  };
  const make = async () => {
    if (!('MediaRecorder' in window) || !canvas.captureStream) { say('This phone cannot make videos in the browser. Please use Chrome on Android, or Safari on iPhone (iOS 17 or later).'); return; }
    busy(true);
    try {
      await assets(say); say('Making your HD video… it plays once while it records (about 1 minute). Please keep this screen open.');
      const blob = await play(c, false, true, progress); if (!blob) return;
      const ext = blob.type.includes('mp4') ? 'mp4' : 'webm', name = `${val('bride')}-${val('groom')}-invitation.${ext}`.replace(/[^\p{L}\p{N}.-]+/gu, '-');
      const file = new File([blob], name, { type: blob.type });
      if (navigator.canShare?.({ files: [file] })) { say('Your video is ready. Choose WhatsApp or "Save video".'); try { await navigator.share({ files: [file], title: 'Wedding invitation' }); } catch {} }
      const a = $('a', { href: URL.createObjectURL(blob), download: name }); document.body.append(a); a.click(); a.remove();
      say(`Your video is ready (${(blob.size / 1048576).toFixed(1)} MB). You can make it again any time on this phone at no extra cost.`);
    } catch (e) { say(e.message || 'The video could not be made. Please try again.'); }
    finally { busy(false); paintPoster(); }
  };
  buy.onclick = async () => {
    if (paidKey()) return make();
    busy(true); say('');
    try { await pay(say); setBuy(); say('Payment received — thank you! Now making your clean HD video.'); busy(false); await make(); }
    catch (e) { say(e.message); } finally { busy(false); setBuy(); }
  };
  check.onclick = async () => { say('Checking…'); say(await checkPaid() ? 'Payment found — tap "Make & save my HD video".' : 'No completed payment yet. If money was taken, it is matched within 15 minutes.'); setBuy(); paintPoster(); };
  root.replaceChildren($('div', { class: 'vm' },
    $('div', { class: 'vm-stage' }, canvas, bar),
    $('div', { class: 'vm-side' }, cats, pick, form, $('div', { class: 'vm-actions' }, prev, buy, check), note,
      $('button', { type: 'button', class: 'vm-link vm-pdf', onclick: () => { if (!S.bride.trim() || !S.groom.trim()) { say('Please add both names first. Then the PDF is filled in for you.'); return; } store.set(FORM, S); openPdf({ video: true }); } }, 'Free PDF invitation with these details →'),
      $('p', { class: 'vm-small', text: `The free preview carries a PREVIEW mark. ₹${VIDEO_PRICE} gives the clean HD video (with a small NYOTLY mark), made on your phone. Change the details and make it again any time on this phone, free.` }))));
  setBuy(); checkPaid().then(setBuy);
  try { await assets(say); say(''); paintPoster(); } catch (e) { say(e.message); }
}

const root = document.getElementById('video-maker'); if (root) mount(root);
