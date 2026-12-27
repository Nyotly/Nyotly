// The invitation message above the reply form. On a personal link it names the guest; the words are, in order: the message written for
// that one guest, the family's own message, or (only where a design asks for it) one made from the names, date and place.
import { h, longDate } from '../render.js';
import { coverNames, functionNames, guestLabel } from './host.js';

const clean = s => String(s || '').trim();
/** "Respected Sharma ji," as the family wrote it, else "Dear Rahul Sharma & family,". */
export const salutation = guest => clean(guest?.greeting) || (guest?.name ? `Dear ${clean(guest.name).replace(/ /g, '\u00A0')}${guest.family ? ' &\u00A0family' : ''},` : 'Dear family and friends,');
export function autoMessage(content) {
  const c = content?.cover || {}, names = coverNames(content), d = c.date ? new Date(`${c.date}T12:00:00+05:30`) : null, day = d && !isNaN(d) ? longDate(d) : '', city = clean(c.city);
  return names ? `With joy in our hearts, we invite you to celebrate the wedding of ${names}${day ? ` on ${day}` : ''}${city ? `, in ${city}` : ''}.\nYour presence and your blessings will make our happiness complete.` : '';
}
/** Returns the element, or null when there is nothing to say. auto: write one when the family has not. */
export function inviteLetter({ content, guest = null, auto = false }) {
  const text = clean(guest?.message) || clean(content?.rsvp?.invite) || (auto ? autoMessage(content) : ''); if (!text) return null;
  const all = functionNames(content), mine = guest?.functions?.length && guest.functions.length < all.length ? all.filter(f => guest.functions.includes(f)) : [], by = coverNames(content);
  return h('div', { class: 'rsvp-letter' }, h('p', { class: 'rl-to', text: salutation(guest) }), text.split(/\n+/).map(t => h('p', { class: 'rl-text', text: t })),
    mine.length ? h('p', { class: 'rl-fn' }, h('span', { text: 'You are invited to' }), h('b', { text: mine.map(f => guestLabel(content, f)).join(' · ') })) : null,
    by ? h('p', { class: 'rl-by' }, h('span', { text: 'With love,' }), h('b', { text: by })) : null);
}
