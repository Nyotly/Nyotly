import { design } from '../../kit.js';
// Thank-you gathering: a brown paper parcel tied with string. The guest pulls the loose end, the bow gives, the paper opens and their dabba is inside (own.js). The family is invented.
// Artwork: lit parcel, dog and gate made by scripts/art/lit/guru.py. Demo date: Saturday, 21 August 2027.
export const config = design({
  id: 'thank-you-gathering-001', name: 'Brown Paper & String', occasion: 'personal', for: ['thank-you-gathering'], titleSuffix: 'Thank-you gathering invitation',
  words: { name: 'Title (e.g. Thank You, All)', sub: 'Line below (e.g. who is saying thank you)', date: 'Date', time: 'Start time' },
  card: { opens: 'Untie the string', style: 'Warm', palette: 'light',
    summary: 'A thank-you lunch invitation: a brown paper parcel tied with string. Your guest pulls the loose end, the paper opens on its own and their own dabba is inside, washed and full.',
    features: ['A string bow to pull loose', 'A shelf of returned dabbas', 'A brown paper note', 'Days on a steel thali that turns', 'Sherbet, puran poli and chai', 'Photos on a garden swing', 'The dog that runs home', 'Mangoes for your notes', 'A parcel with the guest’s name', 'A blue gate to open'] },
  fonts: ['Young Serif', 'Karla:wght@400;500;600;700'],
  palette: { kraft: '#C99A66', cream: '#FBF5EA', sage: '#A9BB9A', plum: '#5B2A48', marigold: '#F08A14' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'This belongs to you', sayKick: 'From our home to yours', prompt: 'Pull the string down', label: 'Invitation: a thank-you gathering' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Lunch is in', events: 'A slow afternoon', venue: 'Come home', info: 'Little notes', rsvp: 'Can you come?' },
  demo: {
    cover: { partnerA: 'Thank You, All of You', subtitle: 'from Lata, Vinod and little Tara', heading: 'A lunch to say thanks', message: 'You sat with us in hospital, fed our dog and sent dinner for weeks. Now it is our turn to cook.', date: '2027-08-21', time: '12:30', city: 'Nashik, Maharashtra' },
    invite: { blessing: '', greeting: 'Dear neighbours, cousins and friends', hosts: 'Lata & Vinod Kulkarni (demo)', request: 'are cooking lunch for you, and we call it', message: 'Lata is well again, and we counted forty-one people who helped us get here. This lunch is for every one of you. There are no speeches, only food and a very full heart.' },
    events: [['Welcome and kokum sherbet', '12:30', '13:15', 'Find your name on a parcel by the door. It is yours to take home.'], ['Lunch under the mango tree', '13:15', '15:00', 'Puran poli, katachi amti, masale bhaat and mattha.', 'Cotton and easy'], ['Chai, songs and stories', '15:00', '17:00', 'Vinod has promised to sing only two songs.']],
    venue: ['Kulkarni home (demo)', 'Gangapur Road, Nashik, Maharashtra', 'The house with the blue gate (demo)'],
    info: [['gift', 'No gifts, please', 'You have already given us plenty.'], ['food', 'Food', 'A vegetarian lunch. Tell us about allergies.'], ['kids', 'Children', 'A swing, a hose pipe and no rules.'], ['weather', 'If it rains', 'We move to the veranda and carry on.']],
    rsvp: 'Tell us how many are coming, so there is a parcel for each of you.', deadline: '2027-08-14', closing: ['With all our hearts', 'We could not have managed without you. Come hungry.', 'Lata, Vinod and Tara']
  }
});
config.demo.gallery = { show: true, title: 'On our swing', items: [{ photo: 'asset:radha', caption: 'Radha, dinner every Tuesday' }, { photo: 'asset:imran', caption: 'Imran, walked the dog at six' }] };
config.assets = {
  radha: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman smiling' },
  imran: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
