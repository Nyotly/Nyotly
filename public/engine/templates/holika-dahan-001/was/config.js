// The look this design had until 2026-12-29T13:10:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Holika Dahan: the holi of wood, straw and cow-dung garlands (badkulla) waits under the full moon of Phalgun. The guest presses
// and holds, the fire climbs, sparks go up. Art: scripts/art/d_holika_dahan.py.
// Holika Dahan 2027: Sunday 21 March, Purnima evening; Jaipur muhurat 6:38 pm to 9:00 pm (drikpanchang.com). Colours follow on
// Monday 22 March. A few regional calendars print 22 March for the fire, and the muhurat changes with the city: the host edits both.
export const config = design({
  id: 'holika-dahan-001', name: 'Phalgun Fire', occasion: 'festivals', for: ['holika-dahan'], titleSuffix: 'Holika Dahan invitation',
  words: { name: 'Host, society or family name', sub: 'Line below (e.g. invites you to Holika Dahan)', date: 'Holika Dahan date', time: 'Puja time' },
  card: { opens: 'Press and hold to light it', style: 'Traditional', palette: 'dark',
    summary: 'A Holika Dahan invitation: guests press and hold to light the holi under a full moon, the fire climbs, and your name rises with the sparks.',
    features: ['Hold-to-light opening', 'Original bonfire, badkulla and moon', 'Puja and fire muhurat', 'What to bring for the puja', 'Fire safety notes', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Inknut Antiqua:wght@500;600;700', 'Mukta:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { charcoal: '#171116', wood: '#6E4630', ember: '#E8431A', flame: '#FFB13C', moon: '#FBE9C2' },
  look: { foot: 'scene', cover: 'poster', cards: 'list', count: 'strip', info: 'list', head: 'left' },
  live: true, acts: { leave: [200, 520, 2.4], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 1800, kickerHi: 'होलिका दहन', kicker: 'Full moon of Phalgun', sayKick: 'Holika Dahan with', prompt: 'Press and hold to light', label: 'Invitation: Holika Dahan',
    steps: [[50, 'lit'], [400, 'sparks']], nameAt: 1300, leaveAt: 4900, bits: { n: 36, cls: 'hdspark' } },
  music: { mood: 'festive' },
  titles: { countdown: 'Until the fire is lit', events: 'The evening, by the clock', venue: 'Where the holi stands', info: 'Before the fire', rsvp: 'Will you stand with us?' },
  demo: {
    cover: { partnerA: 'Shanti Kunj Residents', subtitle: 'invite you to Holika Dahan', heading: 'Sunday, under the full moon', message: 'Bring the children and the grandparents. We do the puja together, light the holi, and walk round it as neighbours.', date: '2027-03-21', time: '18:15', city: 'Jaipur, Rajasthan' },
    invite: { blessing: 'होली की शुभकामनाएँ', greeting: 'Dear neighbours', hosts: 'Rekha Shekhawat & the Holi committee (demo)', request: 'invite you to our Holika Dahan, hosted by', message: 'Little Prahlad kept his faith and the fire did not touch him. Every year we light the holi, and then we tell the children his story.' },
    events: [['Puja at the holi', '18:15', '18:50', 'Water, roli, raw cotton thread, gulal and new grain. Come with your thali or share ours.', 'Cotton, please'], ['The fire is lit', '18:55', '19:45', 'Within the evening muhurat. We walk round it, then roast the new barley.'], ['Gujiya & Prahlad’s story', '19:45', '21:00', 'Hot milk, gujiya and mathri on the lawn.']],
    venue: ['Shanti Kunj central ground (demo)', 'Vaishali Nagar, Jaipur, Rajasthan', 'Enter by the park side gate (demo)'],
    info: [['info', 'Keep back', 'Stay outside the white chalk ring, always.'], ['kids', 'Children', 'Each child stays with one grown-up near the fire.'], ['dress', 'Clothes', 'Cotton only. Tie up long hair and dupattas.'], ['gift', 'Bring', 'A coconut or a few ears of barley. No plastic, no green wood.']],
    rsvp: 'A count helps us with the gujiya and the chairs.', deadline: '2027-03-18', closing: ['See you by the fire', 'Colours begin the next morning, Monday 22 March. Wear something old.', 'Shanti Kunj Holi committee']
  }
});
export default config;
