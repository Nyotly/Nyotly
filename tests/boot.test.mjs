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
test('code is never kept by browsers without checking for a newer copy', async () => {
  const { globSync } = await import('node:fs');
  const rules = read('_headers').split(/\n(?=\/)/).filter(r => /Cache-Control:.*(?:immutable|max-age=(?!0)\d)/.test(r)).map(r => r.split('\n')[0].trim());
  const rx = rules.map(r => new RegExp(`^${r.replace(/[.+?^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*')}$`));
  const code = globSync('**/*.{js,css,html}', { cwd: new URL('../public/', import.meta.url) }).map(f => `/${f}`);
  assert.ok(code.length > 100);
  assert.deepEqual(code.filter(f => rx.some(r => r.test(f))), []);
});
test('no code imports the song list from the address browsers kept for a year', () => {
  for (const f of ['music', 'schema', 'editor', 'templates/setup']) assert.doesNotMatch(read(`engine/${f}.js`), /music\/library/);
});
