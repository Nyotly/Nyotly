import test from 'node:test';
import assert from 'node:assert/strict';
import { readdirSync, readFileSync, existsSync } from 'node:fs';

const T = new URL('../public/engine/templates/', import.meta.url);

test('every design theme is whole: no leftover merge marks and every bracket closed', () => {
  for (const id of readdirSync(T)) {
    const f = new URL(`${id}/theme.css`, T); if (!existsSync(f)) continue;
    const s = readFileSync(f, 'utf8').replace(/\/\*[\s\S]*?\*\//g, '').replace(/url\("[^"]*"\)/g, 'url()');
    assert.ok(!/^(<{7}|={7}$|>{7})/m.test(s), `${id}: merge mark`);
    assert.equal(s.split('{').length, s.split('}').length, `${id}: brackets`);
  }
});
