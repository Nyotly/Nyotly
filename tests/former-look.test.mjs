// A rebuilt design never changes an invitation made before it: the former look is kept beside the new one.
import test from 'node:test'; import assert from 'node:assert/strict'; import { readdirSync, existsSync, readFileSync } from 'node:fs';
import { wantsFormer } from '../public/engine/templates/setup.js'; import { validateContent } from '../public/engine/schema.js';
const T = new URL('../public/engine/templates/', import.meta.url), ids = readdirSync(T).filter(d => existsSync(new URL(`${d}/config.js`, T)));
const all = await Promise.all(ids.map(async id => (await import(new URL(`${id}/config.js`, T))).default)), rebuilt = all.filter(c => c.own && c.since);   // a rebuilt design carries the date it changed; a design born with its own page has nothing to keep
test('who gets the former look', () => { const c = { since: '2026-12-25T20:35:15Z' }, w = i => wantsFormer(c, i);
  assert.equal(w({ made: '2026-12-25T20:35:14Z' }), true); assert.equal(w({ made: '2026-12-26T01:00:00.5+00:00' }), false); assert.equal(w({ made: '2026-12-26T01:00:00+05:30' }), true);
  for (const made of [null, undefined, '', 'x']) assert.equal(w({ made }), true); assert.equal(w(undefined), false); assert.equal(w({ made: '2026-01-01', isDemo: true }), false);
  assert.equal(w({ made: '2026-01-01', look: 'new' }), false); assert.equal(w({ made: '2027-01-01', look: 'was' }), true); assert.equal(w({ made: '2027-01-01', look: '<b>' }), false); assert.equal(wantsFormer({}, { made: null }), false); });
test('every rebuilt design has kept its former look, with the same words and parts', async () => { assert.ok(rebuilt.length >= 5); for (const c of rebuilt) {
  assert.ok(Date.parse(c.since) > 0, `${c.id}: no date (run scripts/keep-look.mjs)`); const was = (await import(new URL(`${c.id}/was/config.js`, T))).default; assert.equal(was.id, c.id); assert.ok(!was.own, c.id); assert.ok(existsSync(new URL(`${c.id}/was/theme.css`, T)), c.id);
  const v = validateContent(c.schema, c.demo).value; assert.deepEqual(validateContent(was.schema, v).value, v, c.id); assert.deepEqual(validateContent(was.schema, v).errors, [], c.id);
  for (const f of ['was/config.js', 'was/theme.css']) for (const [, u] of readFileSync(new URL(`${c.id}/${f}`, T), 'utf8').matchAll(/\/engine\/templates\/([a-z0-9\/.-]+\.(?:svg|webp))/g)) assert.ok(existsSync(new URL(u, T)), `${c.id}: ${u} is gone`); } });
test('the owner’s choice of look is one of two words', () => { const c = rebuilt[0]; for (const [a, b] of [['new', 'new'], ['was', 'was'], ['x', ''], [undefined, '']]) assert.equal(validateContent(c.schema, { ...c.demo, page: { look: a } }).value.page.look, b); });
