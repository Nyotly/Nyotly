import { design } from '../../kit.js';
// Sundarkand Path: the fifth kand of the Ramcharitmanas opens with Hanuman ji's leap over the ocean to Lanka. At its
// heart is the mudrika, the ring with Ram's name, let down through the leaves of the Ashoka grove. The guest pulls a branch and lets go; the ring
// falls and the grove comes into flower (own.js). The leap itself opens Hanuman Chalisa (hanuman-chalisa-001).
// Art: scripts/art/d_sundarkand_path.py and ashoka_van_pieces.py. No fixed date: read on Tuesdays and Saturdays. Saturday, 20 February 2027.
export const config = design({
  id: 'sundarkand-path-001', name: 'The Great Leap', occasion: 'puja', for: ['sundarkand-path'], titleSuffix: 'Sundarkand Path invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. Sundarkand Path at home)', date: 'Date of the path', time: 'Path begins at' },
  card: { opens: 'Let the ring fall in the grove', style: 'Traditional', palette: 'festive',
    summary: 'A Sundarkand Path invitation: your guest pulls an ashoka branch down and lets go, Ram’s ring drops from leaf to leaf, and the dark grove comes into flower.',
    features: ['A branch to pull and let go', 'Ashoka flowers to shake down', 'Letter in leaf shade', 'Days on the ring', 'The evening on the backs of waves', 'Photos seen through the boughs', 'A parrot that knows the way', 'Gutkas to open', 'A gutka kept with the guest’s name', 'A tail that becomes a throne'] },
  fonts: ['Rozha One', 'Mukta:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { sky: '#EAF6F5', ocean: '#0B5478', wave: '#3FA6AE', saffron: '#F2701E', gold: '#F0B23A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T02:12:00Z',
  opening: { kickerHi: '॥ जय श्री राम ॥', kicker: 'Hope came as a small ring', sayKick: 'Read the Sundarkand with', prompt: 'Pull the branch, then let go', label: 'Invitation: Sundarkand Path' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The path begins in', events: 'Our evening of path', venue: 'Where we will read', info: 'Good to know', rsvp: 'Will you read with us?' },
  demo: {
    cover: { partnerA: 'The Tiwari Family', subtitle: 'invites you to a Sundarkand Path', heading: 'Jai Shri Ram', message: 'We are reading the Sundarkand together at home. Come and add your voice.', date: '2027-02-20', time: '17:00', city: 'Jabalpur, Madhya Pradesh' },
    invite: { blessing: '॥ श्री रामचन्द्राय नमः ॥', greeting: 'Dear family, friends and neighbours', hosts: 'Rekha & Mahesh Tiwari (demo)', request: 'invite you to a sangeetmay Sundarkand Path', message: 'Our daughter begins her new job this month. We want to start it with Hanuman ji’s courage and your blessings.' },
    events: [['Puja & sankalp', '17:00', '17:30', 'We offer sindoor, flowers and a lamp, and take the sankalp.', 'Traditional, easy to sit in'], ['Sundarkand Path', '17:30', '20:00', 'All the dohas and chaupais, sung with dholak and harmonium.'], ['Hanuman Chalisa & aarti', '20:00', '20:30', 'Everyone stands for the aarti.'], ['Prasad & dinner', '20:30', '22:00', 'Boondi laddoo, then a simple meal together.']],
    venue: ['Tiwari home (demo)', 'Napier Town, Jabalpur, Madhya Pradesh', 'Opposite the children’s park (demo)'],
    info: [['info', 'Books', 'A Sundarkand gutka is kept ready for every guest.'], ['etiquette', 'Joining late', 'Come in quietly and follow the doha being sung.'], ['food', 'Food', 'Satvik, without onion or garlic.'], ['parking', 'Parking', 'Along the park wall. Someone will guide you.']],
    rsvp: 'Tell us how many gutkas to keep for you.', deadline: '2027-02-17', closing: ['Jai Shri Ram', 'May every hard crossing in your life become a leap.', 'The Tiwaris']
  }
});
config.demo.gallery = { show: true, title: 'Last time we read', items: [{ photo: 'asset:elder', caption: 'Baba, who knows it by heart' }, { photo: 'asset:photo', caption: 'Everyone found their page' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' },
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' }
};
export default config;
