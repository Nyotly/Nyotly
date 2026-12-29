// The look this design had until 2026-12-29T22:37:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Buddha Purnima (Vaishakha full moon): seen from under a Bodhi tree, the moon climbs behind a stupa drawn after Sanchi, the leaves
// catch its light and lotus lamps drift out. The Buddha is not pictured: the empty seat under the tree is the early sign for him.
// Art: scripts/art/d_buddha_purnima.py. Buddha Purnima 2027: Thursday 20 May (Drik Panchang, Office Holidays).
export const config = design({
  id: 'buddha-purnima-001', name: 'Vaishakha Moon', occasion: 'puja', for: ['buddha-purnima'], titleSuffix: 'Buddha Purnima invitation',
  words: { name: 'Vihara, sangha or family name', sub: 'Line below (e.g. a day of vandana and lamps)', date: 'Buddha Purnima date', time: 'Time of the first vandana' },
  card: { opens: 'Touch the sky for moonrise', style: 'Modern', palette: 'dark',
    summary: 'A Buddha Purnima invitation: guests touch the sky, the full moon rises behind a stupa, Bodhi leaves shine and lotus lamps float out over the water.',
    features: ['Moonrise opening', 'Original Bodhi tree, stupa and lotus lamps', 'Vandana, dhamma talk and lamp timings', 'Countdown to the full moon', 'Vihara with Google Maps', 'Guest RSVP', 'Quiet meditative music'] },
  fonts: ['Philosopher:wght@400;700', 'Nunito Sans:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { night: '#16233A', moon: '#E9CF94', lotus: '#F2B7C4', leaf: '#9FB596', mist: '#C4CFDB' },
  look: { foot: 'scene', cover: 'full', cards: 'path', count: 'round', info: 'chips' },
  live: true, acts: { leave: [230, 320, 2.4], rsvp: { cam: [200, 430, 400], ar: 1 } },
  opening: { act: 'tap', kickerHi: 'बुद्धं सरणं गच्छामि', kicker: 'The Vaishakha full moon', sayKick: 'Buddha Purnima at', prompt: 'Touch the sky', label: 'Invitation: Buddha Purnima',
    steps: [[50, 'moon'], [1200, 'leaves'], [1500, 'lamps']], nameAt: 2400 },
  music: { mood: 'devotional', volume: .28 },
  titles: { countdown: 'The full moon in', events: 'From dawn to moonrise', venue: 'The vihara', rsvp: 'Will you light a lamp with us?', info: 'Before you come' },
  demo: {
    cover: { partnerA: 'Jetavan Buddha Vihara', subtitle: 'invites you to a day of vandana and lamps', heading: 'Buddha Purnima 2027', message: 'We remember the birth, the awakening and the parinibbana of the Buddha, all on one full moon.', date: '2027-05-20', time: '06:30', city: 'Nagpur, Maharashtra' },
    invite: { blessing: 'नमो बुद्धाय', greeting: 'Namo Buddhay', hosts: 'Bhante Sumedh, Sheela & Milind Wankhede (demo)', request: 'invite you to spend the full moon day at', message: 'Come for the morning vandana, the shared kheer at noon or the lamps at night. Everyone is welcome, of any faith.' },
    events: [['Buddha Vandana', '06:30', '08:00', 'Trisharan and Panchsheel together, then twenty minutes of silent sitting.', 'White or light colours', '2027-05-20'], ['Dhamma talk & kheer', '11:00', '13:30', 'A short talk on metta, loving kindness. After it we share kheer and a simple meal.', '', '2027-05-20'], ['Lamps on the water', '18:45', '20:30', 'We walk round the stupa and float a lamp each as the moon comes up.', '', '2027-05-20']],
    venue: ['Jetavan Buddha Vihara (demo)', 'Kamptee Road, Nagpur, Maharashtra', 'By the lotus pond (demo)'],
    info: [['gift', 'Dana', 'Books and notebooks for the children’s library.'], ['food', 'Food', 'Vegetarian, cooked by volunteers.'], ['weather', 'May heat', 'Shaded seating, cold water and coolers all day.'], ['etiquette', 'In the hall', 'Shoes outside and phones silent, please.']],
    rsvp: 'We make one lotus lamp for every guest, so please tell us how many of you will come.', deadline: '2027-05-14', closing: ['Bhavatu Sabba Mangalam', 'May all beings be well. We will keep a lamp for you.', 'Jetavan Buddha Vihara']
  }
});
export default config;
