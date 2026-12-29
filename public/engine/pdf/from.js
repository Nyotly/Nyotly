// The free PDF from details already typed for an invitation website or a video: names, date, functions, families, venue, notes and message.
// Pure functions (no page, no network). What the family did not write is left out; the maker still lets them change every word.
import { forHost, functionNames, guestLabel } from '../library/host.js';
import { sayFor } from '../library/message.js';
import { LOOK } from '../studio/looks.js';
import { KIT, kitFor } from './kits.js';

const one = s => String(s ?? '').replace(/\s*\n\s*/g, ', ').replace(/,\s*,/g, ',').replace(/\s+/g, ' ').trim();
const text = s => String(s ?? '').replace(/\r/g, '').trim();
/** Shortened at a full stop or a word, never in the middle of one. */
export const cut = (s, n) => { s = one(s); if (s.length <= n) return s; const t = s.slice(0, n), stop = t.lastIndexOf('. '); return stop > n * .45 ? t.slice(0, stop + 1) : `${t.slice(0, t.lastIndexOf(' ') > 0 ? t.lastIndexOf(' ') : n).replace(/[,;:·\s]+$/, '')}…`; };
const on = s => s && s.show !== false ? s : null, only = s => s?.show === true ? s : null;
const and = l => l.length < 2 ? l.join('') : `${l.slice(0, -1).join(', ')} & ${l.at(-1)}`;

/* which set of words and pages suits a design */
const KINDS = [[/^memorial-/, 'prayer'], [/^nikah/, 'nikah'], [/^ganesh|^ganpati/, 'ganesh-chaturthi'], [/^mundan/, 'mundan'], [/^valaikappu|^godh|^seemantham|^baby-shower/, 'godh-bharai'], [/^diwali/, 'diwali'],
  [/^(engagement|ring-ceremony|roka|sagai)-/, 'engagement'], [/^(golden-jubilee|silver-jubilee|wedding-anniversary)/, 'anniversary'], [/opening|inauguration|^showroom-launch/, 'opening'],
  [/^(sangeet|reception|wedding-cocktail|walima|save-the-date|wedding-functions)|-wedding-|^anand-karaj/, 'wedding'], [/birthday/, 'birthday'], [/housewarming|^griha/, 'griha-pravesh'],
  [/-puja-|-path-|katha|jagran|chowki|havan|bhajan|hanuman-chalisa/, 'puja']];
export const kindOf = (id = '', occasion = '') => KINDS.find(([re]) => re.test(id) && !/^pet-/.test(id))?.[1] || ({ wedding: 'wedding', birthday: 'birthday', housewarming: 'griha-pravesh', anniversary: 'anniversary' }[occasion]) || 'celebration';
const LEAD = [[/^nikah/, 'request the pleasure of your company at the Nikah of'], [/^walima/, 'request the pleasure of your company at the Walima of'], [/^sangeet/, 'invite you to the Sangeet of'], [/^reception/, 'invite you to the wedding reception of'], [/^anand-karaj/, 'invite you to the Anand Karaj of'], [/^save-the-date/, 'Please save the date for the wedding of'], [/^wedding-cocktail/, 'invite you to celebrate with']];
const PLAIN = /^(christian|church|interfaith|buddhist|jain)-|^(walima|anand-karaj)/;   // weddings that do not say “Shubh Vivah”

/** Website content → the PDF maker's details. web: the guest link, when the invitation is published. */
export function fromContent(full, { id = '', occasion = '', web = '' } = {}) {
  const c = forHost(full || {}), cv = c.cover || {}, kit = KIT[kindOf(id, occasion)], wed = kit.people.rows.some(r => r[0] === 'aOf'), names = functionNames(c), groom = cv.hostSide === 'groom' || c.couple?.sideA === 'groom';
  const inv = on(c.invite) || {}, fam = on(c.family) || {}, ven = on(c.venue) || {}, info = on(c.info)?.items || [], lab = {}, ppl = {};
  // functions
  const items = (on(c.events)?.items || []).filter(e => e?.name), days = new Set(items.map(e => e.date).filter(Boolean)), mixed = days.size > 1 || (days.size === 1 && cv.date && !days.has(cv.date));
  const fns = items.slice(0, 16).map((e, i) => ({ name: cut(guestLabel(c, names[i] || e.name), 40), off: 0, date: e.date || '', time: e.start || '', place: cut(e.venue, 60), note: cut(e.dressCode || e.dress ? `Dress: ${e.dressCode || e.dress}` : '', 60) }));
  // the people
  const side = k => (fam.members || []).filter(m => (m.side || 'bride') === k), is = re => m => re.test(m.relation || ''), PAR = /^(father|mother|papa|mummy|mata|pita|dad|mom|parents?)\b/i, GR = /^(grand|great|dadi|dada|nani|nana)/i, list = l => and(l.map(m => one(m.name)));
  const members = fam.members || [], parents = members.filter(is(PAR)), grand = members.filter(is(GR)), rest = members.filter(m => !parents.includes(m) && !grand.includes(m)), hosts = one(inv.hosts) || one(fam.hosts), extra = [];
  const put = (key, val, label) => { val = cut(val, 170); if (!val) return true; if (ppl[key] || !kit.people.rows.some(r => r[0] === key)) return false; ppl[key] = val; if (label && label !== kit.people.rows.find(r => r[0] === key)[1]) lab[key] = label; return true; };
  if (wed) {
    [['aOf', groom ? 'groom' : 'bride'], ['bOf', groom ? 'bride' : 'groom']].forEach(([key, s]) => { const of = s === 'bride' ? 'Daughter of' : 'Son of', p = side(s).filter(is(PAR)), t = one(fam[`${s}Family`]), m = /^(?:beloved )?(?:daughter|son|d\/o|s\/o)(?: of)?[\s:]+/i.exec(t);
      if (p.length) { put(key, list(p), of); if (t) extra.push(t); } else if (t) put(key, m ? t.slice(m[0].length) : t, m ? of : one(fam[`${s}Title`]) || (s === 'bride' ? 'Bride’s family' : 'Groom’s family')); });
    put('bless', list(grand)); put('await', [list(rest), ...extra].filter(Boolean).join(', '), rest.length ? 'With love from' : '');
  } else {
    put('parents', list(parents)) || extra.push(list(parents)); put('grand', list(grand)) || extra.push(list(grand)); put('host', hosts) || put('family', hosts) || put('parents', hosts, 'Your hosts') || extra.push(hosts);
    if (only(c.muhurat)) put('pandit', c.muhurat.priest);
    for (const s of ['bride', 'groom']) { const t = one(fam[`${s}Family`]), title = one(fam[`${s}Title`]), neutral = title && !/bride|groom/i.test(title) ? title : ''; if (t && t !== hosts) { const free = kit.people.rows.map(r => r[0]).find(k => !ppl[k] && !['pandit', 'by'].includes(k)); if (!free || !put(free, t, neutral || 'With love')) extra.push(t); } }
    extra.push(list(rest)); const left = extra.filter(Boolean).join(', '); put('await', left) || put('family', left) || put('sib', left, 'With love from') || put('grand', left, 'With love from');
  }
  if (groom && wed) { lab.a = 'Groom'; lab.b = 'Bride'; }
  // notes guests look for
  const note = re => { const f = info.find(x => re.test(x.title || '')); return f && [f.text, f.title].find(Boolean); }, hotel = on(c.stay)?.hotels?.[0]?.name, person = (on(c.contacts)?.items || []).find(x => x.phone);
  const used = [/dress|wear|attire|colou?r/i, /food|meal|lunch|dinner|menu|prasad|bhoj/i, /stay|hotel|room/i, /park/i, /gift|bless/i], other = info.find(x => !used.some(re => re.test(x.title || '')));
  const notes = Object.fromEntries(Object.entries({ dress: only(c.dress)?.text || note(used[0]), food: only(c.menu)?.intro || note(used[1]), stay: hotel ? `Rooms at ${one(hotel)}` : note(used[2]), park: ven.parking || note(used[3]), gift: only(c.gifts)?.none ? 'No gifts, please. Your presence is enough.' : only(c.gifts)?.text || note(used[4]),
    note: ven.note || (other && [other.title, other.text].filter(Boolean).join(': ')), help: person && `${one(person.name)} · ${one(person.phone)}` }).map(([k, v]) => [k, cut(v, 130)]).filter(([, v]) => v));
  // where: the main venue; without one, the place of the function on the main day
  const main = items.find(e => e.date === cv.date && e.venue) || {}, place = one(ven.name) || one(main.venue), address = one(ven.address || (ven.name ? '' : main.address)), sub = one(cv.subtitle), say = sayFor(occasion, id);
  const looks = kit.looks, tag = { housewarming: 'housewarming', 'baby-shower': 'baby', seasonal: 'seasonal' }[occasion] || occasion;
  return { kit: kit.id, look: (kit.id === 'celebration' && looks.find(l => LOOK[l]?.o.split(' ').includes(tag))) || looks[0], a: one(cv.partnerA), b: one(cv.partnerB), x: {}, ppl, lab, top: cut(inv.blessing || cv.heading, 70),
    lead: wed ? LEAD.find(([re]) => re.test(id))?.[1] || (kit.id === 'engagement' ? 'invite you to celebrate with' : kit.lead) : kit.quiet ? /memory/i.test(inv.blessing || cv.heading || '') ? '' : kit.lead : /invit/i.test(sub) ? '' : 'You are warmly invited', line: cut(sub, 60), ...(kit.id === 'wedding' && PLAIN.test(id) ? { title: 'You are invited' } : {}),
    fns, ...(mixed || items.length > 7 ? { multi: true } : {}), notes, msg: cut(text(inv.message) || text(cv.message) || text(c.rsvp?.invite) || (kit.id === 'wedding' && !PLAIN.test(id) ? kit.msg : say[2]), 300), sign: cut(hosts || on(c.closing)?.signature, 70),
    date: cv.date || '', time: cv.time || '', city: cut(cv.city, 40), place: cut(place, 80), address: cut(address, 200), map: ven.mapsUrl || (ven.name ? '' : main.mapsUrl) || '', phone: person ? one(person.phone) : '', web: web || '', rsvp: c.rsvp?.show !== false, pic: [only(c.star)?.photo, on(c.gallery)?.items?.[0]?.photo].find(p => /^media:/.test(p || '')) || '' };
}

/** “7:00 pm”, “सायं 7 बजे”, “7.30 PM onwards” → 19:00. Unclear (no morning or evening) → empty, so nobody gets a wrong time. */
export function clockOf(s) {
  const t = String(s || '').replace(/[०-९]/g, d => '०१२३४५६७८९'.indexOf(d)).toLowerCase(), m = /(\d{1,2})(?:\s*[:.]\s*(\d{2}))?/.exec(t); if (!m || +m[1] > 23 || +(m[2] || 0) > 59) return '';
  let h = +m[1]; const am = /\ba\.?m\b|\da\.?m\b|morning|सुबह|प्रातः|प्रात:|प्रात/.test(t), pm = /\bp\.?m\b|\dp\.?m\b|evening|afternoon|night|शाम|सायं|दोपहर|रात/.test(t), night = /रात|night/.test(t);
  if (h < 13 && !am && !pm) return ''; if (night && (h === 12 || h < 5)) h = h % 12; else if (pm && h < 12) h += 12; else if (am && h === 12) h = 0; return `${String(h).padStart(2, '0')}:${m[2] || '00'}`;
}
/** The video form → the PDF maker's details. */
export function fromVideo(v = {}) {
  const k = KIT.wedding, hi = v.lang !== 'en'; return { kit: 'wedding', look: k.looks[0], a: one(v.bride), b: one(v.groom), x: {}, ppl: {}, lab: {}, top: hi ? '॥ श्री गणेशाय नमः ॥' : 'With the blessings of our elders', lead: k.lead, line: '', fns: [], notes: {}, msg: k.msg, sign: cut(v.family, 70),
    date: v.date || '', time: clockOf(v.time), city: cut(v.city, 40), place: cut(v.venue, 80), address: '', map: '', phone: '', web: '', rsvp: false };
}

/** The invitation changed since the last visit: take its new details, and keep every word the family changed by hand in the PDF. */
export function refresh(mine, before, now) {
  if (!mine || !before || mine.kit !== now.kit) return now; const same = (a, b) => JSON.stringify(a ?? '') === JSON.stringify(b ?? ''), out = { ...now };
  for (const k of new Set([...Object.keys(mine), ...Object.keys(now)])) {
    if (['x', 'ppl', 'notes', 'lab'].includes(k)) { const m = mine[k] || {}, b = before[k] || {}, n = now[k] || {}; out[k] = { ...n }; for (const j of new Set([...Object.keys(m), ...Object.keys(b)])) if (!same(m[j], b[j])) out[k][j] = m[j] ?? ''; }
    else if (!same(mine[k], before[k])) out[k] = mine[k];
  }
  return out;
}
