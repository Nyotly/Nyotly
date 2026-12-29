import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs';
const html = fs.readFileSync('public/signature.html', 'utf8'), js = fs.readFileSync('public/js/signature.js', 'utf8'), css = fs.readFileSync('public/signature.css', 'utf8');
test('Signature: one price everywhere, and all three ways to reach us', () => {
  assert.ok((html.match(/₹4999/g) || []).length >= 3); assert.doesNotMatch(html.replace(/₹(4999|299|499)\b/g, ''), /₹\d/); assert.match(html, /"price":"4999"/);
  assert.match(html, /ig\.me\/m\/nyotly/); assert.match(html, /mailto:support@nyotly\.com/); assert.match(html, /id="s-wa"/);
});
test('Signature: every picture used exists', () => {
  const names = [...js.matchAll(/'([a-z-]+) (?:tl|br|top|side|foot)'/g)].map(m => m[1]);
  assert.ok(names.length > 10);
  for (const n of names) for (const k of ['', '-s']) assert.ok(fs.existsSync(`public/img/signature/${n}${k}.webp`), n + k);
});
test('Signature: nothing typed is stored or sent by the page itself', () => { assert.doesNotMatch(js, /localStorage|sessionStorage|fetch\(|sendBeacon/); assert.match(css, /prefers-reduced-motion/); });
test('Signature: its openings belong to no design in the catalogue, and no animation is defined twice', () => {
  const list = fs.readFileSync('public/engine/openings/list.js', 'utf8'), kinds = [...html.matchAll(/data-o="(\w+)"/g)].map(m => m[1]);
  assert.equal(kinds.length, 4); for (const k of kinds) { assert.doesNotMatch(list, new RegExp(`\\b${k}:`)); assert.match(js, new RegExp(`\\n  ${k}\\(`)); }
  const frames = [...css.matchAll(/@keyframes ([\w-]+)/g)].map(m => m[1]); assert.equal(new Set(frames).size, frames.length);
});
test('Signature and the wedding card designer page are public and say the same rules everywhere', () => {
  const read = f => fs.readFileSync(f, 'utf8'), landing = read('src/landing.ts');
  assert.doesNotMatch(html, /noindex/); assert.match(read('src/catalogue.ts'), /'signature', 'wedding-card-designer', 'birthday-card-designer', 'housewarming-card-designer'/);
  for (const f of ['public/signature.html', 'public/refund-policy.html', 'public/terms.html', 'public/pricing.html', 'public/help.html']) assert.match(read(f), /three rounds of changes|Three rounds/i, f);
  for (const f of ['public/signature.html', 'public/refund-policy.html', 'src/landing.ts', 'src/seo.ts']) assert.match(read(f), /before (<b>)?design work starts/, f);
  assert.equal((landing.match(/price: 4999 }/g) || []).length, 3);
  for (const f of ['og-signature.jpg', ...['wedding', 'birthday', 'housewarming'].flatMap(k => [`og-${k}-card-designer.jpg`, `${k}-card-designer.webp`])]) assert.ok(fs.existsSync(`public/img/landing/${f}`), f);
  for (const [, id] of landing.matchAll(/\['([\w-]+-001)', '/g)) assert.ok(fs.existsSync(`public/img/designs/${id}-phone-400.webp`), id);
});
