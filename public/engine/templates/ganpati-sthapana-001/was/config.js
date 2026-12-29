// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Ganpati Sthapana: Bappa has come home in a palkhi, still covered with a red cloth. The guest lifts the cloth at the threshold,
// the dhol-tasha beats and the family's name appears. Art: scripts/art/d_ganpati_sthapana.py.
// Ganesh Chaturthi 2027: Saturday 4 September (Drik Panchang, Prokerala). Madhyahna muhurat about 11:04 to 13:30: the family confirms it with its panchang.
export const config = design({
  id: 'ganpati-sthapana-001', name: 'Bappa at the Door', occasion: 'puja', for: ['ganpati-sthapana'], titleSuffix: 'Ganpati Sthapana invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you to the sthapana)', date: 'Sthapana date', time: 'Time guests should come' },
  card: { opens: 'Lift the cloth from Bappa', style: 'Traditional', palette: 'festive',
    summary: 'Bappa waits in a flower palkhi at your door, covered in red. Guests lift the cloth, the dhol and tasha beat, and your sthapana invitation opens.',
    features: ['Lift-the-cloth opening', 'Original palkhi and wada doorway', 'Sthapana and aarti timings', 'Countdown to the sthapana', 'Venue with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Yatra One', 'Hind:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { turquoise: '#17A398', vermilion: '#B42A12', marigold: '#F2A71B', peacock: '#0A5F62', mint: '#E9F7F3' },
  look: { foot: 'scene', cover: 'card', cards: 'tag', count: 'tiles', info: 'list' },
  live: true, acts: { leave: [200, 540, 2.4], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 190, dir: -1 }, kickerHi: '॥ श्री गणेशाय नमः ॥', kicker: 'Someone has come home', sayKick: 'Bappa is home with', prompt: 'Lift the red cloth up', label: 'Invitation: Ganpati Sthapana at home',
    steps: [[60, 'open'], [500, 'dhol'], [800, 'lit']], nameAt: 1700, bits: { n: 24, cls: 'gsPet' } },
  music: { mood: 'devotional' },
  titles: { countdown: 'Until Bappa is seated', events: 'The morning of the sthapana', venue: 'Follow the dhol', info: 'Before you come', rsvp: 'Will you be at the door?' },
  demo: {
    cover: { partnerA: 'The Sawant Family', subtitle: 'invites you to the Ganpati sthapana', heading: 'Ganpati Sthapana', message: 'Bappa comes home in a palkhi this year. Stand with us at the door, and stay for the first aarti.', date: '2027-09-04', time: '10:30', city: 'Thane, Maharashtra' },
    invite: { blessing: '॥ श्री गजानन प्रसन्न ॥', greeting: 'Dear family and neighbours', hosts: 'Ashwini & Mahesh Sawant (demo)', request: 'ask you to join them as Bappa is seated at home', message: 'We welcome him at the door with aarti and lead him in. The pran pratishtha follows, and then all of us sing.' },
    events: [['Bappa at the door', '10:30', '11:00', 'The palkhi comes up the lane with dhol and tasha. We do the aarti at the threshold.', 'Traditional, easy to sit in'], ['Pran pratishtha', '11:15', '12:30', 'Guruji seats Bappa. Durva, red flowers and twenty-one modaks are offered.'], ['First aarti & lunch', '12:30', '14:30', 'Sukhkarta Dukhharta together, then varan bhaat, batata bhaji and modak.']],
    venue: ['Sawant Wada (demo)', 'Naupada, Thane West, Maharashtra', 'The blue house after the Ram temple (demo)'],
    info: [['clock', 'Come a little early', 'The palkhi reaches our door at half past ten.'], ['gift', 'What to bring', 'Durva, a red flower, or only yourself.'], ['food', 'Lunch', 'Pure vegetarian, cooked without onion or garlic.'], ['parking', 'Parking', 'At the school ground, two minutes on foot.']],
    rsvp: 'Tell us how many of you are coming, so there are enough modaks.', deadline: '2027-09-01', closing: ['Ganpati Bappa Morya!', 'Leave your shoes at the step and come straight in.', 'The Sawants']
  }
});
export default config;
