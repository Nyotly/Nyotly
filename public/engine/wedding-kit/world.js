// One place that the whole invitation happens in. A design draws the place once, as layers; each part of the page gives a camera pose, and the
// camera travels from pose to pose as the guest reads, with a little weight to it, so nothing jumps and the place never goes away.
//   world(K, { host, draw(pose, W, H, time), stops: [[element, poseOnArrival, poseOnLeaving?, { gate }], …] })
// Poses are plain numbers. `gate` on a stop: the way in to that part leads through an archway; draw() gets it as pose.gate, 0 to 1.
import { onScroll } from '../openings/shell.js';
const clamp = v => Math.min(1, Math.max(0, v)), ease = t => t * t * (3 - 2 * t), mix = (a, b, t) => { const o = {}; for (const k in a) o[k] = a[k] + ((b[k] ?? a[k]) - a[k]) * t; return o; };
export function world(K, { host, draw, stops, base }) {
  const { root, win, still } = K, S = stops.filter(s => s[0] && !s[0].hidden).map(([el, a, b, o = {}]) => ({ el, a: { ...base, ...a }, b: { ...base, ...a, ...b }, o })); let P = null, goal = null, id = 0, last = 0, W = 0, H = 0;
  const aim = () => { W = host.clientWidth; H = host.clientHeight; const mid = H * .5, R = S.map(s => s.el.getBoundingClientRect()); let i = 0; R.forEach((r, k) => { if (r.top <= mid) i = k; }); const s = S[i], r = R[i], n = S[i + 1], p = clamp((mid - r.top) / Math.max(1, r.height)); let q = still ? s.a : mix(s.a, s.b, p), gate = 0;
    const span = H * (n?.o.gate ? .62 : .42); if (n) { const d = R[i + 1].top - mid; if (d < span) { const t = 1 - d / span; if (!still) q = mix(q, n.a, ease(t) * .5); if (n.o.gate) gate = t * .5; } } if (i) { const d = mid - r.top, sp = H * (s.o.gate ? .62 : .42); if (d < sp) { const t = d / sp; if (!still) q = mix(S[i - 1].b, q, .5 + ease(t) * .5); if (s.o.gate) gate = .5 + t * .5; } } goal = { ...q, gate: still ? 0 : gate }; };
  const step = t => { id = 0; const dt = Math.min(60, t - (last || t)) || 16; last = t; if (!P || still) P = { ...goal }; else { const k = 1 - Math.exp(-dt / 130); let far = 0; for (const x in goal) { const d = goal[x] - P[x]; far = Math.max(far, Math.abs(d)); P[x] += d * (x === 'gate' ? Math.min(1, k * 1.7) : k); } if (far < .0008) P = { ...goal }; else ask(); } draw(P, W, H, t); };
  const ask = () => { id ||= win.requestAnimationFrame(step); }, go = () => { aim(); if (!id) last = 0; ask(); }; onScroll(root, go, K.cleanups); const ro = new win.ResizeObserver(go); ro.observe(root); K.cleanups?.push(() => { ro.disconnect(); win.cancelAnimationFrame(id); }); go(); return { go };
}
