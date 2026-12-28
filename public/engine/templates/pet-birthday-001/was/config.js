// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Pet birthday: an Indie dog and a grey cat wait by the cake. The guest throws the ball, the dog wags and watches it bounce,
// the candle lights and the bunting drops. Art: scripts/art/d_pet_birthday.py. Demo date: Sunday 13 June 2027 (no festival).
export const config = design({
  id: 'pet-birthday-001', name: 'Good Dog, Good Cat', occasion: 'personal', for: ['pet-birthday'], titleSuffix: 'Pet birthday invitation',
  words: { name: 'Pet’s name', sub: 'Line below (e.g. turns three)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Throw the ball', style: 'Playful', palette: 'festive',
    summary: 'A birthday invitation for a dog, a cat or both: guests throw the ball, tails wag, the candle lights on a bone-topped cake, and your pet’s name appears.',
    features: ['Throw-the-ball opening', 'Original dog and cat artwork', 'Party plan with paw prints', 'Notes for guests with pets', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Grandstander:wght@600;700;800', 'Nunito:wght@400;600;700;800'],
  palette: { teal: '#1D7F80', deep: '#0E5558', tan: '#D99A5B', cream: '#FFF1DC', coral: '#F0623F' },
  look: { foot: 'scene', cover: 'poster', cards: 'path', count: 'tiles', info: 'chips' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Somebody wants to play', sayKick: 'It is a birthday for', prompt: 'Tap to throw the ball', label: 'Invitation: a pet’s birthday party',
    steps: [[60, 'throw'], [1500, 'cake'], [1750, 'yay']], nameAt: 1900, leaveAt: 5000, bits: { n: 20, cls: 'pbBits' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Treats are served in', events: 'The party plan', venue: 'Follow your nose', info: 'House rules', rsvp: 'Will you come and play?' },
  demo: {
    cover: { partnerA: 'Laddoo', subtitle: 'the best boy in Indiranagar turns three', heading: 'A very good birthday', message: 'There will be a cake for him, a cake for you, and Mishti the cat watching all of us from the shelf.', date: '2027-06-13', time: '17:00', city: 'Bengaluru, Karnataka' },
    invite: { blessing: '', greeting: 'Dear humans and their pets', hosts: 'Sneha & Farhan (demo)', request: 'invite you to the third birthday of', message: 'Laddoo came to us from the lane behind our office, all ears and no manners. He still has the ears. Come and tell him he is a good boy.' },
    events: [['Hello and sniff', '17:00', '17:30', 'Leads on until everyone has met everyone.'], ['Ball games on the lawn', '17:30', '18:15', 'Fetch, a tunnel and a paddling pool.', 'Clothes that can meet mud'], ['Cake, two kinds', '18:15', '19:00', 'Plain peanut butter and pumpkin for the pets. Chocolate stays on the people’s table.']],
    venue: ['Sneha & Farhan’s garden (demo)', 'Indiranagar, Bengaluru, Karnataka', 'Ground floor, the gate with paw prints (demo)'],
    info: [['info', 'Bringing your dog?', 'Friendly and vaccinated, on a lead at the gate.'], ['diet', 'Allergies', 'Tell us about pets and people. No chocolate, grapes or onion for the dogs.'], ['kids', 'Children', 'Welcome. Please ask before you pat.'], ['gift', 'Gifts', 'Old towels or food for the street dogs we feed.']],
    rsvp: 'Count two legs and four legs, so there is cake for everyone.', deadline: '2027-06-09', closing: ['Bring your best wag', 'He will be at the gate before you ring the bell.', 'Laddoo, with Sneha & Farhan']
  }
});
export default config;
