import test from 'node:test'; import assert from 'node:assert/strict';
import { inviteMessage, messageParts, pdfOf, waHref } from '../public/engine/library/message.js';
import { clockOf, cut, fromContent, fromVideo, kindOf, refresh } from '../public/engine/pdf/from.js';
import { KIT } from '../public/engine/pdf/kits.js'; import { LOOK } from '../public/engine/studio/looks.js';
import { index } from '../public/engine/templates/index.js';
const C = { cover: { partnerA: 'Janaki', partnerB: 'Amit', date: '2027-01-29', time: '19:30', city: 'Jaipur, Rajasthan', hostSide: 'both' }, family: { members: [{ side: 'bride', relation: 'Father', name: 'Alok Tiwari' }, { side: 'groom', relation: 'Mother', name: 'Sunita Saxena' }, { side: 'groom', relation: 'Grandfather', name: 'Mohan Saxena' }] },
  events: { items: [{ name: 'Haldi', date: '2027-01-28', start: '10:00', venue: 'At home', side: 'bride' }, { name: 'Haldi', date: '2027-01-28', start: '11:00', venue: 'Our house', side: 'groom' }, { name: 'Wedding', date: '2027-01-29', start: '19:30', venue: 'Lotus Garden' }] },
  venue: { name: 'Lotus Garden', address: 'Vaishali Nagar\nJaipur', mapsUrl: 'https://maps.app.goo.gl/x' }, rsvp: { deadline: '2027-01-15' }, contacts: { items: [{ name: 'Kunal', phone: '9876543210' }] } };
const M = (c, o) => inviteMessage(c, { url: 'https://nyotly.com/i/x', occasion: 'wedding', id: 'nyota-wedding-001', ...o });

test('the WhatsApp message carries names, date, time, place, functions, link, reply-by and a wish', () => {
  const m = M(C); for (const x of ['Dear family and friends,', '*Janaki & Amit*', '*Date:* Friday, 29 January 2027', '*Time:* 7:30 PM', '*Place:* Lotus Garden, Vaishali Nagar, Jaipur', 'https://nyotly.com/i/x', '15 January 2027', 'blessings', 'With love,']) assert.ok(m.includes(x), x);
  assert.deepEqual(m.match(/https?:\S+/g), ['https://nyotly.com/i/x', 'https://nyotly.com/i/x?pdf'], 'the website first, so WhatsApp shows its picture; then the PDF'); assert.equal(pdfOf('https://nyotly.com/i/x?from=groom'), 'https://nyotly.com/i/x?from=groom&pdf'); assert.equal(pdfOf('https://nyotly.com/preview/x'), ''); assert.ok(!M(C, { pdf: false }).includes('?pdf')); assert.ok(![...m].some(c => c.codePointAt(0) > 0xffff)); assert.ok(waHref(m).startsWith('https://wa.me/?text='));
  assert.ok(!/undefined|null|NaN/.test(M({ cover: {} })) && !M({ cover: {} }).includes('*Date'));
});
test('a personal message uses the guest’s name and only their functions; one family’s message never names the other side’s', () => {
  const g = M(C, { guest: { name: 'Rahul', family: 'Sharma', functions: ['Haldi (Bride’s side)'] } }); assert.ok(g.includes('Dear Rahul & family,') && g.includes('Haldi') && !g.includes('Our house') && !g.includes('*Date:*') && !g.includes('Lotus Garden'));
  const side = M(C, { side: 'groom' }); assert.ok(side.includes('*Amit & Janaki*') && side.includes('Our house') && !side.includes('At home') && !/side\)/.test(side));
  assert.ok(M(C, { guest: { name: 'R', greeting: 'Respected Sharma ji,', message: 'Please do come.' } }).includes('Respected Sharma ji,\n\nPlease do come.'));
  assert.ok(!/✨|joy/i.test(inviteMessage(C, { id: 'memorial-gathering-001', occasion: 'personal' }))); assert.ok(!('phone' in messageParts(C)) && !JSON.stringify(messageParts(C)).includes('9876543210'), 'no contact numbers');
});
test('website details fill the PDF, and nothing is invented', () => {
  const d = fromContent(C, { id: 'nyota-wedding-001', occasion: 'wedding', web: 'https://nyotly.com/i/x' });
  assert.deepEqual([d.kit, d.a, d.b, d.date, d.time, d.place, d.address, d.map, d.web, d.multi], ['wedding', 'Janaki', 'Amit', '2027-01-29', '19:30', 'Lotus Garden', 'Vaishali Nagar, Jaipur', 'https://maps.app.goo.gl/x', 'https://nyotly.com/i/x', true]);
  assert.equal(d.fns.length, 3); assert.equal(d.ppl.aOf, 'Alok Tiwari'); assert.equal(d.ppl.bless, 'Mohan Saxena'); assert.equal(d.notes.help, 'Kunal · 9876543210'); assert.equal(d.top, '');
  const g = fromContent({ ...C, cover: { ...C.cover, hostSide: 'groom' } }, { id: 'nyota-wedding-001', occasion: 'wedding' }); assert.deepEqual([g.a, g.b, g.lab.a, g.lab.aOf, g.ppl.aOf, g.fns.length], ['Amit', 'Janaki', 'Groom', 'Son of', 'Sunita Saxena', 2]); assert.ok(g.fns.every(f => !/side/.test(f.name)));
  assert.equal(fromContent({ ...C, events: { ...C.events, show: false }, venue: { ...C.venue, show: false } }, { occasion: 'wedding' }).fns.length, 0, 'a part that is switched off stays off'); assert.doesNotThrow(() => fromContent(null));
});
test('every design in the catalogue gives a complete PDF in fitting words', async () => {
  for (const { id } of index) { const c = (await import(`../public/engine/templates/${id}/config.js`)).default; if (!c?.demo) continue; const d = fromContent(c.demo, { id, occasion: c.occasion }); assert.ok(KIT[d.kit] && LOOK[d.look] && (d.a || c.studio) && typeof d.line === 'string', id);
    for (const k in d.ppl) assert.ok(KIT[d.kit].people.rows.some(r => r[0] === k), `${id} ${k}`); if (/christ|church|nikah|walima|baptism|easter|eid|milad/.test(id)) assert.ok(!/गणेश|Ganesh|Shubh/.test(`${d.top}${d.msg}${d.lead}`) && !['puja', 'griha-pravesh', 'ganesh-chaturthi'].includes(d.kit), id); }
  assert.equal(kindOf('30th-birthday-001', 'birthday'), 'birthday'); assert.equal(kindOf('shop-opening-001', 'corporate'), 'opening'); assert.equal(kindOf('memorial-gathering-001', 'personal'), 'prayer');
});
test('video details fill the PDF; an unclear time stays empty', () => {
  assert.deepEqual(['7:00 pm', 'सायं 7 बजे', '११:३० AM', 'रात 9 बजे', '7 बजे', '', 'रात 12 बजे', '19:15 शाम'].map(clockOf), ['19:00', '19:00', '11:30', '21:00', '', '', '00:00', '19:15']);
  const v = fromVideo({ lang: 'en', bride: 'Aditi', groom: 'Rohan', date: '2027-02-14', time: '7:00 pm', venue: 'Shubh Vatika', city: 'Patna', family: 'the Sharma family' }); assert.deepEqual([v.a, v.b, v.time, v.place, v.city, v.sign, v.web], ['Aditi', 'Rohan', '19:00', 'Shubh Vatika', 'Patna', 'the Sharma family', '']);
});
test('a change on the website reaches the PDF; words changed in the PDF stay', () => {
  const was = { kit: 'wedding', a: 'A', time: '19:00', notes: { food: 'Veg' }, look: 'rajwada' }, mine = { ...was, look: 'mithila', notes: { food: 'Veg and Jain' } }, now = { ...was, time: '20:00', notes: { food: 'Veg', park: 'Gate 2' } };
  assert.deepEqual(refresh(mine, was, now), { ...now, look: 'mithila', notes: { food: 'Veg and Jain', park: 'Gate 2' } }); assert.equal(refresh(null, null, now), now); assert.equal(cut('One sentence here. Another one that is long', 25), 'One sentence here.');
});
test('a paying customer’s PDF is not labelled as a free one, and the message keeps a guest’s own link for both', async () => {
  const src = await (await import('node:fs/promises')).readFile(new URL('../public/engine/pdf/paint.js', import.meta.url), 'utf8'); assert.ok(!/mark\([^)]*kit\.quiet\)/.test(src));
  assert.equal(pdfOf('https://nyotly.com/i/x/AbCdEfGhIjKlMnOpQrStUv'), 'https://nyotly.com/i/x/AbCdEfGhIjKlMnOpQrStUv?pdf');
});
