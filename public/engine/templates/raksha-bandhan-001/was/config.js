// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Raksha Bandhan: the guest draws the rakhi down to the wrist. The two threads swing round and tie, and the bead mandala turns.
// Art: scripts/art/d_raksha_bandhan.py.
// Raksha Bandhan 2027: Tuesday 17 August (Shravana Purnima; Drik Panchang, New Delhi: thread ceremony 5:51 AM to 12:58 PM, Bhadra over before sunrise).
export const config = design({
  id: 'raksha-bandhan-001', name: 'Dhaaga', occasion: 'festivals', for: ['raksha-bandhan'], titleSuffix: 'Raksha Bandhan invitation',
  words: { name: 'Family or host names', sub: 'Line below (e.g. invite you for Rakhi and lunch)', date: 'Raksha Bandhan date', time: 'Rakhi time' },
  card: { opens: 'Tie the rakhi', style: 'Playful', palette: 'festive',
    summary: 'Guests pull a bead rakhi down to a brother’s wrist. Its two threads swing round and tie, the bead mandala turns, and the invitation opens.',
    features: ['Rakhi tying opening', 'Original bead mandala rakhi', 'Rakhi, lunch and games timings', 'Countdown to the thread ceremony', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Fredoka:wght@500;600;700', 'Nunito:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { coral: '#FF7F62', turquoise: '#16A5A3', navy: '#17265A', sun: '#FFC93C', pink: '#F2447A' },
  look: { foot: 'scene', cover: 'card', cards: 'tag', count: 'tiles', info: 'notes', head: 'left', side: 'right' },
  live: true, acts: { leave: [200, 450, 2.6], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 160, dir: 1 }, kickerHi: 'शुभ रक्षा बंधन', kicker: 'One thread, one promise', sayKick: 'Rakhi morning with', prompt: 'Pull the rakhi to the wrist', label: 'Invitation: Raksha Bandhan at home',
    steps: [[40, 'tie'], [260, 'spin']], nameAt: 1200, leaveAt: 4600, bits: { n: 22, cls: 'rk-bits' } },
  music: { mood: 'cheerful' },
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
export default config;
