import { design } from '../../kit.js';
// Raksha Bandhan: the guest pulls a needle through loose beads and they open into a rakhi (own.js).
// Art: scripts/art/d_raksha_bandhan.py and puja_pieces.py.
// Raksha Bandhan 2027: Tuesday 17 August (Shravana Purnima; Drik Panchang, New Delhi: thread ceremony 5:51 AM to 12:58 PM, Bhadra over before sunrise).
export const config = design({
  id: 'raksha-bandhan-001', name: 'Dhaaga', occasion: 'festivals', for: ['raksha-bandhan'], titleSuffix: 'Raksha Bandhan invitation',
  words: { name: 'Family or host names', sub: 'Line below (e.g. invite you for Rakhi and lunch)', date: 'Raksha Bandhan date', time: 'Rakhi time' },
  card: { opens: 'Thread the beads, tie the rakhi', style: 'Playful', palette: 'festive',
    summary: 'A Raksha Bandhan invitation: your guest pulls a needle through a wave of loose beads, the thread closes, and the beads open into a rakhi.',
    features: ['Rakhi that guests string themselves', 'A turning rakhi of beads', 'Letter that slides from its envelope', 'Days on a bead abacus', 'A rakhi for every hour', 'Photos on one cord', 'Bead that rides the thread home', 'Notes in a box of kaju katli', 'Guest’s name in letter beads', 'The last sweet, if they are quick'] },
  fonts: ['Fredoka:wght@500;600;700', 'Nunito:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { coral: '#FF7F62', turquoise: '#16A5A3', navy: '#17265A', sun: '#FFC93C', pink: '#F2447A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'शुभ रक्षा बंधन', kicker: 'One thread, one promise', sayKick: 'Rakhi morning with', prompt: 'Pull the needle through', label: 'Invitation: Raksha Bandhan at home' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Rakhi is in', events: 'The day, in order', venue: 'Come over', info: 'Small notes', rsvp: 'Coming home for Rakhi?', closing: 'Keep your wrists free' },
  demo: {
    cover: { partnerA: 'The Saxena Cousins', subtitle: 'invite you for Rakhi, lunch and old fights', heading: 'Raksha Bandhan 2027', message: 'All eleven cousins under one roof, for the first time in four years.', date: '2027-08-17', time: '10:00', city: 'Bhopal, Madhya Pradesh' },
    invite: { blessing: 'रक्षा बंधन की हार्दिक शुभकामनाएँ', greeting: 'Dear brothers, sisters and everyone in between', hosts: 'Nandini, Kabir & Tara Saxena (demo)', request: 'invite you to our Rakhi morning', message: 'Sisters tie rakhis to brothers, to sisters and to our two bhabhis. If you live far away, we will call you before the first thread.' },
    events: [['Rakhi & tilak', '10:00', '11:45', 'Tilak, a diya, a rakhi and one kaju katli each. The muhurat is all morning.', 'Something bright'], ['Lunch', '12:30', '14:30', 'Puri, aloo sabzi, dahi vada and Nani’s seviyan.'], ['Antakshari & photos', '15:00', '17:00', 'Brothers against sisters. The losing team makes the chai.']],
    venue: ['Saxena house (demo)', 'Arera Colony, Bhopal, Madhya Pradesh', 'Blue gate, beside the park (demo)'],
    info: [['gift', 'Rakhis', 'We keep a bowl of extra rakhis for anyone who forgets.'], ['info', 'Gifts', 'A small fixed budget: ₹500 or less, please.'], ['food', 'Food', 'Vegetarian lunch. Tell us about nut allergies.'], ['kids', 'Children', 'There is a table with beads and thread to make a rakhi.']],
    rsvp: 'Tell us how many are coming, and how many rakhis to keep ready.', deadline: '2027-08-12', closing: ['Keep your wrists free', 'Some of us have not met since the last wedding. Please come.', 'Nandini, Kabir & Tara']
  }
});
config.demo.gallery = { show: true, title: 'Still fighting', items: [{ photo: 'asset:kids', caption: '2019. She let him win' }, { photo: 'asset:photo', caption: 'Last year, all of us' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' },
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' }
};
export default config;
