import { design } from '../../kit.js';
// Couple celebration: a party in a small flat, room by room (own.js; renders: scripts/art/home3d). The quiz is made from what the couple writes about themselves.
// Demo date: Saturday 3 April 2027 (free choice; clear of Ramzan and of Maha Shivaratri, 6 March).
export const config = design({
  id: 'couple-celebration-001', name: 'Balcony of Us', occasion: 'engagement', for: ['couple-celebration'], titleSuffix: 'Couple celebration invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Party date', time: 'Start time' },
  card: { opens: 'Ring the bell', style: 'Modern', palette: 'pastel',
    summary: 'A couple celebration invitation set in a little flat: guests ring the bell, switch on the lights room by room, play a quiz about the couple and leave their shoes at the door.',
    features: ['A doorbell and a door that opens', 'A balcony that turns from dusk to night', 'Names in fridge letters to push about', 'Rooms with working light switches', 'A quiz made from your own answers', 'An oven clock for the days', 'Photographs in a crate of records', 'Notes that grow in pots', 'Shoes on the mat for every yes', 'Romantic music'] },
  fonts: ['Baloo 2:wght@800', 'Onest:wght@500;600;700;800'],
  palette: { lilac: '#C9BEF0', ink: '#231A5C', marigold: '#F9B233', raspberry: '#C2334F', teal: '#0F5A5C' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Someone is home', prompt: 'Ring the bell', label: 'Invitation: a couple celebration' },
  music: { mood: 'romantic', optIn: true },
  order: ['cover', 'invite', 'events', 'couple', 'countdown', 'gallery', 'info', 'story', 'venue', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Kettle on in', events: 'An evening on the balcony', venue: 'Third floor, blue door', info: 'Little notes', rsvp: 'Shall we save you a chair?' },
  demo: {
    cover: { partnerA: 'Mira', partnerB: 'Kunal', subtitle: 'are celebrating the two of them', heading: 'A couple celebration', message: 'Five years since the first chai, and a new home with a balcony. That is reason enough for a party.', date: '2027-04-03', time: '17:30', city: 'Hyderabad, Telangana' },
    invite: { greeting: 'Hello, you lovely people', hosts: 'From our balcony to yours', request: 'come over for an evening with', message: 'You heard about the missed bus, the burnt dosa and the wrong film. Now come and see the photographs.', connector: '&' },
    events: [['Chai & Osmania biscuits', '17:30', '18:30', 'The kettle stays on. Find your photo on the string.', 'Come as you are'], ['The quiz about us', '18:45', '19:30', 'Ten questions, two teams, one very small trophy.'], ['Dinner & records', '19:45', '22:30', 'Biryani, mirchi ka salan and double ka meetha. You choose side A.']],
    venue: ['Mira & Kunal’s flat', 'Sainikpuri, Hyderabad, Telangana', 'Building with the pink bougainvillea'],
    info: [['camera', 'Bring a photo', 'One of you with us, from any year. We have spare clips.'], ['food', 'Food', 'Vegetarian biryani is made in its own pot.'], ['parking', 'Parking', 'Park along the main road. Our lane is narrow.'], ['etiquette', 'The cat', 'Biscuit is friendly but sleeps on every bag. Please close the door.']],
    rsvp: 'We have twelve chairs and many cushions. Tell us how many to put out.', deadline: '2027-03-27', closing: ['Come hang out with us', 'Bring a story, take home a photograph. We will leave the balcony lights on.', 'Mira & Kunal']
  }
});
Object.assign(config.demo, {
  couple: { show: true, title: 'The quiz about us', nameA: 'Mira', bioA: 'Reads the last page first.', workA: 'Radio producer', hobbiesA: 'Growing chillies nobody can eat', secretsA: 'Burnt the first dosa. And the ninth.', nameB: 'Kunal', bioB: 'Named the cat. Regrets nothing.', workB: 'Bridge engineer', hobbiesB: 'Fixing radios that were not broken', secretsB: 'Took the wrong bus for a month to sit next to someone' },
  gallery: { show: true, title: 'Our records', items: [{ photo: 'asset:photo-living', caption: 'Side A: the sofa years' }, { photo: 'asset:photo-kitchen', caption: 'Side B: kettle, live' }, { photo: 'asset:photo-balcony', caption: 'Bonus track: Biscuit' }] },
  faq: { title: 'You may ask', search: false, items: [{ category: '', q: 'Is this an engagement?', a: 'No. It is five years, one cat and a balcony. We think that is enough.' }, { category: '', q: 'I am allergic to cats.', a: 'Tell us. Biscuit will visit the neighbours for the evening.' }] },
  contacts: { show: true, title: 'Ring us', items: [{ name: 'Mira', role: 'Lost, or on the wrong floor', phone: '+91 98765 43210' }] }
});
config.assets = { 'photo-living': { alt: 'A teal sofa, a record player and a cat', w: 1000, h: 1000 }, 'photo-kitchen': { alt: 'A blue kettle and glasses of chai', w: 1000, h: 1000 }, 'photo-balcony': { alt: 'A tiled balcony with chairs, plants and a cat', w: 1000, h: 1000 } };
export default config;
