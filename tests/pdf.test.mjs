import test from 'node:test'; import assert from 'node:assert/strict';
import { makePdf } from '../public/engine/pdf/file.js';
test('the PDF file is well formed: every object is where the index says, links are safe', async () => {
  const jpg = new Uint8Array([255, 216, 255, 217]), L = url => ({ x: 10, y: 20, w: 30, h: 40, url });
  const b = Buffer.from(await makePdf([{ jpg, w: 4, h: 8, W: 390, H: 780, links: [L('https://wa.me/91?text=a%2Cb'), L('https://x.y/(z)\\ जानकी')] }, { jpg, w: 4, h: 8, W: 390, H: 780, links: [] }], { title: 'जानकी & Rohan' }).arrayBuffer()), s = b.toString('latin1');
  assert.match(s, /^%PDF-1\.4/); assert.match(s, /%%EOF\n$/); const at = +s.match(/startxref\n(\d+)/)[1]; assert.equal(s.slice(at, at + 4), 'xref');
  [...s.slice(at).matchAll(/^(\d{10}) 00000 n/gm)].forEach((m, i) => assert.ok(s.startsWith(`${i + 1} 0 obj`, +m[1]), `object ${i + 1}`));
  assert.ok(s.includes('(https://wa.me/91?text=a%2Cb)')); assert.ok(s.includes('(https://x.y/%28z%29%5C%20%E0%A4%9C')); assert.match(s, /\/Count 2/);
});

test('every PDF occasion is complete: its designs, notes and drawings exist', async () => {
  const { KITS, NOTE, kitFor, shift } = await import('../public/engine/pdf/kits.js'), { LOOK } = await import('../public/engine/studio/looks.js'), { existsSync } = await import('node:fs');
  assert.ok(KITS.length >= 10 && KITS.length <= 15);
  for (const k of KITS) {
    assert.ok(k.looks.length >= 3 && k.looks.every(id => LOOK[id]), k.id); assert.ok(k.names.length && k.lead && k.msg && k.fns.length, k.id);
    for (const key in k.notes) assert.ok(NOTE[key], `${k.id} ${key}`);
    for (const [, art] of k.fns) assert.ok(existsSync(`public/engine/studio/art/${art.replace('!', '')}.svg`), `${k.id} ${art}`);
    assert.equal(typeof k.sub({ x: {}, ppl: {} }), 'string');
  }
  assert.equal(kitFor('housewarming').id, 'griha-pravesh'); assert.equal(kitFor('nope').id, 'wedding'); assert.equal(shift('2027-02-14', -1), '2027-02-13'); assert.equal(shift('', 1), '');
});
