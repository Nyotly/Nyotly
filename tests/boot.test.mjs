// A guest must never be left on "Preparing your invitation…" because one file is slow or blocked.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const read = f => readFileSync(new URL(`../public/${f}`, import.meta.url), 'utf8');
test('the invitation page loads its watchdog before the invitation code', () => {
  const html = read('invite.html'), a = html.indexOf('<script src="/engine/boot.js"></script>'), b = html.indexOf('/engine/guest.js');
  assert.ok(a > 0 && a < b);
  assert.doesNotMatch(read('engine/boot.js'), /^\s*import /m);
});
test('lettering from another server never holds an invitation back', () => {
  const js = read('engine/guest.js');
  assert.match(js, /if \(wait\) setTimeout\(res, wait\)/);
  for (const call of js.match(/loadCss\((?:config\.theme\.fonts|fontsUrl\(doc, content\))[^\]]*?\)(?=[,\]])/g)) assert.match(call, /FONT_WAIT/);
});
