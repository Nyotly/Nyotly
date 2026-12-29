import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs';
const html = fs.readFileSync('public/signature.html', 'utf8'), js = fs.readFileSync('public/js/signature.js', 'utf8'), css = fs.readFileSync('public/signature.css', 'utf8');
test('Signature: one price everywhere, and all three ways to reach us', () => {
  assert.equal((html.match(/₹4999/g) || []).length, 3); assert.match(html, /"price":"4999"/);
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
