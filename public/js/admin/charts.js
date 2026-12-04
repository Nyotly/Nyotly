// Command Centre · charts — small hand-drawn SVG charts sharing one palette and one tooltip.
// Every chart has a text summary for screen readers and a "Show as table" switch.
import { $, num, reduce } from './core.js';

const NS = 'http://www.w3.org/2000/svg';
const S = (tag, attrs = {}) => { const el = document.createElementNS(NS, tag); for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v); return el; };
const panelW = (half = false) => { const w = innerWidth; let x = w >= 1100 ? w - 256 - 56 - 38 : w >= 720 ? w - 84 - 56 - 38 : w - 32 - 38;
  if (half && w >= 1000) x = (x - 14) / 2;                               // chart sits in a two-column row
  return Math.round(Math.max(280, Math.min(1180, x))); };
const nice = max => { if (max <= 4) return 4; const p = 10 ** Math.floor(Math.log10(max)), m = max / p; return (m <= 1 ? 1 : m <= 2 ? 2 : m <= 5 ? 5 : 10) * p; };

function tableOf(labels, series) {
  return $('details', { class: 'cc-astable' }, $('summary', { text: 'Show as table' }),
    $('div', { class: 'cc-tablewrap' }, $('table', { class: 'cc-table' },
      $('thead', {}, $('tr', {}, $('th', { text: '' }), series.map(s => $('th', { text: s.name })))),
      $('tbody', {}, labels.map((l, i) => $('tr', {}, $('th', { text: l }), series.map(s => $('td', { text: s.values[i] == null ? '—' : num(s.values[i]) }))))))));
}

/** Line chart. series: [{name, values[], tone:'gold'|'teal'|'ghost'}] — 'ghost' = previous period, dashed. */
export function lineChart({ labels, series, summary, height = 220, half = false }) {
  const W = panelW(half), H = height, pad = { l: 34, r: 10, t: 12, b: 26 };
  const max = nice(Math.max(1, ...series.flatMap(s => s.values.filter(v => v != null))));
  const n = labels.length, x = i => pad.l + (n === 1 ? (W - pad.l - pad.r) / 2 : i * (W - pad.l - pad.r) / (n - 1)), y = v => pad.t + (H - pad.t - pad.b) * (1 - v / max);
  const svg = S('svg', { viewBox: `0 0 ${W} ${H}`, class: 'cc-chart', role: 'img', 'aria-label': summary, preserveAspectRatio: 'none', style: `aspect-ratio:${W}/${H}` });
  for (let k = 0; k <= 4; k++) { const v = max * k / 4, yy = y(v); svg.append(S('line', { x1: pad.l, x2: W - pad.r, y1: yy, y2: yy, class: 'cc-grid' })); const t = S('text', { x: pad.l - 6, y: yy + 4, class: 'cc-axis', 'text-anchor': 'end' }); t.textContent = num(v); svg.append(t); }
  const fit = Math.max(2, Math.floor((W - pad.l - pad.r) / 64)), step = Math.max(1, Math.ceil(n / fit));   // ~64px per date label
  labels.forEach((l, i) => { if ((i % step && i !== n - 1) || (i !== n - 1 && i % step === 0 && n - 1 - i < step * .7 && i)) return; const t = S('text', { x: x(i), y: H - 6, class: 'cc-axis', 'text-anchor': i === 0 ? 'start' : i === n - 1 ? 'end' : 'middle' }); t.textContent = l; svg.append(t); });
  for (const s of [...series].reverse()) {
    const pts = s.values.map((v, i) => v == null ? null : [x(i), y(v)]).filter(Boolean);
    if (!pts.length) continue;
    const d = pts.map((p, i) => `${i ? 'L' : 'M'}${p[0].toFixed(1)},${p[1].toFixed(1)}`).join('');
    if (s.tone === 'gold') svg.append(S('path', { d: `${d}L${pts[pts.length - 1][0]},${H - pad.b}L${pts[0][0]},${H - pad.b}Z`, class: 'cc-area' }));
    svg.append(S('path', { d, class: `cc-line is-${s.tone || 'gold'}`, pathLength: '1' }));
    if (pts.length === 1) svg.append(S('circle', { cx: pts[0][0], cy: pts[0][1], r: 4, class: `cc-pt is-${s.tone || 'gold'}` }));
  }
  const cursor = S('line', { y1: pad.t, y2: H - pad.b, class: 'cc-cursor', opacity: 0 }); svg.append(cursor);
  const tip = $('div', { class: 'cc-tip', hidden: true });
  const wrap = $('figure', { class: 'cc-figure' }, $('div', { class: 'cc-chart-box' }, svg, tip),
    $('figcaption', { class: 'cc-legend' }, series.map(s => $('span', { class: `cc-key is-${s.tone || 'gold'}` }, s.name))), tableOf(labels, series));
  const show = ev => {
    const r = svg.getBoundingClientRect(), px = (ev.clientX - r.left) / r.width * W;
    const i = Math.max(0, Math.min(n - 1, Math.round((px - pad.l) / ((W - pad.l - pad.r) / Math.max(1, n - 1)))));
    cursor.setAttribute('x1', x(i)); cursor.setAttribute('x2', x(i)); cursor.setAttribute('opacity', 1);
    tip.hidden = false; tip.replaceChildren($('b', { text: labels[i] }), ...series.map(s => $('span', { class: `cc-key is-${s.tone || 'gold'}` }, `${s.name}: `, $('b', { text: s.values[i] == null ? '—' : num(s.values[i]) }))));
    const left = x(i) / W * r.width; tip.style.left = `${Math.min(Math.max(left, 70), r.width - 70)}px`;
  };
  svg.addEventListener('pointermove', show); svg.addEventListener('pointerdown', show);
  svg.addEventListener('pointerleave', () => { tip.hidden = true; cursor.setAttribute('opacity', 0); });
  return wrap;
}

/** Vertical bars (e.g. by hour). Stacked when given two series. */
export function barChart({ labels, series, summary, height = 180, every = 3 }) {
  const W = panelW(); if (W < 520) every = Math.max(every, 6);
  const H = height, pad = { l: 34, r: 6, t: 10, b: 24 };
  const tot = labels.map((_, i) => series.reduce((a, s) => a + (s.values[i] || 0), 0));
  const max = nice(Math.max(1, ...tot)), n = labels.length, bw = (W - pad.l - pad.r) / n;
  const y = v => (H - pad.t - pad.b) * v / max;
  const svg = S('svg', { viewBox: `0 0 ${W} ${H}`, class: 'cc-chart', role: 'img', 'aria-label': summary, preserveAspectRatio: 'none', style: `aspect-ratio:${W}/${H}` });
  for (let k = 0; k <= 4; k++) { const v = max * k / 4, yy = H - pad.b - y(v); svg.append(S('line', { x1: pad.l, x2: W - pad.r, y1: yy, y2: yy, class: 'cc-grid' })); const t = S('text', { x: pad.l - 6, y: yy + 4, class: 'cc-axis', 'text-anchor': 'end' }); t.textContent = num(v); svg.append(t); }
  labels.forEach((l, i) => {
    let base = H - pad.b;
    series.forEach(s => { const h = y(s.values[i] || 0); if (h > 0) { svg.append(S('rect', { x: pad.l + i * bw + bw * .16, y: base - h, width: bw * .68, height: h, rx: Math.min(3, bw * .2), class: `cc-bar is-${s.tone || 'gold'}`, style: `--d:${i * 18}ms` })); base -= h; } });
    if (i % every === 0) { const t = S('text', { x: pad.l + i * bw + bw / 2, y: H - 6, class: 'cc-axis', 'text-anchor': 'middle' }); t.textContent = l; svg.append(t); }
  });
  const tip = $('div', { class: 'cc-tip', hidden: true });
  const show = ev => { const r = svg.getBoundingClientRect(), i = Math.max(0, Math.min(n - 1, Math.floor(((ev.clientX - r.left) / r.width * W - pad.l) / bw))); tip.hidden = false;
    tip.replaceChildren($('b', { text: labels[i] }), ...series.map(s => $('span', { class: `cc-key is-${s.tone || 'gold'}` }, `${s.name}: `, $('b', { text: num(s.values[i] || 0) }))));
    tip.style.left = `${Math.min(Math.max((pad.l + i * bw + bw / 2) / W * r.width, 70), r.width - 70)}px`; };
  svg.addEventListener('pointermove', show); svg.addEventListener('pointerdown', show); svg.addEventListener('pointerleave', () => { tip.hidden = true; });
  return $('figure', { class: 'cc-figure' }, $('div', { class: 'cc-chart-box' }, svg, tip),
    series.length > 1 ? $('figcaption', { class: 'cc-legend' }, series.map(s => $('span', { class: `cc-key is-${s.tone || 'gold'}` }, s.name))) : null, tableOf(labels, series));
}

/** Ranked list with thin bars — readable on any screen (used instead of wide tables). */
export function barList(rows, { label, value, sub, empty = 'Nothing recorded in this period.', fmt = num } = {}) {
  if (!rows?.length) return $('p', { class: 'cc-hint cc-pad', text: empty });
  const max = Math.max(1, ...rows.map(value));
  return $('ol', { class: 'cc-barlist' }, rows.map((r, i) => $('li', { style: `--w:${(value(r) / max * 100).toFixed(1)}%;--d:${i * 40}ms` },
    $('span', { class: 'cc-bl-l' }, $('span', { text: label(r) }), sub && sub(r) ? $('small', { text: sub(r) }) : null), $('b', { class: 'cc-bl-v', text: fmt(value(r)) }))));
}

/** Funnel: steps [{label, n, note}] — bar = share of the first step; drop-off shown between steps. */
export function funnel(steps) {
  const top = Math.max(1, steps[0].n);
  return $('ol', { class: 'cc-funnel' }, steps.map((s, i) => {
    const prev = i ? steps[i - 1].n : null, drop = prev ? Math.round((1 - s.n / prev) * 100) : null;
    return $('li', { class: s.note ? 'is-soon' : '', style: `--w:${Math.max(2, s.n / top * 100).toFixed(1)}%;--d:${i * 90}ms` },
      $('div', { class: 'cc-fn-head' }, $('span', { class: 'cc-fn-n', text: String(i + 1).padStart(2, '0') }), $('b', { text: s.label }),
        $('span', { class: 'cc-fn-v' }, s.note ? $('small', { text: s.note }) : [$('b', { text: num(s.n) }), $('small', { text: ` · ${Math.round(s.n / top * 100)}%` })])),
      $('div', { class: 'cc-fn-bar' }, $('i')),
      i && !s.note && prev ? $('p', { class: `cc-fn-drop${drop > 70 ? ' is-high' : ''}`, text: `${drop}% did not continue from the step before` }) : null);
  }));
}
export const animateIn = el => { if (!reduce) el.classList.add('is-drawing'); return el; };
