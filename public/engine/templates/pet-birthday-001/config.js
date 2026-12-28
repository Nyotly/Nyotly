import { design } from '../../kit.js';
// Good Dog, Good Cat: a ball rolls through the pet flap and the door bursts open. The page is a sitting room at floor height: throw the ball, scratch his ears, let the cat push a photograph off the shelf.
export const config = design({
  id: 'pet-birthday-001', name: 'Good Dog, Good Cat', occasion: 'personal', for: ['pet-birthday'], titleSuffix: 'Pet birthday invitation',
  words: { name: 'Pet’s name', sub: 'Line below (e.g. turns three)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Roll a ball through the pet door', style: 'Playful', palette: 'festive',
    summary: 'A birthday for a dog, a cat or both: roll a ball through the pet door, throw it for the puppy, scratch behind his ears and shake a paw to reply.',
    features: ['A pet door that bursts open', 'A ball he runs after and brings back', 'A letter somebody has chewed', 'Ears to scratch, with a happiness meter', 'A lead that runs through the plan', 'A biscuit jar countdown to shake', 'A cat who pushes photographs off the shelf', 'Paw prints to the party', 'House rules beside squeaky toys', 'A paw to shake for the reply', 'A sleeping dog at the end'] },
  fonts: ['Grandstander:wght@600;700;800', 'Nunito:wght@400;600;700;800'],
  palette: { teal: '#1D7F80', deep: '#0E5558', tan: '#D99A5B', cream: '#FFF1DC', coral: '#F0623F' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Somebody is behind this door', sayKick: 'It is a birthday for', prompt: 'Roll the ball in', label: 'Invitation: a pet’s birthday party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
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
Object.assign(config.demo, {
  star: { show: true, title: 'Scratch here', photo: 'asset:laddoo', line: 'Three years old and still scared of the mixer', text: '', facts: [{ k: 'Answers to', v: 'Laddoo, beta, biscuit' }, { k: 'Best trick', v: 'Looking hungry' }, { k: 'Sworn enemy', v: 'The doorbell' }] },
  gallery: { show: true, title: 'Mishti did this', items: [{ photo: 'asset:trail', caption: 'Bubbles. He ate most of them' }, { photo: 'asset:hug', caption: 'His two favourite people' }, { photo: 'asset:gang', caption: 'The Indiranagar fan club' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  laddoo: { src: `${LIB}16-animals-and-characters/puppy-bow.webp`, alt: 'A happy puppy with a bow' },
  trail: { src: `${LIB}32-family-moments/family-children-bubbles.webp`, alt: 'Children playing with bubbles' },
  hug: { src: `${LIB}32-family-moments/family-siblings-hug.webp`, alt: 'A brother and sister hugging' },
  gang: { src: `${LIB}23-birthday-moments/moment-group-selfie.webp`, alt: 'Friends taking a selfie' }
};
export default config;
