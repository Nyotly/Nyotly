// The look this design had until 2026-12-28T02:59:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Roka: the Punjabi ceremony where both families say yes. The guest completes the shagun thaal: five kinds of dry fruit (with
// chuhare, dried dates), a coconut tied with mauli, and a phulkari chunni that unfolds under the thaal. A one-rupee coin on the
// shagun envelope. Art: scripts/art/d_roka.py. Demo date: Sunday 28 February 2027 (a weekend; not a claim about a muhurat).
export const config = design({
  id: 'roka-001', name: 'Shagun Da Thaal', occasion: 'engagement', for: ['roka'], titleSuffix: 'Roka invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Roka date', time: 'Welcome time' },
  card: { opens: 'Complete the shagun thaal', style: 'Traditional', palette: 'festive',
    summary: 'A Punjabi roka invitation: guests add dry fruits, a coconut tied with mauli and a phulkari chunni to the shagun thaal, and marigolds open around it.',
    features: ['Complete-the-thaal opening', 'Original phulkari embroidery art', 'Shagun and lunch timings', 'Countdown to the roka', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Yeseva One', 'Mukta Mahee:wght@400;600;700'],
  palette: { mustard: '#F9BE45', phulkari: '#B5124F', orange: '#D9560B', green: '#1F8A5B', ink: '#4A0A24' },
  look: { foot: 'scene', cover: 'poster', cards: 'panel', count: 'strip', info: 'chips', head: 'badge' }, blessingLang: 'pa',
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'each', kickerHi: 'ਰੋਕਾ', kickerLang: 'pa', kicker: 'Help us fill the thaal', sayKick: 'Rishta pakka', prompt: 'Place the three shaguns', label: 'Invitation: a roka ceremony', eachWait: 900,
    steps: [[100, 'gold'], [500, 'gen']], nameAt: 1700, leaveAt: 5000 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Till the dhol starts', events: 'The day', venue: 'Come home', info: 'Good to know', rsvp: 'Tussi aa rahe ho?' },
  demo: {
    cover: { partnerA: 'Kritika', partnerB: 'Sahil', subtitle: 'are officially taken', heading: 'Our families have said yes', message: 'The rishta is fixed and the ladoos are ordered. Come and give them your blessings.', date: '2027-02-28', time: '11:00', city: 'Amritsar, Punjab' },
    invite: { blessing: 'ਵਧਾਈਆਂ', greeting: 'Dear family and friends', hosts: 'The Khannas & the Malhotras (demo)', request: 'invite you to the roka of', message: 'It is a small ceremony at home with a big lunch after it. Elders will do the tilak and give the shagun, and the rest of us will dance.', connector: 'te' },
    events: [['Chai and welcome', '11:00', '11:45', 'Kulcha, chana and hot chai in the front garden, with a dholi at the gate.', 'Bright Indian wear'], ['Tilak and shagun', '11:45', '12:45', 'Both families give the shagun, and Kritika receives her phulkari chunni.'], ['Lunch and dhol', '13:00', '16:00', 'Sarson da saag, makki di roti, and dhol until the last guest sits down.']],
    venue: ['Khanna home (demo)', 'Ranjit Avenue, Amritsar, Punjab', 'White gate opposite the park (demo)'],
    info: [['dress', 'Dress', 'Phulkari, bandhani, anything with colour.'], ['gift', 'Shagun', 'Your blessings are enough for us.'], ['food', 'Food', 'The full lunch is vegetarian.'], ['parking', 'Parking', 'Use the park side of the road.']],
    rsvp: 'Tell us how many plates of kulcha to keep for you.', deadline: '2027-02-22', closing: ['Vadhaiyan ji vadhaiyan', 'Bring your blessings and your dancing shoes. We will keep the ladoos ready.', 'The Khannas & the Malhotras']
  }
});
export default config;
