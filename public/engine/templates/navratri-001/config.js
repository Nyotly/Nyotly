import { design } from '../../kit.js';
// Navratri: ghatasthapana. The guest waters the soil, the barley comes up round the ghat and nine flowers open, one for each day, in
// the 2027 colour order (own.js). Art: scripts/art/d_navratri.py and puja_pieces.py. Sharad Navratri 2027 (Drik Panchang, Delhi): ghatasthapana Thursday 30 September,
// Durga Ashtami 7 October, Maha Navami 8 October, Vijayadashami 9 October. Colour order as printed there; it changes every year
// with the weekday of the first day, and some regions keep another list.
export const config = design({
  id: 'navratri-001', name: 'Nine Shoots, Nine Colours', occasion: 'puja', for: ['navratri'], titleSuffix: 'Navratri Puja invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you for nine evenings of aarti)', date: 'Ghatasthapana date', time: 'Ghatasthapana time' },
  card: { opens: 'Water the barley, it grows', style: 'Traditional', palette: 'festive',
    summary: 'A Navratri Puja invitation: your guest waters the soil and barley comes up wherever the water falls. Then nine flowers open in the nine day colours.',
    features: ['Barley that grows under water', 'Nine flowers, nine names of Maa', 'Chunri that parts over the letter', 'Hibiscus for the days', 'Cards tied with mauli', 'Nine dupattas for the day colours', 'Photos behind rolled blinds', 'Small footprints on the way', 'Nine plates to serve'] },
  fonts: ['Arima:wght@500;600;700', 'Catamaran:wght@400;500;600;700;800', 'Tiro Devanagari Hindi', 'Mukta:wght@600'],
  palette: { cream: '#FFF8EA', geru: '#9E2F1B', chunri: '#CF2030', haldi: '#F5B81F', barley: '#86B53B' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'जय माता दी', kicker: 'The first morning of Navratri', sayKick: 'Navratri Puja with', prompt: 'Hold and water the soil', label: 'Invitation: Navratri Puja' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the ghat is placed', events: 'Morning puja, evening aarti', venue: 'Our home', info: 'Good to know', rsvp: 'Which evening will you come?' },
  demo: {
    cover: { partnerA: 'The Khandelwal Family', subtitle: 'invites you to nine days of puja', heading: 'Navratri Puja 2027', message: 'We sow the barley, place the ghat and light the akhand jyot. Come any evening, or every evening.', date: '2027-09-30', time: '08:30', city: 'Jaipur, Rajasthan' },
    invite: { blessing: '॥ श्री दुर्गायै नमः ॥', greeting: 'Dear family and friends', hosts: 'Usha & Mahesh Khandelwal (demo)', request: 'invite you to welcome Maa into our home with', message: 'The children have already chosen the pot and painted it. By Ashtami the barley will be as tall as their hands.' },
    events: [['Ghatasthapana', '08:30', '10:00', 'Soil, barley, the ghat and the first aarti of nine days.', 'Yellow'], ['Evening aarti', '19:00', '20:00', 'Every evening until Navami. Bhajans, then prasad.'], ['Havan & kanya pujan', '09:30', '12:30', 'Durga Ashtami. We wash the little girls’ feet, tie a mauli and serve puri, chana and halwa.', 'Pink', '2027-10-07']],
    venue: ['Khandelwal home (demo)', 'Bani Park, Jaipur, Rajasthan', 'Opposite the children’s park (demo)'],
    info: [['food', 'Vrat food', 'Sabudana, kuttu and fruit every evening. No onion or garlic.'], ['gift', 'Bring', 'Red flowers or a coconut, if you wish.'], ['kids', 'Little girls', 'Tell us their names for kanya pujan on Ashtami.'], ['etiquette', 'Akhand jyot', 'The lamp burns all nine days. Please keep children a step away.']],
    rsvp: 'Tell us the evening in your message, and how many of you.', deadline: '2027-09-27', closing: ['Jai Mata Di', 'May these nine days bring strength and light to your home.', 'The Khandelwals']
  }
});
// the nine colours, one line each: day · colour (own.js hangs a dupatta for every line whose colour it knows)
config.demo.custom = { show: true, items: [{ title: 'Colour of the day', text: 'Thu 30 Sep · Yellow\nFri 1 Oct · Green\nSat 2 Oct · Grey\nSun 3 Oct · Orange\nMon 4 Oct · White\nTue 5 Oct · Red\nWed 6 Oct · Royal blue\nThu 7 Oct · Pink\nFri 8 Oct · Purple\nLists differ from region to region. Wear what you have.' }] };
config.demo.gallery = { show: true, title: 'Last year in our home', items: [{ photo: 'asset:mother', caption: 'Before the evening aarti' }, { photo: 'asset:bless', caption: 'Kanya pujan on Ashtami' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  mother: { src: `${LIB}family-mother-hug.webp`, alt: 'A sample photograph of a mother and child' },
  bless: { src: `${LIB}family-mother-blessing.webp`, alt: 'A sample photograph of a mother and child' }
};
export default config;
