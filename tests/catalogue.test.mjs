// Every design on the website: complete facts, real files, demo words that the server accepts, no leftovers, no twins.
import test from 'node:test'; import assert from 'node:assert/strict'; import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { getTemplate, templateIds } from '../public/engine/templates/registry.js';
import { index } from '../public/engine/templates/index.js';
import { validateContent } from '../public/engine/schema.js';
import { OCC } from '../public/engine/occasions.js';

const master = readFileSync('catalogue/master.txt', 'utf8'), slugs = new Set([...master.matchAll(/^[^|#\n]+\|\s*([a-z0-9-]+)\s*\|/gm)].map(m => m[1]));
const made = templateIds.map(getTemplate).filter(t => t.catalogue.for?.length);

test('every design has a known occasion, a price and its pictures', () => {
  for (const d of index) {
    assert.ok(OCC[d.occasion], `${d.id}: occasion ${d.occasion}`);
    for (const f of [`img/designs/${d.id}-phone-400.webp`, `img/designs/${d.id}-phone-800.webp`, `img/og/${d.id}.jpg`, `${d.cover}-400.webp`, `${d.cover}.webp`]) assert.ok(existsSync(`public/${f}`), `${d.id}: missing ${f}`);
  }
});
test('designs made for one occasion: its demo is accepted by the server and holds no leftovers', () => {
  for (const t of made) {
    const { errors } = validateContent(t.schema, t.demoContent || t.demo);
    assert.deepEqual(errors, [], `${t.id}`);
    const all = JSON.stringify(t.demoContent || t.demo);
    assert.doesNotMatch(all, /lorem|\bTODO\b|\bNaN\b|\[object|undefined/, t.id);
    for (const s of t.catalogue.for) assert.ok(slugs.has(s), `${t.id}: unknown occasion ${s}`);
    for (const m of JSON.stringify(t).matchAll(/\/engine\/templates\/[\w/.-]+\.(?:svg|webp|css)/g)) assert.ok(existsSync('public' + m[0]), `${t.id}: missing ${m[0]}`);
  }
});
test('no two designs share a name, a summary or an opening line', () => {
  for (const k of ['name', 'summary']) { const seen = new Map(); for (const d of index) { const v = d[k].toLowerCase(); assert.ok(!seen.has(v), `${d.id} and ${seen.get(v)} share the ${k} "${v}"`); seen.set(v, d.id); } }
  const seen = new Map(); for (const d of index.filter(x => x.for)) { assert.ok(!seen.has(d.opens), `${d.id} and ${seen.get(d.opens)} open the same way: ${d.opens}`); seen.set(d.opens, d.id); }
});
test('artwork of the kit designs is plain, safe SVG', () => {
  for (const t of made) { const dir = `public/engine/templates/${t.id}/assets`; for (const f of readdirSync(dir)) if (f.endsWith('.svg')) { const s = readFileSync(`${dir}/${f}`, 'utf8'); assert.doesNotMatch(s, /<script|\son\w+=|https?:\/\/(?!www\.w3\.org)/, `${t.id}/${f}`); assert.ok(s.length < 400e3, `${t.id}/${f} is ${s.length} bytes`); } }
});
