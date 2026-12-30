// A customer's new invitation must never start with somebody else's name from the sample (a school, a company, a band). Run: npm test
import test from 'node:test'; import assert from 'node:assert/strict'; import { build } from 'esbuild'; import { mkdtempSync } from 'node:fs'; import { tmpdir } from 'node:os'; import { join } from 'node:path'; import { pathToFileURL } from 'node:url';
import { templateIds, getTemplate } from '../public/engine/templates/registry.js';
const out = join(mkdtempSync(join(tmpdir(), 'ny-')), 's.mjs'); await build({ entryPoints: ['src/start.ts'], bundle: true, format: 'esm', outfile: out, logLevel: 'error' });
const { cleanStart } = await import(pathToFileURL(out));
test('sample schools, companies and hosts never start on a new card', () => { let seen = 0;
  for (const id of templateIds) { const c = getTemplate(id); if (!c?.schema) continue; const o = cleanStart(c, 'Asha', 'Ravi', '2027-02-20'); seen++; assert.equal(o.cover.partnerA, 'Asha'); for (const v of Object.values(o)) for (const x of Object.values(v)) if (Array.isArray(x)) assert.equal(x.length, 0); }
  assert.ok(seen > 200);
  for (const [id, k] of [['annual-function-001', 'subtitle'], ['awards-night-001', 'subtitle'], ['college-fest-001', 'subtitle'], ['dj-night-001', 'subtitle'], ['sports-day-001', 'subtitle'], ['film-screening-001', 'heading'], ['photography-exhibition-001', 'heading']]) {
    const c = getTemplate(id); assert.ok(c.demo.cover[k], id); assert.notEqual(cleanStart(c, 'Asha', '', '').cover[k], c.demo.cover[k], id); } });
test('no design shows the word demo in its sample text, except beside phone numbers', () => { const bad = [];
  const walk = (o, p, id) => { if (typeof o === 'string') { if (/\bdemo\b/i.test(o.replace(/\(demo numbers\)|demo tables?/gi, ''))) bad.push(`${id} ${p}: ${o.slice(0, 60)}`); } else if (o && typeof o === 'object') for (const k in o) walk(o[k], `${p}.${k}`, id); };
  for (const id of templateIds) walk(getTemplate(id)?.demo, 'demo', id); assert.deepEqual(bad, []); });
