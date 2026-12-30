import { design } from '../../kit.js';
// Cocktail party: a seventies home bar, half an orange on a glass squeezer. The guest twists it, the tall glass fills and a striped sun comes up behind (own.js). Artwork: lit pieces made by
// scripts/art/lit/cocktail.py. Demo date: Saturday 24 April 2027 (free choice; sunset in Goa is about 6:45 PM). Goa's legal drinking age is 21; the text only says "legal age".
export const config = design({
  id: 'cocktail-party-001', name: 'Shake Up a Sunset', occasion: 'parties', for: ['cocktail-party'], titleSuffix: 'Cocktail party invitation', single: true,
  words: { name: 'Party name or host', sub: 'Line below the name', date: 'Party date', time: 'First pour' },
  card: { opens: 'Squeeze an orange', style: 'Playful', palette: 'festive',
    summary: 'A cocktail party invitation: half an orange on a glass squeezer. Your guest twists it, the tall glass fills from the bottom, and a striped seventies sun comes up behind it.',
    features: ['An orange to squeeze by hand', 'Four drinks to try', 'Letter behind a bead curtain', 'Days in a lava lamp', 'A loud shirt for every hour', 'Photos on an old television', 'A van down the palm road', 'Coasters to turn for your notes', 'A tall glass with the guest’s name', 'A sun that goes down when asked'] },
  fonts: ['Caprasimo', 'Outfit:wght@400;500;600;700'],
  palette: { teal: '#0E5C62', tangerine: '#F0702A', mustard: '#F9A72B', rust: '#C8401F', cream: '#FFF1D6' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Fresh, or nothing', sayKick: 'You are invited to', prompt: 'Twist the orange', label: 'Invitation: a cocktail party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'First pour in', events: 'What we are pouring', venue: 'Find the bar', info: 'Before you sip', rsvp: 'Shall we chill a glass?' },
  demo: {
    cover: { partnerA: 'Citrus Hour', subtitle: 'cocktails, small plates and good company', heading: 'Rhea & Vikram open the bar', message: 'Come for one drink and stay for the records. The oranges are from the garden.', date: '2027-04-24', time: '18:30', city: 'Assagao, Goa' },
    invite: { greeting: 'Hello, you', hosts: 'Rhea & Vikram Lobo (demo)', request: 'are shaking drinks and would love you at', message: 'We found our parents’ old bar trolley, polished it for two days and now it needs guests around it.' },
    events: [['Golden hour', '18:30', '19:30', 'The house sunset cooler, with or without gin. Watch the sky from the steps.', 'Prints and big collars'], ['Shake your own', '19:30', '21:00', 'Pick a citrus, pick a herb, and make a drink for someone else.'], ['Last orders', '21:00', '22:30', 'Slow records, warm snacks and one final round.']],
    venue: ['The Lobo house (demo)', 'Assagao, Bardez, Goa', 'Teal gate after the bakery (demo)'],
    info: [['food', 'Light bites', 'Small plates all evening, not a full dinner. Half of them are vegetarian.'], ['essentials', 'No alcohol?', 'Every drink on the list has a version without it.'], ['transport', 'Going home', 'Please do not drink and drive. We will book cabs from the gate.'], ['info', 'At the bar', 'Cocktails are only for guests of legal age.']],
    rsvp: 'Tell us how many are coming, so we have enough ice.', deadline: '2027-04-19', closing: ['See you at the bar', 'Bring your loudest shirt. We will bring the oranges.', 'Rhea & Vikram']
  }
});
config.demo.gallery = { show: true, title: 'On channel two', items: [{ photo: 'asset:rhea', caption: 'Rhea, who makes them strong' }, { photo: 'asset:vikram', caption: 'Vikram, who found the trolley' }] };
config.assets = {
  rhea: { src: '/assets/nyotly-birthday/04-adults/woman-gold-lace-b.webp', alt: 'A sample photograph of a woman smiling' },
  vikram: { src: '/assets/nyotly-birthday/04-adults/man-navy-waistcoat-d.webp', alt: 'A sample photograph of a man in a waistcoat' }
};
export default config;
