import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { createHash } from 'node:crypto';
const R = new URL('../', import.meta.url), P = new URL('public', R).pathname, D = `${P}/assets/nyotly-housewarming`;
const man = JSON.parse(readFileSync(`${D}/asset-manifest.json`, 'utf8')), by = new Map(man.assets.map(a => [a.id, a]));
const png = f => { const b = readFileSync(f); return { w: b.readUInt32BE(16), h: b.readUInt32BE(20), alpha: b[25] === 6 || b[25] === 4 }; };

test('every housewarming picture in the list exists, with its true size and transparency', () => {
  assert.equal(by.size, man.assets.length, 'IDs are unique');
  for (const a of man.assets) {
    assert.ok(existsSync(P + a.path), a.path); assert.ok(existsSync(P + a.webPath), a.webPath);
    if (a.format === 'webp') { const b = readFileSync(P + a.path); assert.equal(b.toString('latin1', 8, 12), 'WEBP', a.id); }
    if (a.format === 'png') { const s = png(P + a.path); assert.deepEqual([s.w, s.h], [a.width, a.height], a.id); assert.ok(a.transparent && s.alpha, `${a.id} transparency`); }
  }
});
test('no housewarming picture is missing from the list', () => {
  const listed = new Set(man.assets.flatMap(a => [a.path, a.webPath]));
  assert.deepEqual(readdirSync(D, { withFileTypes: true }).filter(e => e.isDirectory()).map(e => e.name).sort(), man.categories.map(c => c.folder).sort());
  for (const c of man.categories) for (const f of readdirSync(`${D}/${c.folder}`)) assert.ok(listed.has(`/assets/nyotly-housewarming/${c.folder}/${f}`), f);
});
test('the original sheets are kept exactly as supplied', () => {
  assert.equal(man.referenceSheets.length, 13);
  for (const s of man.referenceSheets) assert.equal(createHash('sha256').update(readFileSync(new URL(s.file, R))).digest('hex'), s.sha256, s.file);
});
test('pictures meant to fade into each other share one size', () => {
  for (const [a, b] of [['window-day', 'window-night'], ['room-before', 'room-after']]) assert.deepEqual([by.get(a).width, by.get(a).height], [by.get(b).width, by.get(b).height], `${a} and ${b}`);
});
