import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { getWeddingAsset, getWeddingAssets, getDressPalette, weddingCategories } from '../public/engine/wedding-assets/index.js';
const R = new URL('../', import.meta.url), P = new URL('public', R).pathname, D = `${P}/assets/nyotly-wedding`;
const man = JSON.parse(readFileSync(`${D}/asset-manifest.json`, 'utf8'));
const png = f => { const b = readFileSync(f); return { w: b.readUInt32BE(16), h: b.readUInt32BE(20), alpha: b[25] === 6 || b[25] === 4 }; };

test('every catalogued artwork file exists, with its true size and transparency', () => {
  assert.equal(new Set(man.assets.map(a => a.id)).size, man.assets.length, 'IDs are unique');
  for (const a of man.assets) {
    assert.ok(existsSync(P + a.path), a.path); assert.ok(existsSync(P + a.webPath), a.webPath);
    if (a.format === 'png') { const s = png(P + a.path); assert.deepEqual([s.w, s.h], [a.width, a.height], a.id); if (a.transparent) assert.ok(s.alpha, `${a.id} transparency`); }
  }
});
test('no artwork file is missing from the catalogue, and the 28 folders exist', () => {
  const listed = new Set(man.assets.flatMap(a => [a.path, a.webPath]));
  assert.equal(man.categories.length, 28);
  for (const c of man.categories) for (const f of readdirSync(`${D}/${c.folder}`)) if (/\.(png|webp)$/.test(f)) assert.ok(listed.has(`/assets/nyotly-wedding/${c.folder}/${f}`), f);
});
test('original sheets are kept, and pieces with the unofficial "N" are never public', () => {
  for (const s of man.referenceSheets) assert.ok(existsSync(new URL(s.file, R)), s.file);
  assert.ok(man.referencePieces.length); for (const r of man.referencePieces) { assert.ok(r.file.startsWith('design-library/')); assert.ok(existsSync(new URL(r.file, R))); assert.equal(getWeddingAsset(r.id), null); }
});
test('guest information and food artwork is in place', () => {
  for (const id of ['info-venue', 'info-map', 'info-parking', 'info-valet', 'info-hotel', 'info-airport', 'info-railway', 'info-bus', 'info-pickup-car', 'info-weather', 'weather-rain', 'weather-sunny', 'weather-night', 'hotel-key', 'info-wheelchair', 'info-coordinator', 'info-gift', 'info-phone', 'info-help-desk', 'food-mithila-thali', 'food-chaat', 'food-live-counter', 'food-buffet', 'food-mithai', 'food-desserts', 'food-kids-plate', 'food-handi-flowers']) assert.ok(getWeddingAsset(id)?.ready, id);
  assert.equal(getWeddingAssets('diet').length, 6); assert.ok(getWeddingAssets('guest-information').length > 12); assert.ok(getWeddingAssets('food-and-dining').length > 20);
});
test('every ritual picture Rajwada can show exists in the library', async () => {
  const src = (await import('node:fs')).readFileSync(new URL('../public/engine/templates/rajwada-wedding-001/own.js', import.meta.url), 'utf8');
  const block = src.slice(src.indexOf('const RITUALS'), src.indexOf('const evIcon')), ids = [...block.matchAll(/', '([a-z0-9-]+)'\]/g)].map(m => m[1]);
  assert.equal(ids.length, 14);
  for (const id of ids) assert.ok(getWeddingAsset(id)?.ready, id);
});
test('gifts, stationery and photo artwork: samples stay out of normal searches, blank cards are ready', () => {
  for (const id of ['blessing-thali-b', 'shagun-envelopes-om', 'gift-registry-clipboard', 'gift-hamper-lily', 'return-favours', 'gift-box-lotus-tag', 'guestbook-maroon', 'upload-moments', 'photo-camera', 'upload-card', 'photo-prints-e', 'countdown-board-e-blank', 'hourglass-a', 'calendar-heart-c', 'live-stream-player-f', 'qr-frame-f-blank', 'calendar-f-blank']) assert.ok(getWeddingAsset(id)?.ready, id);
  const blank = getWeddingAssets('blank').map(a => a.id), all = getWeddingAssets('stationery').map(a => a.id);
  for (const n of ['save-the-date', 'rsvp', 'itinerary', 'schedule', 'table-number', 'place-card', 'thank-you', 'wishes', 'countdown', 'calendar', 'qr-invite']) assert.ok(blank.includes(`card-${n}-blank`), n);
  for (const id of ['countdown-board-e', 'upload-qr-sign-a', 'countdown-board-d', 'stopwatch-c']) assert.equal(getWeddingAsset(id).ready, false, id);
  for (const n of ['schedule', 'guest-pass', 'place-card', 'table-number', 'countdown', 'calendar', 'qr-invite']) { assert.equal(getWeddingAsset(`card-${n}`).ready, false, n); assert.ok(!all.includes(`card-${n}`)); }
});
test('the registry finds artwork by ID, category and tag', () => {
  assert.equal(weddingCategories().length, 28); assert.equal(getWeddingAsset('nothing-here'), null);
  assert.equal(getWeddingAsset('outfit-women-haldi').category, 'dress-code-fashion');
  for (const q of ['dress-code', 'floral-elements', '12-floral-elements', 'wedding-events', 'lotus']) assert.ok(getWeddingAssets(q).length > 2, q);
  assert.equal(getWeddingAssets('floral-elements').length, getWeddingAssets('12-floral-elements').length);
  assert.ok(getWeddingAssets('opening', { includeDrafts: true }).length > getWeddingAssets('opening').length); assert.ok(getWeddingAssets('haldi', { tags: ['women'] }).some(a => a.id === 'outfit-women-haldi'));
  assert.equal(getDressPalette('Haldi').colours.length, 4); assert.equal(getDressPalette('unknown'), null);
  const by = new Map(man.assets.map(a => [a.id, a])); for (const a of getWeddingAssets('', { includeDrafts: true })) { const m = by.get(a.id); assert.deepEqual([a.src, a.width, a.height, a.transparent, a.category], [m.webPath, m.width, m.height, m.transparent, m.category], a.id); }
});
test("the groom's own Haldi and Mehendi pictures are ready; palms with painted initials are never picked", () => {
  for (const id of ['groom-haldi-f', 'groom-mehendi-f']) { const a = getWeddingAsset(id); assert.ok(a.ready, id); assert.equal(a.png, null); assert.ok(existsSync(P + a.src)); }
  assert.equal(getWeddingAssets('haldi', { tags: ['groom', 'picture'] }).length, 6);
  for (const id of ['groom-mehendi-b', 'groom-mehendi-d']) assert.equal(getWeddingAsset(id).ready, false, id);
});
