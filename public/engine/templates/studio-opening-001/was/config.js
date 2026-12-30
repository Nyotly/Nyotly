// The look this design had until 2026-12-30T11:23:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Studio opening: clay on a turning wheel. The guest draws it upwards and it rises under the finger; outwards and the belly widens (own.js). Whatever shape they leave is glazed in indigo
// and filled with dried flowers. Artwork: original NYOTLY drawings, in own.js. Demo date: Sunday 7 February 2027 (any date works).
export const config = design({
  id: 'studio-opening-001', name: 'On the Wheel', occasion: 'housewarming', for: ['studio-opening'], titleSuffix: 'Studio opening invitation',
  words: { name: 'Studio name', sub: 'What you teach or make', date: 'Opening date', time: 'Doors open at' },
  card: { opens: 'Raise the clay', style: 'Modern', palette: 'pastel',
    summary: 'A studio opening invitation: clay on a turning wheel. Your guest draws it upwards and it rises under the finger, wide or narrow as they like, then it is glazed and filled.',
    features: ['Clay that takes the guest’s shape', 'Rings to paint on the pot', 'Letter pressed in a clay slab', 'Days behind the kiln door', 'An apron for every hour', 'Photos that develop in the dark', 'A clay snail on its way', 'Tiles to dip in glaze', 'A cup with the guest’s name', 'A shelf of first attempts'] },
  fonts: ['Young Serif', 'Karla:wght@400;600;700'],
  palette: { indigo: '#2B3578', clay: '#D98258', terracotta: '#9A4526', mist: '#EEF0F9', sand: '#F6E3D6' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T03:40:00Z',
  opening: { kicker: 'A new studio is taking shape', sayKick: 'Come to the opening of', prompt: 'Draw the clay upwards', label: 'Invitation to a studio opening' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The kiln is lit in', events: 'Open day', venue: 'Find the studio', info: 'Come as you are', rsvp: 'Shall we keep you a stool?' },
  demo: {
    cover: { partnerA: 'Ghadulo Studio', subtitle: 'Pottery, dance, yoga and photography', heading: 'Studio opening', message: 'One bright room, four things to learn. Come and try the wheel, the floor and the darkroom door.', date: '2027-02-07', time: '10:00', city: 'Ahmedabad, Gujarat' },
    invite: { blessing: '', greeting: 'Dear friends & neighbours', hosts: 'Hetal Vyas & Nirav Dholakia', request: 'invite you to the first day of their new studio', message: 'Everything is free to try on opening day. Children are welcome at the clay table with a grown-up beside them.' },
    events: [['Doors & chai', '10:00', '11:00', 'We untie the ribbon, pour the chai and show you around.'], ['Try the wheel', '11:00', '13:00', 'Ten minutes each with Hetal. We fire your bowl and you collect it later.', 'Clothes that can meet clay'], ['Dance & slow yoga', '16:00', '18:00', 'A short Kathak demonstration, then half an hour of gentle stretching for everyone.']],
    venue: ['Ghadulo Studio', 'Navrangpura, Ahmedabad, Gujarat', 'Blue door, top floor'],
    info: [['dress', 'Wear', 'Easy cotton. Aprons are on the hook.'], ['kids', 'Children', 'The low clay table is for them.'], ['parking', 'Parking', 'Two-wheelers inside, cars on the lane.'], ['gift', 'No gifts', 'Bring a friend who likes making things.']],
    rsvp: 'Tell us how many of you are coming so that we can wedge enough clay.', deadline: '2027-02-03', closing: ['Come and make something', 'The first pots will be wobbly. We like them that way.', 'Hetal & Nirav']
  }
});
config.demo.gallery = { show: true, title: 'Developed this morning', items: [{ photo: 'asset:hetal', caption: 'Hetal, before the clay' }, { photo: 'asset:nirav', caption: 'Nirav, who holds the light' }] };
config.assets = {
  hetal: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
  nirav: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man with folded arms' }
};
export default config;
