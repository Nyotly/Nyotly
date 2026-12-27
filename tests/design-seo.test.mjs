// A signature design's extra search content: right lengths, the real price, and links that exist.
import test from 'node:test'; import assert from 'node:assert/strict'; import { build } from 'esbuild'; import { existsSync } from 'node:fs';
const out = await build({ stdin: { contents: "export * from './src/seo.ts'; export * from './src/design-seo.ts'; export { insideHTML } from './src/inside.ts'", resolveDir: process.cwd(), loader: 'ts' }, bundle: true, write: false, format: 'esm', platform: 'neutral' });
const m = await import('data:text/javascript;base64,' + Buffer.from(out.outputFiles[0].text).toString('base64'));
const { index } = await import('../public/engine/templates/index.js'), { SIGNATURE } = await import('../public/engine/prices.js');
test('extra search content is the right length, uses the real price and leaves other designs alone', () => {
  for (const [id, x] of Object.entries(m.DESIGN_SEO)) {
    const k = index.find(d => d.id === id); assert.ok(k, id);
    const d = { ...k, price: SIGNATURE[id] ?? k.price, url: `https://nyotly.com/invitations/${id}`, buyUrl: '/b', previewUrl: `/preview/${id}`, phone: `/img/designs/${id}-phone`, tag: 'Wedding', occasionLabel: 'Wedding', category: 'wedding' };
    const meta = m.designMeta(d); assert.ok(meta.title.length <= 60, `title ${meta.title.length}`); assert.ok(meta.description.length >= 110 && meta.description.length <= 158, `description ${meta.description.length}`);
    const html = m.designHTML(d); assert.ok(!html.includes('{price}') && html.includes(`₹${d.price}`)); assert.equal((html.match(/<h1/g) || []).length, 1); assert.ok(html.includes(x.faq[0][0]));
    for (const p of x.images) assert.ok(existsSync('public' + p), p);
    const ld = JSON.parse(/<script[^>]*>(.*)<\/script>/s.exec(m.designLD(d))[1]), pr = ld['@graph'].find(g => g['@type'] === 'Product'); assert.equal(pr.offers.price, String(d.price)); assert.ok(!pr.aggregateRating && !pr.review);
    const plain = { ...d, id: 'royal-burgundy-wedding-001', name: 'Royal Burgundy' }; assert.ok(!m.designHTML(plain).includes('dseo')); assert.match(m.designMeta(plain).title, /^Royal Burgundy Wedding Invitation/);
  }
});
