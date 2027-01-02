// The look this design had until 2026-12-30T08:11:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Fruit and vegetable day: a striped market stall with six sleepy fruits and vegetables in crates. The guest taps each one; it wakes
// up, jumps and lands in the basket. The page keeps the stall: awning, pea vines and the full basket at the foot of the cover.
// Art: scripts/art/d_fruit_vegetable_day.py. Demo date: Friday 3 September 2027, inside India's National Nutrition Week (1 to 7 September).
export const config = design({
  id: 'fruit-vegetable-day-001', name: 'Market Basket', occasion: 'education', for: ['fruit-vegetable-day'], titleSuffix: 'Fruit and Vegetable Day invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. Fruit and Vegetable Day)', date: 'Event date', time: 'Start time' },
  card: { opens: 'Fill the market basket', style: 'Playful', palette: 'light',
    summary: 'A Fruit and Vegetable Day invitation: guests tap six sleepy fruits and vegetables, each one wakes up and jumps into the basket. Then the plan, costume help and RSVP.',
    features: ['Fill-the-basket opening', 'Original smiling produce artwork', 'Plan for the morning', 'Costume and tiffin ideas', 'Countdown to market day', 'Map and directions', 'Parent RSVP'] },
  fonts: ['Chewy', 'Rubik:wght@400;500;600;700'],
  palette: { melon: '#FF5C7A', leaf: '#1F7A3C', mint: '#EAF9E7', carrot: '#FF8420', straw: '#F3D37C' }, coverWide: 'wide.svg',
  look: { foot: 'wide', cover: 'frame', cards: 'plain', count: 'tiles', info: 'chips' },
  live: true, acts: { leave: [200, 600, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'Good morning, market', sayKick: 'Fresh fun today at', prompt: 'Tap to wake each one', label: 'Invitation: Fruit and Vegetable Day at school', eachWait: 900,
    steps: [[100, 'sun'], [300, 'hop']], nameAt: 900, leaveAt: 4700, bits: { n: 18, cls: 'fv-lf' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'The market opens in', events: 'At the market', venue: 'Find our stall', info: 'Helpful things', rsvp: 'Shall we save you a mat?' },
  demo: {
    cover: { partnerA: 'Green Gate School', subtitle: 'Fruit and Vegetable Day', heading: 'Nursery to Class 2', message: 'Our children turn into carrots, mangoes and brinjals, and run a small market.', date: '2027-09-03', time: '09:15', city: 'Coimbatore, Tamil Nadu' },
    invite: { greeting: 'Dear parents', hosts: 'The junior school of Green Gate School (demo)', request: 'invites you to a morning market at', message: 'It is National Nutrition Week, so we will smell, count, wash and taste. Your child will also tell you why their fruit or vegetable is the best one.' },
    events: [['Who am I?', '09:15', '10:00', 'Children come dressed as a fruit or vegetable and say two lines about it.'], ['Little market', '10:00', '10:45', 'Buy tomatoes with paper coins. Every rupee has to be counted aloud.'], ['Rainbow plate', '10:45', '11:15', 'We make a fruit chaat and a kosumalli (moong dal salad) together, and eat them.']],
    venue: ['Green Gate School lawn (demo)', 'R. S. Puram, Coimbatore, Tamil Nadu', 'The hall next door if it rains (demo)'],
    info: [['dress', 'Costume', 'A paper leaf cap and one plain colour is plenty.'], ['gift', 'Please send', 'One washed fruit or vegetable, named, for the basket.'], ['food', 'Allergies', 'Tell the class teacher by Tuesday, 31 August.'], ['info', 'After the market', 'What is left goes to the school kitchen and the compost pit.']],
    rsvp: 'Tell us how many are coming, so we can cut enough fruit.', deadline: '2027-08-31', closing: ['Come hungry', 'Bring a cloth bag. Our small shopkeepers do not give plastic.', 'The junior school teachers']
  }
});
export default config;
