import { design } from '../../kit.js';
// Ram Navami: Shri Ram was born at midday. In a dim shrine the guest turns a brass mirror and leads the noon sun to Ram Lalla's crown, as in the Surya Tilak (own.js).
// Only the crown is drawn; there is no figure. Art: scripts/art/d_ram_navami.py and puja_pieces.py.
// Ram Navami 2027: Thursday, 15 April; New Delhi madhyahna 11:04 to 13:38, midday moment 12:21 (drikpanchang.com, hindutone.com).
export const config = design({
  id: 'ram-navami-001', name: 'Surya Tilak', occasion: 'puja', for: ['ram-navami'], titleSuffix: 'Ram Navami invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. Ram Navami puja at home)', date: 'Ram Navami date', time: 'Janm aarti time' },
  card: { opens: 'Lead the noon sun to the crown', style: 'Traditional', palette: 'light',
    summary: 'A Ram Navami invitation: guests turn a brass mirror and lead the noon sun to Ram Lalla’s crown, the shrine fills with light and your name appears.',
    features: ['Surya Tilak opening with a mirror', 'Conch and a rain of flowers over Ayodhya', 'Invitation on a page of Ram naam', 'Sundial countdown to noon', 'The day on temple pennants', 'Photos in lotuses', 'Floating stones to your home', 'Arrows that carry a note', 'A cradle with the guest’s name', 'The squirrel’s pebbles'] },
  fonts: ['Yatra One', 'Sarala:wght@400;700', 'Tiro Devanagari Hindi'],
  palette: { sun: '#FFD84A', sky: '#7CC4E4', sarayu: '#1D5F80', kesari: '#E8501E', cream: '#FFF9E0' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-29T22:17:00Z',
  opening: { kickerHi: '॥ जय श्री राम ॥', kicker: 'Bring the sun to him', sayKick: 'At noon, Ram Janm with', prompt: 'Lead the light with a finger', label: 'Invitation: Ram Navami' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Noon on Ram Navami is in', events: 'The day', venue: 'Come to our home', info: 'Good to know', rsvp: 'Will you rock the cradle?' },
  demo: {
    cover: { partnerA: 'The Pathak Family', subtitle: 'invites you to Ram Navami at home', heading: 'Ram Janmotsav', message: 'Shri Ram was born when the sun stood highest. Be with us by the cradle at that minute.', date: '2027-04-15', time: '12:00', city: 'Ayodhya, Uttar Pradesh' },
    invite: { blessing: '॥ श्री राम जय राम जय जय राम ॥', greeting: 'Dear family and friends', hosts: 'Usha & Kailash Pathak (demo)', request: 'invite you to celebrate the birth of Ram Lalla', message: 'The cradle was carved by our Baba and comes out once a year. Every guest gives it one gentle push.' },
    events: [['Ramcharitmanas path', '10:00', '11:45', 'We read the Balkand and reach the birth just before noon.', 'Yellow, if you like'], ['Janm aarti', '12:00', '12:45', 'Bells, conch and “Bhaye Pragat Kripala”. Then we rock the cradle.'], ['Prasad & phalahar lunch', '13:00', '15:00', 'Panjiri, panchamrit, sabudana khichdi and fruit.']],
    venue: ['Pathak home (demo)', 'Naya Ghat Road, Ayodhya, Uttar Pradesh', 'Yellow gate near the tulsi garden (demo)'],
    info: [['clock', 'Please be early', 'The birth is at noon. Try to be seated by half past eleven.'], ['food', 'Fasting?', 'All the food is vrat-friendly, with sendha namak.'], ['kids', 'Children', 'Come dressed as Ram, Sita or Lakshman if you wish.'], ['transport', 'Roads', 'The old town closes to cars that day. Take an e-rickshaw.']],
    rsvp: 'Tell us how many are coming, and how many are fasting.', deadline: '2027-04-12', closing: ['Jai Shri Ram', 'May your home be as bright as Ayodhya was that noon.', 'The Pathaks']
  }
});
config.demo.gallery = { show: true, title: 'By the cradle, last year', items: [{ photo: 'asset:elder', caption: 'Baba and Dadi, after the aarti' }, { photo: 'asset:family', caption: 'Everyone had one push each' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of grandparents giving a blessing' },
  family: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' }
};
export default config;
