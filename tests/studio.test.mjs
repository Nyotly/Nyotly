// NYOTLY Studio: a design is data, never code, and nobody reaches another person's draft. Run: npm test
import test from 'node:test'; import assert from 'node:assert/strict';
import { cleanDoc, blankDoc, safeUrl, videoOf, KINDS, LIMIT } from '../public/engine/studio/model.js';
import { LAYOUTS, PALETTES, startDoc } from '../public/engine/studio/ideas.js';
import { validateContent } from '../public/engine/schema.js';
import { getTemplate } from '../public/engine/templates/registry.js';

test('hostile documents are reduced to safe data', () => {
  const evil = { secs: [{ k: '__proto__', h: 1e9, bg: { f: 'url(javascript:1)', i: { src: 'https://evil.test/x.png' }, t: { id: '../../x' } }, objs: [
    { t: 'text', s: '<img src=x onerror=alert(1)>', c: 'red;background:url(//evil)', f: 'x"}body{', onclick: 'x', x: NaN, z: 1e9 }, { t: 'art', src: '/etc/passwd' }, { t: 'img', src: 'https://evil.test/a.png' }, { t: 'script', s: 'x' },
    { t: 'btn', s: 'Go', act: 'link', url: 'javascript:alert(1)' }] }], pal: ['red', '#fff"'], constructor: { x: 1 } };
  const d = cleanDoc(evil), s = d.secs[0], j = JSON.stringify(d);
  assert.equal(s.k, 'free'); assert.ok(s.h <= 3000); assert.deepEqual(s.objs.map(o => o.t), ['text', 'btn']);
  for (const bad of ['javascript:', 'evil.test', 'onclick', 'url(', '..', 'body{']) assert.ok(!j.includes(bad), bad);
  assert.ok(s.objs[0].z <= 220); assert.equal(s.objs[1].url, undefined);
});
test('a document cannot grow without limit, and cleaning is stable', () => {
  const d = cleanDoc({ secs: Array.from({ length: 200 }, () => ({ k: 'free', objs: Array.from({ length: 500 }, () => ({ t: 'text', s: 'a' })) })) });
  assert.ok(d.secs.length <= LIMIT.secs); assert.ok(d.secs.reduce((n, s) => n + s.objs.length, 0) <= LIMIT.total); assert.deepEqual(cleanDoc(d), d);
});
test('only https links, and only YouTube or Vimeo play on the page', () => {
  assert.equal(safeUrl('http://a.com'), ''); assert.equal(safeUrl('https://u:p@a.com'), ''); assert.equal(safeUrl('data:text/html,x'), '');
  assert.match(videoOf('https://youtu.be/dQw4w9WgXcQ').src, /youtube-nocookie/); assert.equal(videoOf('https://evil.test/embed').src, undefined);
});
test('blank is blank; starter layouts are valid for every occasion', () => {
  const b = blankDoc(); assert.equal(b.secs.length, 1); assert.equal(b.secs[0].objs.length, 0);
  for (const occ of new Set(PALETTES.flatMap(p => p.occ || p.o || []))) for (const l of LAYOUTS) { const d = startDoc(l.id || l.k || l[0], occ); assert.ok(d.secs.length > 1); assert.deepEqual(cleanDoc(d), JSON.parse(JSON.stringify(d))); }
});
test('the server keeps the Studio document through validation, for both prices', () => {
  for (const [t, price] of [['studio-wedding-001', 999], ['studio-celebration-001', 499]]) {
    const c = getTemplate(t); assert.ok(c); assert.equal(c.catalogue.price, price);
    const v = validateContent(c.schema, { cover: { partnerA: 'A', partnerB: 'B', date: '2027-02-14' }, studio: { doc: startDoc('classic', 'wedding') } }).value;
    assert.ok(v.studio.doc.secs.some(s => s.k === 'rsvp')); assert.equal(v.rsvp.show, true); assert.ok(Object.keys(KINDS).length >= 18);
  }
});
test('only the two Studio products are kept out of the catalogue, never a real design such as studio-opening-001', async () => {
  const src = (await import('node:fs')).readFileSync('src/catalogue.ts', 'utf8'); assert.match(src, /id=not\.in\.\(studio-wedding-001,studio-celebration-001\)/); assert.doesNotMatch(src, /not\.like\.studio/);
  assert.ok(!getTemplate('studio-opening-001').studio);
});
test('ready looks keep every word, photo and own object, use only our artwork, and leave nothing behind', async () => {
  const { READY, applyLook, looksFor } = await import('../public/engine/studio/looks.js'), fs = await import('node:fs'), pub = new URL('../public', import.meta.url).pathname;
  assert.ok(READY.length >= 20); assert.equal(new Set(READY.map(l => l.id)).size, READY.length); assert.equal(looksFor('birthday')[0].o.includes('birthday'), true);
  for (const occ of ['wedding', 'birthday', 'other']) for (const how of ['classic', 'blank']) {
    let d = startDoc(how, occ); const own = d.secs.map(s => s.objs.map(o => o.s || o.src)); let h0;
    for (const L of READY) {
      const n = applyLook(d, L.id), c = n.secs[0], art = c.objs.filter(o => o.lk), mine = c.objs.filter(o => !o.lk); assert.deepEqual(cleanDoc(n), n, L.id); assert.equal(n.look, L.id);
      const want = typeof L.art === 'function' ? L.art(c.h).length : L.art.length; assert.equal(art.length, want, `${L.id}: artwork refused`); for (const o of art) assert.ok(fs.existsSync(pub + o.src), o.src);
      if (c.bg.t) assert.ok(fs.existsSync(`${pub}/engine/studio/tex/${c.bg.t.id}.webp`)); if (c.bg.p) assert.ok(fs.existsSync(`${pub}/engine/studio/tex/p-${c.bg.p.id}.svg`), c.bg.p.id);
      if (how === 'classic') assert.deepEqual(n.secs.map(s => s.objs.filter(o => !o.lk).map(o => o.s || o.src)), own); else assert.ok(mine.some(o => o.bind === 'names'));
      assert.ok(Math.min(...mine.map(o => o.y)) >= L.room[0] - 1, L.id); d = n; h0 ??= n.secs.length; assert.equal(n.secs.length, h0);
    }
  }
  const photo = cleanDoc({ occ: 'wedding', secs: [{ k: 'cover', bg: { i: { src: 'media:00000000-0000-4000-8000-000000000000' } } }] }), kept = applyLook(photo, 'rajwada').secs[0]; assert.equal(kept.objs.length, 0); assert.ok(kept.bg.i);
});
test('openings: old invitations keep theirs, unknown papers and seals are refused', async () => {
  const { PAPERS } = await import('../public/engine/studio/model.js'), fs = await import('node:fs'); assert.deepEqual(cleanDoc({ open: { t: 'envelope' } }).open, { t: 'envelope', c: '@3', c2: '@4', s: '', m: '', x: 'plain', e: 'letters', sh: 'poured' });
  const o = cleanDoc({ open: { t: 'letter', x: '../x', e: 'url(', sh: 'constructor' } }).open; assert.deepEqual([o.t, o.x, o.e, o.sh], ['letter', 'plain', 'letters', 'poured']);
  for (const p of PAPERS.slice(1)) assert.ok(fs.existsSync(new URL(`../public/engine/studio/tex/p-${p}.svg`, import.meta.url)), p);
});
test('functions: the photo style is kept, bad values are dropped, and new pages use it', () => {
  const d = cleanDoc({ secs: [{ k: 'events', st: { cards: 'photo', shot: 'petal' } }, { k: 'function', st: { cards: 'photo', shot: '"><script>' } }] });
  assert.deepEqual([d.secs[0].st.cards, d.secs[0].st.shot, d.secs[1].st.shot], ['photo', 'petal', undefined]);
  assert.equal(startDoc('classic', 'wedding').secs.find(s => s.k === 'events').st.cards, 'photo');
});
