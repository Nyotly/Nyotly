import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs';
const html = fs.readFileSync('public/signature.html', 'utf8'), js = fs.readFileSync('public/js/signature.js', 'utf8'), css = fs.readFileSync('public/signature.css', 'utf8');
test('Signature: one price everywhere, and all three ways to reach us', () => {
  assert.equal((html.match(/₹4999/g) || []).length, 3); assert.match(html, /"price":"4999"/);
  assert.match(html, /ig\.me\/m\/nyotly/); assert.match(html, /mailto:support@nyotly\.com/); assert.match(html, /id="s-wa"/);
});
test('Signature: every picture used exists', () => {
  const names = [...js.matchAll(/'([a-z-]+) (?:tl|br|top|side|foot)'/g)].map(m => m[1]);
  assert.ok(names.length > 10);
  for (const n of [...names, 'door-l', 'door-r']) assert.ok(fs.existsSync(`public/img/signature/${n}.webp`), n);
});
test('Signature: nothing typed is stored or sent by the page itself', () => { assert.doesNotMatch(js, /localStorage|sessionStorage|fetch\(|sendBeacon|innerHTML/); assert.match(css, /prefers-reduced-motion/); });
