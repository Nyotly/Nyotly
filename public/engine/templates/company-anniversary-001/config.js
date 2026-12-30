import { design } from '../../kit.js';
// Company anniversary: a company's age, written the way a tree writes it. The guest draws circles with one finger and the trunk grows a ring for every turn (own.js). No year is drawn into the art, so the
// design serves any anniversary. Artwork: lit pieces made by scripts/art/lit/tana.py. Company and people are invented. Demo date: Saturday 10 July 2027.
export const config = design({
  id: 'company-anniversary-001', name: 'Growth Rings', occasion: 'corporate', for: ['company-anniversary'], titleSuffix: 'Company anniversary invitation',
  words: { name: 'Company name', sub: 'Line below (e.g. 25 years)', date: 'Celebration date', time: 'Guests arrive from' },
  card: { opens: 'Draw circles, grow the tree', style: 'Modern', palette: 'dark',
    summary: 'A company anniversary invitation: your guest draws circles with one finger, and a tree trunk grows ring by ring until it fills the screen and puts out leaves.',
    features: ['A trunk that grows under your finger', 'Rings with something to say', 'A letter under a pressed leaf', 'Days cut into bark', 'Lathe, wooden medal and veena', 'Photos in slices of wood', 'The company bus', 'Leaves to turn for your notes', 'A sapling with the guest’s name', 'A small plant to grow at the end'] },
  fonts: ['DM Serif Display', 'Figtree:wght@400;600;700'],
  palette: { sage: '#E9EEE6', forest: '#1F4D3A', deep: '#0F2C21', bronze: '#A8692B', linen: '#F1EBDD' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T06:22:00Z',
  opening: { kicker: 'How old is a tree?', sayKick: 'You are invited to celebrate', prompt: 'Draw circles with one finger', label: 'Invitation: a company anniversary' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'We celebrate in', events: 'The evening', venue: 'Where we meet', info: 'Good to know', rsvp: 'Will you be with us?', closing: 'Thank you for growing with us' },
  demo: {
    cover: { partnerA: 'Shilavan Engineering', subtitle: 'Twenty-five years, one ring at a time', heading: '25th anniversary', message: 'We began in a rented shed with two lathes. Please join us to thank the people who made the rest possible.', date: '2027-07-10', time: '17:30', city: 'Coimbatore, Tamil Nadu' },
    invite: { greeting: 'Dear friends and colleagues', hosts: 'Meenakshi & R. Karthikeyan, founders (demo)', request: 'invite you and your family to our silver jubilee evening', message: 'Everyone who has worked here, supplied us or bought from us has a ring in this tree. We would like to say thank you in person.' },
    events: [['Factory walk', '17:30', '18:30', 'See the first lathe, the new line and the wall of old photographs.'], ['Thanks & long-service awards', '18:45', '19:45', 'We honour colleagues who have been here twenty years or more.'], ['Dinner by the lawn', '20:00', '22:00', 'Under a rain-proof roof: Kongu Nadu dishes, filter coffee and a live veena recital.']],
    venue: ['Shilavan campus (demo)', 'Peelamedu, Coimbatore, Tamil Nadu', 'Gate 1, beside the neem trees (demo)'],
    info: [['transport', 'Buses', 'From Gandhipuram at 16:45, back at 22:15.'], ['kids', 'Families', 'Children are welcome. Play area by the lawn.'], ['food', 'Dinner', 'Vegetarian and non-vegetarian counters.'], ['gift', 'Gifts', 'No gifts, please. Old photographs are welcome.']],
    rsvp: 'Tell us how many of your family will come, so we can plan the buses and dinner.', deadline: '2027-07-01', closing: ['Thank you for growing with us', 'There is a sapling for every family to take home and plant.', 'The Shilavan family']
  }
});
config.demo.gallery = { show: true, title: 'The founders', items: [{ photo: 'asset:meenakshi', caption: 'Meenakshi, who kept the first ledger' }, { photo: 'asset:karthikeyan', caption: 'Karthikeyan, still first on the floor' }] };
config.assets = {
  meenakshi: { src: '/assets/nyotly-birthday/04-adults/woman-gold-saree-laughing-a.webp', alt: 'A sample photograph of a woman in a saree' },
  karthikeyan: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
