// Shared Three.js helpers for NYOTLY scenes (procedural paper, emboss, glow, image textures).
import { CanvasTexture, SRGBColorSpace } from 'three';

/* ───────── procedural textures ───────── */
export function canvas(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return c; }
export function tex(c, srgb = true) { const t = new CanvasTexture(c); if (srgb) t.colorSpace = SRGBColorSpace; t.anisotropy = 4; return t; }
export const motif = new Path2D('M35 12c6 5 6 15 0 20-6-5-6-15 0-20zM35 32c-8 0-14 5-17 11 8 1 14-4 17-11zM35 32c8 0 14 5 17 11-8 1-14-4-17-11zM35 32v14');
const noiseTiles = {};
export function noise(ctx, w, h, a) {
  if (!noiseTiles[a]) noiseTiles[a] = canvas(128, 128, (c) => { const d = c.createImageData(128, 128); for (let i = 0; i < d.data.length; i += 4) { const v = Math.random() < .5 ? 0 : 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = Math.random() * a * 1.6; } c.putImageData(d, 0, 0); });
  ctx.save(); ctx.fillStyle = ctx.createPattern(noiseTiles[a], 'repeat'); ctx.fillRect(0, 0, w, h); ctx.restore();
}
export function pattern(ctx, w, h, style, lw = 2.2, step = 96) {
  ctx.save(); ctx.strokeStyle = style; ctx.lineWidth = lw; ctx.lineCap = 'round';
  for (let y = -40, r = 0; y < h + 40; y += step * .86, r++) for (let x = (r % 2) * step / 2 - 40; x < w + 40; x += step) { ctx.save(); ctx.translate(x, y); ctx.scale(step / 70, step / 70); ctx.stroke(motif); ctx.restore(); }
  ctx.restore();
}
export function glowTexture(inner = 'rgba(255,240,205,1)', mid = 'rgba(242,184,75,.45)') {
  return tex(canvas(256, 256, (c, w) => { const g = c.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); g.addColorStop(0, inner); g.addColorStop(.35, mid); g.addColorStop(1, 'rgba(242,184,75,0)'); c.fillStyle = g; c.fillRect(0, 0, w, w); }));
}
export function loadImageTexture(src, size = 1024) {
  return new Promise(res => { const im = new Image(); im.decoding = 'async'; im.onload = () => { const r = im.naturalHeight / im.naturalWidth || 1; res(tex(canvas(size, Math.round(size * r), (c, w, h) => c.drawImage(im, 0, 0, w, h)))); }; im.onerror = () => res(null); im.src = src; });
}
// give the browser a chance to handle taps/scroll between heavy setup steps
export const breathe = () => new Promise(r => (window.scheduler?.yield ? scheduler.yield().then(r) : setTimeout(r, 0)));
