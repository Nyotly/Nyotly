// NYOTLY — painted pictures in place of drawn ones. A design keeps its drawings as SVG, with the parts that move; scripts/art/bake.py lights every still part of them and saves it as a picture.
// paint(svg, P) answers like svg(markup), but looks the drawing up in P first. What changes from one invitation to the next (a road) stands in <g class="is-raah">…</g> and is passed on as it is.
const RAAH = /<g class="is-raah">([\s\S]*?)<\/g>/g;
export const key = t => { let a = 5381; for (const c of t.replace(RAAH, '<g class="is-raah"></g>')) a = (a * 33 ^ c.codePointAt(0)) >>> 0; return a.toString(36); };
export const paint = (svg, P) => (t, ...cls) => { const q = P[key(t)]; if (!q) return svg(t, ...cls); const r = [...t.matchAll(RAAH)].map(m => m[1]); let i = 0; return svg(q.replace(RAAH, () => `<g class="is-raah">${r[i++] ?? ''}</g>`), ...cls); };
