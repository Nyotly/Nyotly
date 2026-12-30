import { design } from '../../kit.js';
// Ram Katha: the storyteller's seat (vyaspeeth) with the Ramcharitmanas. The guest unrolls a
// storyteller's painted cloth: nine pictures of things, no figures, from the cradle to the lamps of Ayodhya (own.js).
// Art: scripts/art/d_ram_katha.py, puja_pieces.py and katha_pata_pieces.py. A nine-day katha in Chaitra Navratri 2027: Wednesday 7 April to Ram Navami, Thursday 15 April
// (drikpanchang.com, prokerala.com, officeholidays.com).
export const config = design({
  id: 'ram-katha-001', name: 'Vyaspeeth', occasion: 'puja', for: ['ram-katha'], titleSuffix: 'Ram Katha invitation',
  words: { name: 'Family, samiti or host name', sub: 'Line below (e.g. nine days of Ram Katha)', date: 'First day of the katha', time: 'Katha begins at' },
  card: { opens: 'Unroll the painted scroll', style: 'Traditional', palette: 'festive',
    summary: 'A Ram Katha invitation: your guest pulls a storyteller’s painted cloth along, and nine pictures pass, from the cradle in Ayodhya to the lamps of Ayodhya.',
    features: ['A painted scroll the guest unrolls', 'The storyteller’s seat and its pictures', 'Letter behind the pandal curtains', 'Days on a hand fan', 'Each day under the storyteller’s stick', 'Photos in a painted border', 'An arrow that finds the way', 'Notes in wrapped books', 'Guest’s name on an asan', 'Nine flags to raise'] },
  fonts: ['Vesper Libre:wght@400;500;700;900', 'Noto Sans:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { leaf: '#1F5A2E', saffron: '#E8501E', marigold: '#FFB02E', pale: '#F2F7E4', wood: '#8A4419' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: '॥ श्री राम कथा ॥', kicker: 'Nine pictures, nine days', sayKick: 'Listen to Ram Katha with', prompt: 'Pull the cloth along', label: 'Invitation: Shri Ram Katha' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Days to the katha', events: 'Nine days with Shri Ram', venue: 'The katha pandal', info: 'For your comfort', rsvp: 'Shall we keep your seat?' },
  demo: {
    cover: { partnerA: 'The Chandrakar Family', subtitle: 'invites you to Shri Ram Katha', heading: '7 to 15 April 2027', message: 'Nine afternoons of the Ramcharitmanas, from the first prayer to the crowning in Ayodhya.', date: '2027-04-07', time: '15:00', city: 'Raipur, Chhattisgarh' },
    invite: { blessing: '॥ श्री सीतारामचन्द्राभ्यां नमः ॥', greeting: 'Dear listeners, young and old', hosts: 'Hemlata & Rameshwar Chandrakar (demo)', request: 'invite you and your family to nine days of Ram Katha', message: 'We begin with the first day of Chaitra Navratri and complete the katha on Ram Navami. Come every day, or on the days you can.' },
    events: [['Kalash yatra & first day', '08:00', '11:00', 'The kalash and the pothi walk from the Ram mandir to the pandal. Katha begins at three.', 'Yellow or saffron, if you can'], ['Ram Janm', '15:00', '18:30', 'Day four. We rock the cradle and share panjiri.', '', '2027-04-10'], ['Sita Ram Vivah', '15:00', '18:30', 'Day six. The wedding in Mithila, with songs.', 'Bright wedding colours', '2027-04-12'], ['Rajyabhishek & bhandara', '10:00', '15:00', 'Ram Navami. The crowning, the noon aarti and a meal for everyone.', '', '2027-04-15']],
    venue: ['Gandhi Maidan pandal (demo)', 'Raipur, Chhattisgarh', 'Gate 2, beside the pond (demo)'],
    info: [['clock', 'Every day', 'Katha from 3 to 6:30 pm, then aarti.'], ['etiquette', 'Seating', 'Floor seating in front, chairs along both sides.'], ['food', 'Prasad', 'Satvik food, with a phalahar counter for fasting guests.'], ['transport', 'Free bus', 'From the bus stand at 2 pm every day (demo).']],
    rsvp: 'Tell us which days you will come and how many seats to keep.', deadline: '2027-04-03', closing: ['Siyavar Ramchandra ki jai!', 'Bring your parents and your children. This story is for all of them.', 'The Chandrakars']
  }
});
config.demo.gallery = { show: true, title: 'Last year in the front row', items: [{ photo: 'asset:elder', caption: 'Every afternoon, all nine days' }, { photo: 'asset:kids', caption: 'Knew the songs by day three' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' },
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' }
};
export default config;
