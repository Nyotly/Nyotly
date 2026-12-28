// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Buddhist wedding: a Navayana (Ambedkarite) wedding in Maharashtra, morning light, white cotton. The guest pulls one white
// thread; two bodhi boughs come together, the thread is tied, the candles are lit. The eight-spoked Dhamma wheel is on the sun.
// No image of the Buddha is drawn. Order used: Buddha Vandana with Trisharan and Panchsheel, the couple's vows and garlands,
// Mangal Sutta, then lunch. Families change it to their own vidhi. Demo date: Sunday 28 November 2027 (keeps clear of 6 December,
// Mahaparinirvan Din). Art: scripts/art/d_buddhist_wedding.py.
export const config = design({
  id: 'buddhist-wedding-001', name: 'Two Bodhi Leaves', occasion: 'wedding', wedding: true, price: 999, for: ['buddhist-wedding'], titleSuffix: 'Buddhist wedding invitation',
  card: { opens: 'Pull the white thread', style: 'Luxury', palette: 'light',
    summary: 'A Buddhist wedding invitation in white and morning blue: guests pull a white thread, two bodhi boughs come together and the candles light before the Dhamma wheel.',
    features: ['White thread opening', 'Original bodhi leaf and Dhamma wheel artwork', 'Vandana, vows and lunch timings', 'Both families named equally', 'Countdown to the vandana', 'Venue with Google Maps', 'Guest RSVP', 'Calm, romantic music'] },
  fonts: ['Forum', 'Mukta:wght@400;500;600;700', 'Tiro Devanagari Marathi'],
  palette: { white: '#F6FAFD', sky: '#BFD9EC', blue: '#27517F', leaf: '#2C5F4B', saffron: '#F39A2E' },
  look: { foot: 'wide', cover: 'frame', cards: 'list', count: 'round', info: 'chips' }, coverWide: 'wide.svg', blessingLang: 'mr',
  live: true, acts: { leave: [200, 430, 2.4], rsvp: { cam: [200, 430, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 170, dir: 1 }, kickerHi: 'नमो बुद्धाय', kickerLang: 'mr', kicker: 'One thread, two lives', sayKick: 'The wedding of', prompt: 'Pull the thread down', label: 'Invitation: a Buddhist wedding',
    steps: [[80, 'tied'], [650, 'lit'], [1000, 'wheel']], nameAt: 1700, leaveAt: 5400, bits: { n: 20, cls: 'bwPet' } },
  music: { mood: 'romantic' },
  titles: { countdown: 'Until the vandana', events: 'The morning', family: 'Our two families', venue: 'Where we gather', info: 'Before you come', rsvp: 'Will you be with us?', closing: 'Bhavatu Sabba Mangalam' },
  demo: {
    cover: { partnerA: 'Pradnya', partnerB: 'Siddhant', heading: 'With both our families', message: 'We begin our life together with the Trisharan, the Panchsheel and all of you around us.', date: '2027-11-28', time: '10:30', city: 'Nagpur, Maharashtra' },
    invite: { blessing: 'नमो बुद्धाय · जय भीम', greeting: 'Dear family and friends', hosts: 'Sangita & Milind Meshram · Vaishali & Anand Gajbhiye (demo)', request: 'invite you to the mangal parinay of', message: 'They met in a library queue, both holding the same book. Come and sit with us while they make their promises to each other.', connector: 'and' },
    events: [['Buddha Vandana', '10:30', '11:00', 'Candles and flowers are offered. Then we recite the Trisharan and the Panchsheel together.', 'White or soft colours'], ['Vows and garlands', '11:00', '11:45', 'The couple speak their vows as equals and exchange garlands. The Mangal Sutta follows, and you shower them with flowers.'], ['Lunch with the families', '12:00', '15:00', 'A Vidarbha vegetarian lunch, served at long tables.']],
    family: { brideTitle: 'Pradnya’s family', brideFamily: 'Sangita & Milind Meshram, Nagpur', groomTitle: 'Siddhant’s family', groomFamily: 'Vaishali & Anand Gajbhiye, Amravati' },
    venue: ['Bodhivan Hall (demo)', 'Laxmi Nagar, Nagpur, Maharashtra', 'Opposite the public library (demo)'],
    info: [['gift', 'Instead of gifts', 'Please bring a book. All of them go to a village library.'], ['etiquette', 'During the vandana', 'Please sit quietly and keep phones on silent.'], ['food', 'Food', 'Lunch is vegetarian. Mild food is ready for children.'], ['parking', 'Parking', 'In the school ground next door, from 9:30 AM.']],
    rsvp: 'Tell us how many of you will sit down to lunch.', deadline: '2027-11-18', closing: ['Bhavatu Sabba Mangalam', 'May all be well and happy. Thank you for beginning this life with us.', 'Pradnya & Siddhant']
  }
});
export default config;
