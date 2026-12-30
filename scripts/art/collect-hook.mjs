// for bake.mjs: party-kit/paint.js answers with the drawing itself and writes down its markup
import { registerHooks } from 'node:module'; const pub = new URL('../../public', import.meta.url).href;
registerHooks({ resolve(s, c, next) { return /^\/(engine|motion|js|img)\//.test(s) ? next(pub + s, c) : next(s, c); },
  load(u, c, next) { return u.endsWith('/party-kit/paint.js') ? { format: 'module', shortCircuit: true, source: 'export const paint = svg => t => { (globalThis.LIKHA ||= new Set()).add(t); return svg(t); };' } : next(u, c); } });
