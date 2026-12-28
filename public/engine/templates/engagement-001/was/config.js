// The look this design had until 2026-12-28T02:59:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Engagement: a cut-paper light box. Two paper birds each hold a ribbon, one for each family; the guest pulls the bow, the
// birds lift their ribbons away, the box opens and the ring rises. Art: scripts/art/d_engagement.py.
// Demo date: Sunday 14 February 2027 (a weekend and Valentine's Day; not tied to a ritual date).
export const config = design({
  id: 'engagement-001', name: 'Two Ribbons', occasion: 'engagement', for: ['engagement'], titleSuffix: 'Engagement invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Engagement date', time: 'Welcome time' },
  card: { opens: 'Pull the bow open', style: 'Modern', palette: 'pastel',
    summary: 'A cut-paper engagement invitation: guests pull a bow made of two ribbons, two paper birds carry them away, and the ring rises from its box.',
    features: ['Pull-the-bow opening', 'Original cut-paper birds and olive garden', 'Evening programme with dress code', 'Countdown to the evening', 'Venue with Google Maps', 'Guest RSVP', 'Romantic music'] },
  fonts: ['Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;1,9..144,400', 'Figtree:wght@400;600;700'],
  palette: { blush: '#FBEDE5', clay: '#A5533C', olive: '#535C32', paper: '#FFFAF6', ink: '#3B2119' },
  look: { foot: 'scene', cover: 'card', cards: 'tag', count: 'line', info: 'list' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 480, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 170, dir: 1 }, kicker: 'Two ribbons, one promise', sayKick: 'The happiest news', prompt: 'Pull the bow down', label: 'Invitation: an engagement',
    steps: [[350, 'lid'], [900, 'ring']], nameAt: 1500, leaveAt: 4900, bits: { n: 20, cls: 'egPetals' } },
  music: { mood: 'romantic' },
  titles: { countdown: 'Until we say yes again', events: 'The evening', venue: 'Under the olive trees', info: 'Before you come', rsvp: 'Will you be with us?' },
  demo: {
    cover: { partnerA: 'Tanvi', partnerB: 'Nikhil', subtitle: 'are getting engaged', heading: 'With love from both our families', message: 'Two families, two ribbons, one knot. Come and see us tie it.', date: '2027-02-14', time: '17:30', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'Dear family and friends', hosts: 'The Kulkarnis & the Hegdes (demo)', request: 'invite you to the engagement of', message: 'They met over a wrong coffee order and have shared one table since. Please join us as they exchange rings.', connector: '&' },
    events: [['Welcome drinks', '17:30', '18:30', 'Kokum coolers, filter coffee and time to find your cousins.', 'Soft pastels or linen'], ['Ring exchange', '18:45', '19:15', 'A short blessing from our grandparents, then the rings.'], ['Dinner in the garden', '19:30', '22:30', 'Long tables, acoustic songs and dishes from both homes.']],
    venue: ['The Olive Courtyard (demo)', 'Whitefield, Bengaluru, Karnataka', 'Second gate after the lake (demo)'],
    info: [['dress', 'What to wear', 'Soft colours suit the garden. Flat shoes are kinder on the grass.'], ['food', 'Food', 'Vegetarian and non-vegetarian counters are kept apart. Tell us about allergies.'], ['gift', 'Gifts', 'Your blessings are enough. Please bring yourselves.'], ['parking', 'Parking', 'Free valet parking at the main gate from 5 PM.']],
    rsvp: 'We are setting the long tables, so a quick reply helps us.', deadline: '2027-02-05', closing: ['See you in the garden', 'Thank you for being part of our story so far. We cannot wait to hug you.', 'Tanvi & Nikhil']
  }
});
export default config;
