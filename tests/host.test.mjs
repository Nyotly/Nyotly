// One family's card: its own functions, its own order of names; everything saved earlier stays as it was.
import test from 'node:test'; import assert from 'node:assert/strict';
import { coverNames, forHost, functionNames, mixedSides, fieldSide, sideLinks, guestLabel } from '../public/engine/library/host.js'; import { validateContent } from '../public/engine/schema.js';
import { config } from '../public/engine/templates/rajwada-wedding-001/config.js';
const C = { cover: { partnerA: 'Janaki', partnerB: 'Amit' }, couple: { show: true, nameA: 'Janaki', nameB: 'Amit', bioA: 'a', bioB: 'b', littleThings: [{ label: 'x', a: '1', b: '2' }] },
  events: { show: true, items: [{ name: 'Haldi', side: 'bride' }, { name: 'Haldi', side: 'groom' }, { name: 'Wedding' }] } };
const from = hostSide => ({ ...C, cover: { ...C.cover, hostSide } });
test('content without the new fields is returned untouched', () => { assert.equal(forHost(C), C); assert.equal(forHost(undefined), undefined); assert.deepEqual(functionNames({ events: { items: [{ name: 'Haldi' }, { name: 'Wedding' }] } }), ['Haldi', 'Wedding']); });
test('each family sees its own functions and the shared ones', () => { assert.deepEqual(forHost(from('bride')).events.items.map(e => e.side || 'both'), ['bride', 'both']); assert.deepEqual(forHost(from('groom')).events.items.map(e => e.side || 'both'), ['groom', 'both']); assert.equal(C.events.items.length, 3); });
test('the groom’s family’s card puts his name first, once', () => { const g = forHost(from('groom')), again = forHost(g); for (const x of [g, again]) { assert.equal(x.cover.partnerA, 'Amit'); assert.equal(x.couple.nameA, 'Amit'); assert.equal(x.couple.bioB, 'a'); assert.equal(x.couple.sideA, 'groom'); assert.equal(x.couple.littleThings[0].a, '2'); } assert.equal(forHost(from('bride')).cover.partnerA, 'Janaki'); });
test('two functions with one name can be answered separately', () => { assert.deepEqual(functionNames(C), ['Haldi (Bride’s side)', 'Haldi (Groom’s side)', 'Wedding']); assert.deepEqual(functionNames(from('bride')), ['Haldi', 'Wedding']); assert.equal(mixedSides(C.events.items), true);
  const same = functionNames({ events: { items: [{ name: 'Puja', date: '2027-01-02' }, { name: 'Puja', date: '2027-01-03' }] } }); assert.equal(new Set(same).size, 2); });
test('the smallest invitation is valid: two names, a date, one function', () => { const v = validateContent(config.schema, { cover: { partnerA: 'Asha', partnerB: 'Ravi', date: '2027-02-02', time: '19:00' }, rsvp: { show: false, maxGuests: 5 }, events: { show: true, items: [{ name: 'Wedding', date: '2027-02-02', start: '19:00' }] } }); assert.deepEqual(v.errors, []); assert.equal(v.value.cover.hostSide, 'both'); assert.equal(v.value.events.items[0].side, 'both'); });
test('the form knows which side a field belongs to', () => { assert.equal(fieldSide('couple', 'bioA'), 'bride'); assert.equal(fieldSide('couple', 'photoB'), 'groom'); assert.equal(fieldSide('couple', 'title'), null); assert.equal(fieldSide('family', 'groomFamily'), 'groom'); assert.equal(fieldSide('family', 'members'), null); assert.equal(fieldSide('cover', 'partnerA'), null);
  for (const k of ['couple', 'family']) { const n = { bride: 0, groom: 0 }; for (const f of config.schema.sections.find(x => x.key === k).fields) { const w = fieldSide(k, f.key); if (w) n[w]++; } assert.ok(n.bride > 1); assert.equal(n.bride, n.groom); } });
test('a family can be taken off the card without losing its words', () => { const c = { cover: {}, family: { brideFamily: 'Tiwari', bridePhoto: 'media:x', groomFamily: 'Saxena', members: [{ side: 'bride', name: 'a' }, { side: 'groom', name: 'b' }], brideShow: false } }, r = forHost(c);
  assert.equal(r.family.brideFamily, ''); assert.equal(r.family.bridePhoto, ''); assert.deepEqual(r.family.members.map(m => m.name), ['b']); assert.equal(r.family.groomFamily, 'Saxena'); assert.equal(c.family.brideFamily, 'Tiwari'); });
test('one combined card, a link for each side: right functions, and RSVP names the server accepts', () => { const b = forHost(C, 'bride'), g = forHost(C, 'groom'), all = functionNames(C);
  assert.deepEqual(functionNames(b), ['Haldi (Bride’s side)', 'Wedding']); assert.deepEqual(functionNames(g), ['Haldi (Groom’s side)', 'Wedding']); for (const n of [...functionNames(b), ...functionNames(g)]) assert.ok(all.includes(n));
  assert.equal(g.cover.partnerA, 'Amit'); assert.equal(forHost(C, 'x'), C); assert.equal(forHost(from('bride'), 'groom').events.items.length, 2); assert.equal(forHost(from('bride'), 'groom').cover.partnerA, 'Janaki');
  assert.deepEqual(sideLinks(C, '/i/a').map(l => l.url), ['/i/a?from=bride', '/i/a?from=groom']); assert.deepEqual(sideLinks(from('bride'), '/i/a'), []); });
test('the closing line follows the names only when it is the names', () => { const c = { ...from('groom'), closing: { signature: 'Janaki & Amit', monogram: 'Our own' } }; assert.equal(forHost(c).closing.signature, 'Amit & Janaki'); assert.equal(forHost(c).closing.monogram, 'Our own'); });
test('one family’s card never says whose side it is', () => { const g = forHost(C, 'groom'); assert.equal(guestLabel(g, functionNames(g)[0]), 'Haldi'); assert.equal(guestLabel(C, functionNames(C)[0]), 'Haldi (Bride’s side)');
  const c = { ...from('groom'), family: { groomTitle: 'Groom’s family', groomFamily: 'Saxena', brideTitle: 'Bride’s family', brideFamily: '' } }; assert.equal(forHost(c).family.groomTitle, 'Our family'); assert.equal(forHost({ ...c, family: { ...c.family, brideFamily: 'Tiwari' } }).family.groomTitle, 'Groom’s family'); assert.equal(forHost({ ...c, family: { ...c.family, groomTitle: 'The Saxenas' } }).family.groomTitle, 'The Saxenas'); });

test('the couple is named groom first only on the groom’s own card', () => {
  const c = hostSide => ({ cover: { partnerA: 'Janaki', partnerB: 'Amit', hostSide }, couple: { show: true } });
  assert.equal(coverNames(c('groom')), 'Amit & Janaki');
  for (const k of ['bride', 'both', undefined]) assert.equal(coverNames(c(k)), 'Janaki & Amit');
  assert.equal(coverNames(forHost(c('groom'))), 'Amit & Janaki');   // not swapped twice
  assert.equal(coverNames({}), '');
});
