import test from 'node:test'; import assert from 'node:assert/strict';
import { index } from '../public/engine/templates/index.js'; import { getTemplate, templateIds } from '../public/engine/templates/registry.js'; import { BIG, SMALL, PRICE, SIGNATURE } from '../public/engine/prices.js';
test('every design is sold at the price list, and cards and checkout agree', () => {
  const seen = new Set();
  for (const d of index) { const o = d.for?.[0]; seen.add(o);
    const want = SIGNATURE[d.id] ?? (BIG.has(o) || d.occasion === 'corporate' ? PRICE.big : SMALL.has(o) ? PRICE.small : d.occasion === 'wedding' ? PRICE.wedding : PRICE.standard);
    assert.equal(d.price, want, d.id); assert.equal(getTemplate(d.id).catalogue.price, want, d.id); }
  for (const o of [...BIG, ...SMALL]) { assert.ok(seen.has(o), `no design for ${o}`); assert.ok(!(BIG.has(o) && SMALL.has(o)), o); }
  assert.ok(templateIds.length > index.length);
});
test('designed from scratch: the price follows the photos', async () => {
  const { planOf, upgradeCost } = await import('../public/engine/studio/plan.js'), { cleanDoc } = await import('../public/engine/studio/model.js');
  const m = 'media:00000000-0000-4000-8000-000000000001', img = { t: 'img', src: m, x: 0, y: 0, w: 100, h: 100 }, c = (secs, more = {}, content = {}) => ({ studio: { doc: cleanDoc({ secs, ...more }) }, ...content });
  assert.ok(JSON.stringify(c([{ k: 'cover', bg: { i: { src: m } }, objs: [img] }])).includes(m), 'the sample really holds a photo');
  assert.equal(planOf(c([{ k: 'cover' }, { k: 'rsvp' }])), 1); assert.equal(planOf(c([{ k: 'cover', bg: { i: { src: m } }, objs: [img] }, { k: 'rsvp' }])), 1);
  assert.equal(planOf(c([{ k: 'cover' }, { k: 'free', bg: { i: { src: m } }, objs: [img] }])), 2); assert.equal(planOf(c([{ k: 'cover' }, { k: 'free', hide: true, bg: { i: { src: m } }, objs: [img] }])), 1);
  const g = { gallery: { items: [{ image: { ref: m } }] } }; assert.equal(planOf(c([{ k: 'cover' }, { k: 'gallery' }], {}, g)), 2); assert.equal(planOf(c([{ k: 'cover' }], {}, g)), 1);
  assert.equal(planOf(c([{ k: 'cover' }], { gp: true })), 3); assert.equal(planOf(c([{ k: 'cover' }], { gp: 'yes' })), 1);
  assert.deepEqual([upgradeCost(1, 2), upgradeCost(1, 3), upgradeCost(2, 3), upgradeCost(3, 1)], [500, 1500, 1000, 0]);
});
