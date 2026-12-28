// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Sagai: two families, one jewel. Each half of a pierced-gold (jali) pendant hangs on its own family's pearls; the guest slides
// them together, a rose opens in the middle and holds the ring. Set in a painted Shekhawati haveli.
// Art: scripts/art/d_sagai.py. Demo date: Akshaya Tritiya, Sunday 9 May 2027 (Drik Panchang, Prokerala; 8 May in some countries).
export const config = design({
  id: 'sagai-001', name: 'Jali Pendant', occasion: 'engagement', for: ['sagai'], titleSuffix: 'Sagai invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Sagai date', time: 'Welcome time' },
  card: { opens: 'Join the two halves', style: 'Luxury', palette: 'royal',
    summary: 'A sagai invitation in a painted haveli: guests slide two halves of a gold pendant together, a rose opens in the middle and the ring appears.',
    features: ['Join-the-pendant opening', 'Original pierced-gold and emerald jewellery art', 'Tilak, rings and dinner timings', 'Countdown to the sagai', 'Venue with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Bodoni Moda:ital,opsz,wght@0,6..96,500;1,6..96,500', 'Mulish:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { rani: '#B5135F', emerald: '#0E6B4F', gold: '#D9A136', mint: '#EFF7F0', ink: '#3A0720' },
  look: { foot: 'wide', cover: 'frame', cards: 'plain', count: 'round', info: 'grid' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 420, 2.6], rsvp: { cam: [200, 450, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 150, dir: 1 }, kickerHi: 'सगाई', kicker: 'Two families, one jewel', sayKick: 'With our elders’ blessings', prompt: 'Slide the halves together', label: 'Invitation: a sagai ceremony',
    steps: [[50, 'join'], [650, 'bloom'], [1300, 'ring']], nameAt: 1900, leaveAt: 5300, bits: { n: 16, cls: 'sgSpark' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'Until we meet', events: 'The celebration', venue: 'The haveli', info: 'For our guests', rsvp: 'Will you bless them?' },
  demo: {
    cover: { partnerA: 'Nandini', partnerB: 'Devansh', subtitle: 'invite you to their sagai', heading: 'With the blessings of our elders', message: 'On Akshaya Tritiya, two families become one.', date: '2027-05-09', time: '18:00', city: 'Mandawa, Rajasthan' },
    invite: { blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family and friends', hosts: 'The Poddar & Saraf families (demo)', request: 'request the pleasure of your company at the sagai of', message: 'We have chosen Akshaya Tritiya for the day. Come early to see the painted walls in the evening light.', connector: '&' },
    events: [['Welcome and sherbet', '18:00', '18:45', 'Khus and rose sherbet in the first courtyard.', 'Jewel colours'], ['Tilak and rings', '19:00', '20:00', 'The families exchange tilak and gifts, then Nandini and Devansh exchange rings.'], ['Dinner and folk music', '20:15', '23:00', 'Dal baati churma, gatte and ker sangri, with Manganiyar singers.']],
    venue: ['Poddar Haveli (demo)', 'Mandawa, Jhunjhunu, Rajasthan', 'Second lane after the clock tower (demo)'],
    info: [['weather', 'May evenings', 'It is hot until sunset. Light silk or cotton is best.'], ['transport', 'Travel', 'A coach leaves Jaipur at 1 PM. Please book a seat in your reply.'], ['stay', 'Stay', 'Rooms are kept for guests from outside Mandawa.'], ['food', 'Food', 'All food is vegetarian. Jain meals on request.']],
    rsvp: 'Tell us if you need a room or a seat in the coach.', deadline: '2027-04-25', closing: ['Padharo sa', 'The doors will be open and the lamps will be lit for you.', 'The Poddar & Saraf families']
  }
});
export default config;
