import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { createHash } from 'node:crypto';
const R = new URL('../', import.meta.url), P = new URL('public', R).pathname, D = `${P}/assets/nyotly-birthday`;
const man = JSON.parse(readFileSync(`${D}/asset-manifest.json`, 'utf8')), by = new Map(man.assets.map(a => [a.id, a]));
const png = f => { const b = readFileSync(f); return { w: b.readUInt32BE(16), h: b.readUInt32BE(20), alpha: b[25] === 6 || b[25] === 4 }; };

test('every birthday picture in the list exists, with its true size and transparency', () => {
  assert.equal(by.size, man.assets.length, 'IDs are unique');
  for (const a of man.assets) {
    assert.ok(existsSync(P + a.path), a.path); assert.ok(existsSync(P + a.webPath), a.webPath);
    if (a.format === 'png') { const s = png(P + a.path); assert.deepEqual([s.w, s.h], [a.width, a.height], a.id); assert.ok(a.transparent && s.alpha, `${a.id} transparency`); }
  }
});
test('no birthday picture is missing from the list', () => {
  const listed = new Set(man.assets.flatMap(a => [a.path, a.webPath]));
  assert.deepEqual(readdirSync(D, { withFileTypes: true }).filter(e => e.isDirectory()).map(e => e.name).sort(), man.categories.map(c => c.folder).sort());
  for (const c of man.categories) for (const f of readdirSync(`${D}/${c.folder}`)) assert.ok(listed.has(`/assets/nyotly-birthday/${c.folder}/${f}`), f);
});
test('the original sheets are kept exactly as supplied', () => {
  assert.equal(man.referenceSheets.length, 23);
  for (const s of man.referenceSheets) assert.equal(createHash('sha256').update(readFileSync(new URL(s.file, R))).digest('hex'), s.sha256, s.file);
});
test('fixed numbers, worded panels and the film shield are for reference only, never public', () => {
  const ref = man.referencePieces.map(r => r.id);
  for (const id of ['number-balloon-18', 'number-balloon-30', 'theme-superhero', 'ui-rsvp', 'ui-countdown', 'ui-music']) assert.ok(ref.includes(id), id);
  for (const r of man.referencePieces) { assert.ok(r.file.startsWith('design-library/')); assert.ok(existsSync(new URL(r.file, R)), r.file); assert.ok(!by.has(r.id), r.id); }
});
test('separate digits 0 to 9 share one height, so any birthday can be written', () => {
  const d = [...'0123456789'].map(n => by.get(`digit-gold-${n}`)); assert.ok(d.every(Boolean));
  assert.equal(new Set(d.map(a => a.height)).size, 1);
});
