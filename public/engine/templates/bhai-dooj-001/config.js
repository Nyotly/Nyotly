import { design } from '../../kit.js';
// Bhai Dooj: the guest carries the sister's finger to her brother's forehead and draws the roli tilak. Rice grains stay on it and
// the guest takes the aarti thali round once (own.js). Art: scripts/art/d_bhai_dooj.py and puja_pieces.py.
// Bhai Dooj 2027: Sunday 31 October (Kartik Shukla Dwitiya; Drik Panchang, New Delhi: tilak time 1:11 to 3:24 PM).
export const config = design({
  id: 'bhai-dooj-001', name: 'Tilak', occasion: 'festivals', for: ['bhai-dooj'], titleSuffix: 'Bhai Dooj invitation',
  words: { name: 'Sister’s name (or family name)', sub: 'Line below (e.g. invites her brothers for tilak and lunch)', date: 'Bhai Dooj date', time: 'Tilak time' },
  card: { opens: 'Draw the tilak yourself', style: 'Traditional', palette: 'festive',
    summary: 'A Bhai Dooj invitation: your guest carries the roli to the brother’s forehead and draws the tilak up in one stroke. Rice falls on it, and the lit thali goes round him once.',
    features: ['A tilak the guest draws', 'Aarti taken round by hand', 'Letter on inland paper', 'Days on her height marks', 'Programme on school slates', 'Photos in an old album', 'A bicycle to Didi’s home', 'Guest’s name engraved on steel', 'Laddoos to steal'] },
  fonts: ['Arima:wght@500;600;700', 'Karla:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { rose: '#EE8FA6', haldi: '#F7B92C', geru: '#A63A24', roli: '#CF1230', rice: '#FFFBEA' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'शुभ भाई दूज', kicker: 'A tilak, and a full plate', sayKick: 'Bhai Dooj with', prompt: 'Carry the tilak to his forehead', label: 'Invitation: Bhai Dooj tilak and lunch' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the tilak', events: 'What we will do', venue: 'Didi’s home', info: 'Before you come', rsvp: 'Are you coming, bhai?', closing: 'Come hungry' },
  demo: {
    cover: { partnerA: 'Vandana Didi', subtitle: 'invites her brothers for tilak and lunch', heading: 'Bhai Dooj at Didi’s home', message: 'Three brothers, one thali, and everything you used to steal from my plate.', date: '2027-10-31', time: '13:15', city: 'Prayagraj, Uttar Pradesh' },
    invite: { blessing: 'भाई दूज की हार्दिक शुभकामनाएँ', greeting: 'Dear Manish, Rohit and Chhotu', hosts: 'Vandana & Alok Srivastava (demo)', request: 'invite you, with bhabhi and the children, for Bhai Dooj', message: 'I will not eat until the tilak is done, so please do not be late. Cousins and rakhi brothers are just as welcome.' },
    events: [['Tilak & aarti', '13:15', '14:15', 'Roli, rice, a dry coconut and a paan for each brother. Eldest first.', 'Kurta, if you can'], ['Lunch by Didi', '14:15', '16:00', 'Kachori, kaddu, matar paneer, boondi raita and kheer.'], ['Chai & old albums', '16:30', '18:00', 'Bring one photo from school days.']],
    venue: ['Srivastava home (demo)', 'Civil Lines, Prayagraj, Uttar Pradesh', 'Behind the old church (demo)'],
    info: [['gift', 'Gifts', 'Your time is enough. Something small for the children, if you must.'], ['transport', 'Trains', 'The city is full after Diwali. Book the return ticket early.'], ['food', 'Food', 'Vegetarian, home cooked. Less sugar for those who need it.'], ['info', 'If you are far away', 'Join by video at 1:15 PM and keep your own roli ready.']],
    rsvp: 'Tell me how many of you are coming, so I can plan the kachoris.', deadline: '2027-10-27', closing: ['Come hungry', 'May you all stay well, and may you always find time to come home.', 'Vandana Didi']
  }
});
config.demo.gallery = { show: true, title: 'From the old album', items: [{ photo: 'asset:kids', caption: 'Before the big fight' }, { photo: 'asset:photo', caption: 'Diwali, all of us' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' },
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' }
};
export default config;
