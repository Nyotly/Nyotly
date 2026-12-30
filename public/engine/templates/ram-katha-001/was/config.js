// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Ram Katha: the storyteller's seat (vyaspeeth) with the Ramcharitmanas. One touch and the arrow leaves the bow on the crest of the
// seat, the flower knot opens, the garlands part, and Ayodhya lights up across the Sarayu.
// Art: scripts/art/d_ram_katha.py. A nine-day katha in Chaitra Navratri 2027: Wednesday 7 April to Ram Navami, Thursday 15 April
// (drikpanchang.com, prokerala.com, officeholidays.com).
export const config = design({
  id: 'ram-katha-001', name: 'Vyaspeeth', occasion: 'puja', for: ['ram-katha'], titleSuffix: 'Ram Katha invitation',
  words: { name: 'Family, samiti or host name', sub: 'Line below (e.g. nine days of Ram Katha)', date: 'First day of the katha', time: 'Katha begins at' },
  card: { opens: 'Release the arrow, reveal Ayodhya', style: 'Traditional', palette: 'festive',
    summary: 'A Ram Katha invitation: guests release an arrow above the vyaspeeth, the marigold garlands part, and Ayodhya lights up behind the open pothi.',
    features: ['Bow and arrow opening', 'Original vyaspeeth, pothi and Ayodhya', 'Day-by-day katha programme', 'Countdown to the first day', 'Venue with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Vesper Libre:wght@400;500;700;900', 'Noto Sans:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { leaf: '#1F5A2E', saffron: '#E8501E', marigold: '#FFB02E', pale: '#F2F7E4', wood: '#8A4419' },
  look: { foot: 'scene', cover: 'frame', cards: 'list', count: 'big', info: 'grid' },
  decor: { cover: [{ cls: 'k-art rk-tall', src: '/engine/templates/ram-katha-001/assets/stage.svg' }, { cls: 'k-art rk-wide', src: '/engine/templates/ram-katha-001/assets/cover-wide.svg' }] },
  live: true, acts: { leave: [200, 420, 2.4], rsvp: { cam: [200, 430, 400], ar: 1 } },
  opening: { act: 'tap', kickerHi: '॥ श्री राम कथा ॥', kicker: 'Nine days together', sayKick: 'Listen to Ram Katha with', prompt: 'Tap to release the arrow', label: 'Invitation: Shri Ram Katha',
    steps: [[430, 'shoot'], [640, 'open'], [1150, 'raj']], nameAt: 1900, bits: { n: 20, cls: 'rk-leaves' } },
  music: { mood: 'devotional' },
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
export default config;
