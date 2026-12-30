// The look this design had until 2026-12-30T11:20:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Fruit and Vegetable Day: a tuft of leaves in the soil. The guest pulls, a carrot comes out and its neighbours follow (own.js). School and children are invented.
// Artwork: lit vegetables and cut fruit made by scripts/art/lit/kapda.py. Demo date: Friday, 3 September 2027.
export const config = design({
  id: 'fruit-vegetable-day-001', name: 'Market Basket', occasion: 'education', for: ['fruit-vegetable-day'], titleSuffix: 'Fruit and Vegetable Day invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. Fruit and Vegetable Day)', date: 'Event date', time: 'Start time' },
  card: { opens: 'Pull the carrot', style: 'Playful', palette: 'light',
    summary: 'A Fruit and Vegetable Day invitation: a tuft of leaves sticks out of the soil. Your guest pulls, a very pleased carrot comes out, its neighbours follow and the school’s name appears.',
    features: ['A carrot to pull out', 'A crate of vegetables that talk', 'An invitation on a paper bag', 'Days on a weighing scale', 'A costume, a market and a rainbow bowl', 'Photos as fruit stickers', 'A tractor to the lawn', 'Cut fruit for your notes', 'The guest’s name in a pea pod', 'A basket to fill'] },
  fonts: ['Chewy', 'Rubik:wght@400;500;600;700'],
  palette: { melon: '#FF5C7A', leaf: '#1F7A3C', mint: '#EAF9E7', carrot: '#FF8420', straw: '#F3D37C' }, coverWide: 'wide.svg',
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T08:11:00Z',
  opening: { kicker: 'Something is stuck', sayKick: 'Fresh fun today at', prompt: 'Pull it up', label: 'Invitation: Fruit and Vegetable Day at school' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The market opens in', events: 'At the market', venue: 'Find our stall', info: 'Helpful things', rsvp: 'Shall we save you a mat?' },
  demo: {
    cover: { partnerA: 'Green Gate School', subtitle: 'Fruit and Vegetable Day', heading: 'Nursery to Class 2', message: 'Our children turn into carrots, mangoes and brinjals, and run a small market.', date: '2027-09-03', time: '09:15', city: 'Coimbatore, Tamil Nadu' },
    invite: { greeting: 'Dear parents', hosts: 'The junior school of Green Gate School', request: 'invites you to a morning market at', message: 'It is National Nutrition Week, so we will smell, count, wash and taste. Your child will also tell you why their fruit or vegetable is the best one.' },
    events: [['Who am I?', '09:15', '10:00', 'Children come dressed as a fruit or vegetable and say two lines about it.'], ['Little market', '10:00', '10:45', 'Buy tomatoes with paper coins. Every rupee has to be counted aloud.'], ['Rainbow plate', '10:45', '11:15', 'We make a fruit chaat and a kosumalli (moong dal salad) together, and eat them.']],
    venue: ['Green Gate School lawn', 'R. S. Puram, Coimbatore, Tamil Nadu', 'The hall next door if it rains'],
    info: [['dress', 'Costume', 'A paper leaf cap and one plain colour is plenty.'], ['gift', 'Please send', 'One washed fruit or vegetable, named, for the basket.'], ['food', 'Allergies', 'Tell the class teacher by Tuesday, 31 August.'], ['info', 'After the market', 'What is left goes to the school kitchen and the compost pit.']],
    rsvp: 'Tell us how many are coming, so we can cut enough fruit.', deadline: '2027-08-31', closing: ['Come hungry', 'Bring a cloth bag. Our small shopkeepers do not give plastic.', 'The junior school teachers']
  }
});
config.demo.gallery = { show: true, title: 'Very fresh', items: [{ photo: 'asset:tenmozhi', caption: 'Tenmozhi, tomato, two lines ready' }, { photo: 'asset:arul', caption: 'Arul, wanted to be a mango' }] };
config.assets = {
  tenmozhi: { src: '/assets/nyotly-birthday/02-children/girl-yellow-flower-crown-d.webp', alt: 'A sample photograph of a girl in a yellow flower crown' },
  arul: { src: '/assets/nyotly-birthday/02-children/boy-suspenders-laughing-a.webp', alt: 'A sample photograph of a boy laughing' }
};
export default config;
