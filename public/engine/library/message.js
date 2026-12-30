// The words that go out with an invitation link on WhatsApp: greeting, who and what, date, time, place, functions, link, reply-by and a wish.
// Pure functions, shared by the editor, My Hub, My Invitations, the PDF maker and the guest page. Only what the family saved is written:
// a missing line is left out, never guessed. *bold* and _italic_ are WhatsApp's own marks. No 4-byte emoji: some phones turn them into "�" in a link.
import { coverNames, forHost, functionNames, guestLabel } from './host.js';

const clean = s => String(s ?? '').replace(/\r/g, '').replace(/[ \t]+/g, ' ').trim();
const flat = s => clean(s).replace(/\s*\n\s*/g, ', ').replace(/,\s*,/g, ',');
const bare = s => clean(s).replace(/[*_~`]/g, '');   // a stray star inside a name would break the bold
const on = s => s && s.show !== false;
const at = d => { const t = d ? new Date(`${d}T12:00:00+05:30`) : null; return t && !isNaN(t) ? t : null; };
const fmt = (d, o) => new Intl.DateTimeFormat('en-IN', { timeZone: 'Asia/Kolkata', ...o }).format(d);
export const dayText = d => at(d) ? fmt(at(d), { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }) : '';
const dayShort = d => at(d) ? fmt(at(d), { weekday: 'short', day: 'numeric', month: 'short' }) : '';
export const timeText = t => { const m = /^(\d{1,2}):(\d{2})/.exec(t || ''); if (!m || +m[1] > 23) return ''; const h = +m[1]; return `${h % 12 || 12}:${m[2]} ${h < 12 ? 'AM' : 'PM'}`; };

/* how each kind of celebration speaks: [opening words, the line under the names when the family wrote its own words, wish] */
const WED = 'Your presence and your blessings will make our happiness complete.';
const SAY = {
  wedding: ['With joy in our hearts, we invite you and your family to celebrate the wedding of', 'are getting married', WED],
  nikah: ['With joy in our hearts, we invite you and your family to the Nikah of', 'Nikah', 'Your presence and your duas will make our happiness complete.'],
  walima: ['With joy in our hearts, we invite you and your family to the Walima of', 'Walima', 'Your presence and your duas will make our happiness complete.'],
  'anand-karaj': ['With joy in our hearts, we invite you and your family to the Anand Karaj of', 'Anand Karaj', WED],
  'save-the-date': ['Please save the date! We would love you to be there for', 'Save the date', 'We cannot wait to celebrate with you.'],
  engagement: ['With joy, we invite you and your family to celebrate with', '', 'Come and share our happiness.'],
  anniversary: ['With joy, we invite you and your family to celebrate with', '', 'Your presence and your blessings will mean the world to us.'],
  birthday: ['With joy, we invite you and your family to celebrate with', '', 'The celebration will not be complete without you.'],
  'baby-shower': ['With joy, we invite you and your family to share a special day with us', '', 'Come and shower us with your love and blessings.'],
  housewarming: ['With joy, we invite you and your family to our celebration', '', 'Your presence and your good wishes will fill the day with happiness.'],
  puja: ['We warmly invite you and your family', '', 'Your presence will make the occasion complete.'],
  corporate: ['You are cordially invited', '', 'We look forward to welcoming you.'],
  memorial: ['We request your presence and your prayers', '', 'Your presence and prayers will give us strength.']
};
for (const k of ['education', 'entertainment', 'community', 'achievements', 'religions-international']) SAY[k] = SAY.corporate;
const ANY = ['With joy, we invite you and your family to celebrate with us', '', 'Your presence will make the day special. We look forward to celebrating with you.'];
export const sayFor = (occasion, id = '') => /^memorial-/.test(id) ? SAY.memorial : SAY[/^(nikah|walima|anand-karaj|save-the-date)/.exec(id)?.[1]] || (/inauguration|opening|-launch|relocation/.test(id) ? SAY.corporate : SAY[occasion] || ANY);

/** Only what a message needs, so a dashboard never has to carry the whole invitation. */
export function messageParts(content) {
  const c = content?.cover || {}, v = on(content?.venue) ? content.venue : {}, i = on(content?.invite) ? content.invite : {}, r = content?.rsvp || {};
  return { cover: { partnerA: c.partnerA, partnerB: c.partnerB, subtitle: c.subtitle, date: c.date, time: c.time, city: c.city, message: c.message, hostSide: c.hostSide }, ...(content?.couple?.sideA ? { couple: { sideA: content.couple.sideA } } : {}),
    invite: { blessing: i.blessing || (on(content?.family) ? content?.family?.blessing : '') || '', hosts: i.hosts, message: i.message }, venue: { name: v.name, address: v.address },
    events: { items: (on(content?.events) ? content?.events?.items || [] : []).map(e => ({ name: e.name, date: e.date, start: e.start, venue: e.venue, side: e.side, ...(e.fn ? { fn: e.fn } : {}) })) },
    rsvp: { show: r.show !== false, deadline: r.deadline, invite: r.invite }, closing: { signature: on(content?.closing) ? content?.closing?.signature : '' } };
}

/** The same invitation as a PDF: the guest's link with ?pdf. It carries the design the host picked in the PDF maker on this device, if any. */
export function pdfOf(url) {
  const m = /^https?:\/\/[^/]+\/i\/([a-z0-9-]+)[^#]*$/i.exec(url || ''); if (!m) return ''; let look = '';
  try { look = JSON.parse(localStorage.getItem(`ny_pdf_i:${m[1].toLowerCase()}`))?.d?.look || ''; } catch { /* no design picked here */ }
  return `${url}${url.includes('?') ? '&' : '?'}pdf${/^[a-z0-9-]+$/.test(look) ? `=${look}` : ''}`;
}

/**
 * The full message. guest: { name, family, greeting, message, functions } makes it personal. side: 'bride' | 'groom' for one family's guests.
 * url: the link; it comes before any other address so WhatsApp shows the invitation's own picture.
 */
export function inviteMessage(content, { url = '', occasion = '', id = '', guest = null, side = '', pdf = true } = {}) {
  const c0 = messageParts(content), all = functionNames(forHost(c0, side)), c = forHost(c0, side), quiet = /^memorial-/.test(id), [open, what, wish] = sayFor(occasion, id), names = bare(coverNames(c)), out = [], put = (...l) => { const t = l.filter(Boolean).join('\n'); if (t) out.push(t); };
  const own = clean(guest?.message) || clean(c.invite.message) || clean(c.cover.message) || clean(c.rsvp.invite);
  put(clean(c.invite.blessing));
  put(clean(guest?.greeting) || (guest?.name ? `Dear ${bare(guest.name)}${guest.family ? ' & family' : ''},` : 'Dear family and friends,'));
  if (own) put(own);
  const star = quiet ? '' : '✨ ', sub = bare(c.cover.subtitle) || (own ? what : '');
  put(own ? '' : `${open}${names ? '' : '.'}`, names && `${star}*${names}*${star && ' ✨'}`, sub && `_${sub}_`);
  // the functions: only those this guest is invited to; one that repeats the main date and nothing more is not listed twice
  const mine = guest?.functions?.length ? guest.functions : null, named = (c.events.items || []).filter(e => e?.name).slice(0, 12).map((e, i) => ({ ...e, fn: all[i] || e.name })).filter(e => !mine || mine.includes(e.fn));
  const whole = !mine || mine.length >= all.length, day = dayText(c.cover.date), time = timeText(c.cover.time);
  const place = [bare(c.venue.name), flat(c.venue.address)].filter(Boolean), city = clean(c.cover.city); if (city && !place.join(' ').toLowerCase().includes(city.split(',')[0].trim().toLowerCase())) place.push(city);
  // one day, one place: said once above, not on every line
  const oneDay = named.every(e => !e.date || e.date === c.cover.date), spots = new Set(named.map(e => flat(e.venue).toLowerCase())), oneSpot = spots.size === 1 && named.length > 1, spot = oneSpot && flat(named[0].venue);
  if (spot && !place.join(', ').toLowerCase().includes(spot.toLowerCase())) place.unshift(spot);
  const lines = named.map(e => { const more = [!(oneDay && whole) && dayShort(e.date), timeText(e.start), !oneSpot && flat(e.venue)].filter(Boolean).join(' · '); return `• *${bare(guestLabel(c, e.fn))}*${more && `: ${more}`}`; });
  if (whole || !lines.length) put(day && `*Date:* ${day}`, time && `*Time:* ${time}`, place.length && `*Place:* ${place.join(', ')}`);
  else if (oneSpot || !named.some(e => clean(e.venue))) put(place.length && `*Place:* ${place.join(', ')}`);
  if (lines.length > 1 || (!whole && lines.length)) put(mine && !whole ? '*You are invited to*' : oneDay ? '*Programme*' : '*Our celebrations*', ...lines.slice(0, 8), lines.length > 8 && '• and more in the invitation');
  if (url) put(guest?.name ? 'Your personal invitation, with all the details:' : 'Open our invitation, with all the details:', url);
  if (pdf && pdfOf(url)) put('PDF invitation:', pdfOf(url));
  const by = at(c.rsvp.deadline); if (url && c.rsvp.show) put(`Kindly reply in the invitation${by ? ` by *${fmt(by, { day: 'numeric', month: 'long', year: 'numeric' })}*` : ', so we can welcome you well'}.`);
  put(wish);
  const sign = flat(c.invite.hosts) || clean(c.closing.signature) || names; put(sign && (quiet || SAY[occasion] === SAY.corporate ? 'With regards,' : 'With love,'), sign && `*${bare(sign)}*`);
  return out.join('\n\n');
}
/** WhatsApp opens with the words ready; the person chooses who and presses send. */
export const waHref = (text, phone = '') => `https://wa.me/${String(phone || '').replace(/\D/g, '')}?text=${encodeURIComponent(text)}`;
