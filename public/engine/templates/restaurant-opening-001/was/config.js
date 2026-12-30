// The look this design had until 2026-12-30T10:01:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Restaurant Opening: first night, hot tandoor. The guest takes the raw naan up on its cushion and slaps it on the clay wall; it puffs, and the kitchen is open (own.js).
// The food is vegetarian so any restaurant can use the pictures. Artwork: original NYOTLY drawings, in own.js. Demo date: Friday 9 April 2027.
export const config = design({
  id: 'restaurant-opening-001', name: 'Ring for Service', occasion: 'housewarming', for: ['restaurant-opening'], titleSuffix: 'Restaurant Opening invitation',
  words: { name: 'Restaurant or café name', sub: 'Line below the name', date: 'Opening date', time: 'First seating' },
  card: { opens: 'Slap the naan on the tandoor', style: 'Playful', palette: 'festive',
    summary: 'A restaurant opening invitation: first night, hot tandoor. Your guest takes the raw naan up and slaps it on the clay wall; it blisters and puffs, and the kitchen is open.',
    features: ['A naan to slap on the tandoor', 'A pan to toss', 'Letter printed by the order machine', 'Days counted in cooker whistles', 'A lid to lift for every sitting', 'Photos under fridge magnets', 'A delivery scooter in the lanes', 'A spice box for your notes', 'A reserved card with the guest’s name', 'Filter coffee to pour'] },
  fonts: ['Yeseva One', 'Karla:wght@400;600;700'], palette: ['#D9412B', '#7A8436', '#FFF3DC', '#343C1A'],
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T03:40:00Z',
  opening: { kicker: 'The kitchen is ready', sayKick: 'First orders at', prompt: 'Slap it on the hot wall', label: 'Invitation: Restaurant Opening' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'First plate goes out in', events: 'Seatings', venue: 'Your way to the table', info: 'Notes for the kitchen', rsvp: 'Shall we lay a place for you?' },
  demo: {
    cover: { partnerA: 'Laal Tamatar', subtitle: 'A tandoor kitchen & café', heading: 'Restaurant Opening', message: 'Eleven months of recipes, four kinds of dal and one stubborn tandoor. Come and eat with us on the first night.', date: '2027-04-09', time: '19:00', city: 'Indiranagar, Bengaluru' },
    invite: { blessing: '', greeting: 'Dear friends who like to eat', hosts: 'Chef Meenakshi Rao & Zubin Daruwalla', request: 'invite you to the opening night of our restaurant', message: 'Try the smoked tomato shorba, the paneer from our own dairy counter and a naan straight off the clay wall.' },
    events: [['First seating', '19:00', '20:30', 'Tasting menu of seven small plates. Families are welcome early.'], ['Kitchen open house', '20:30', '21:00', 'Step behind the pass, meet the cooks and slap a naan with a cook beside you.'], ['Second seating', '21:00', '22:30', 'The same menu, with filter coffee kulfi to end.']],
    venue: ['Laal Tamatar', '12th Main, Indiranagar, Bengaluru', 'Olive-green front, tomato-red door'],
    info: [['diet', 'Food requests', 'Tell us about allergies, Jain or vegan meals in your reply.'], ['clock', 'Your table', 'We hold it for 15 minutes.'], ['parking', 'Parking', 'Valet until 11 PM, or two minutes from the metro.'], ['kids', 'Children', 'High chairs and a plain dal, always.']],
    rsvp: 'We have forty places at each seating. Please tell us which one you prefer.', deadline: '2027-04-05', closing: ['Come hungry', 'After opening night we serve lunch and dinner every day except Monday.', 'The Laal Tamatar kitchen']
  }
});
config.demo.gallery = { show: true, title: 'On the fridge door', items: [{ photo: 'asset:meena', caption: 'Meenakshi, waiting for the dal' }, { photo: 'asset:zubin', caption: 'Zubin, who burnt the first forty' }] };
config.assets = {
  meena: { src: '/assets/nyotly-birthday/04-adults/woman-pink-offshoulder-b.webp', alt: 'A sample photograph of a woman smiling' },
  zubin: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
