// A place built in 3D and drawn beforehand, one step at a time: the guest's scroll walks the camera through it. Between two steps the nearer view
// is enlarged around the vanishing point while the next one comes in, so the walk is smooth with few pictures.
//   const F = film({ dir, count, wide:{dir,count,size,vp}, tall:{…}, depth: step => metres to what stands ahead, step: metres per picture });
//   a set may give has: [steps that were drawn] when it has fewer pictures than steps
//   F.need(0, 16) loads pictures first · F.rest() the others, coarse to fine · F.on(canvas) returns draw(step, W, H)
// Pictures are shared between the opening and the page. Until a picture has arrived the nearest one that has is shown, so nothing is ever blank.
export function film({ tall, wide, depth, step, src }) {
  const sets = { tall: { ...tall, im: [] }, wide: { ...wide, im: [] } }, hooks = new Set(), kind = () => innerWidth > innerHeight * .95 ? 'wide' : 'tall'; let queue = [], busy = 0;
  const has = (S, i) => !S.has || S.has.includes(i), down = (S, i) => { while (i > 0 && !has(S, i)) i--; return i; }, up = (S, i) => { while (i < S.count - 1 && !has(S, i)) i++; return i; };
  const load = (k, i, first) => new Promise(done => { const S = sets[k], m = S.im[i]; if (m) return done(m); const e = S.im[i] = new Image(); e.decoding = 'async'; if (first) e.fetchPriority = 'high'; e.onload = () => { (e.decode?.() || Promise.resolve()).catch(() => {}).then(() => { e.ok = true; hooks.forEach(f => f(k, i)); done(e); }); }; e.onerror = () => { S.im[i] = null; done(null); }; e.src = src(k, i); });
  const pump = () => { while (busy < 4 && queue.length) { const [k, i] = queue.shift(); busy++; load(k, i).then(() => { busy--; pump(); }); } };
  const near = (S, i) => { for (let d = 0; d < tall.count; d++) { if (S.im[i - d]?.ok) return i - d; if (S.im[i + d]?.ok) return i + d; } return -1; };
  const api = { tall, wide, kind,
    need: (a, b) => { const k = kind(); return Promise.all(Array.from({ length: b - a + 1 }, (_, n) => a + n).filter(i => has(sets[k], i)).map(i => load(k, i, true))); },
    rest: () => { const k = kind(), n = sets[k].count, lite = navigator.connection?.saveData, order = []; for (const s of lite ? [6, 3] : [8, 4, 2, 1]) for (let i = 0; i < n; i += s) { const j = down(sets[k], i); if (!order.includes(j)) order.push(j); } queue = order.filter(i => has(sets[k], i) && !sets[k].im[i]).map(i => [k, i]); pump(); },
    /** what is in view goes to the front of the line */
    soon: i => { const k = kind(), S = sets[k], a = down(S, Math.floor(i)); queue.sort((x, y) => Math.abs(x[1] - a) - Math.abs(y[1] - a)); if (!S.im[a]) { load(k, a); } },
    onload: f => { hooks.add(f); return () => hooks.delete(f); },
    on: canvas => { const x = canvas.getContext('2d', { alpha: false }); let w0 = 0, h0 = 0, cw, ch;
      const put = (S, im, sc, a) => { const [iw, ih] = S.size, k = Math.max(cw / iw, ch / ih) * sc, vx = S.vp[0], vy = S.vp[1], base = Math.max(cw / iw, ch / ih), ox = (cw - iw * base) / 2, oy = (ch - ih * base) * (S.anchor ?? .5), px = ox + iw * base * vx, py = oy + ih * base * vy; x.globalAlpha = a; x.drawImage(im, px - iw * k * vx, py - ih * k * vy, iw * k, ih * k); };
      return (at, W, H) => { if (!W || !H) return; const S = sets[kind()]; if (W !== w0 || H !== h0) { w0 = W; h0 = H; const q = Math.min(1.6, devicePixelRatio || 1, S.size[1] * 1.25 / H); cw = canvas.width = Math.round(W * q); ch = canvas.height = Math.round(H * q); x.imageSmoothingQuality = 'high'; }
        at = Math.max(0, Math.min(S.count - 1, at)); const i = down(S, Math.floor(at)), j = up(S, i + 1), t = (at - i) / Math.max(1, j - i), a = S.im[i]?.ok ? i : near(S, i); if (a < 0) return; const D = depth(a), far = (at - a) * step(a), sc = Math.max(.72, Math.min(2.6, D / Math.max(.45, D - far))); put(S, S.im[a], sc < 1 ? 1 : sc, 1);
        if (a === i && t > .002 && S.im[j]?.ok) { put(S, S.im[j], Math.max(1, sc * (Math.max(.45, D - step(i) * (j - i)) / D)), t * t * (3 - 2 * t)); } x.globalAlpha = 1; }; } };
  return api;
}
