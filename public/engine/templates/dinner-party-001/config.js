import { design } from '../../kit.js';
// Dinner party: a dark room and a box of matches. The guest draws one match along the strip, it flares, and the first candle is lit (own.js). Artwork: lit pieces made by
// scripts/art/lit/dinner.py. Demo date: Friday 23 April 2027 (free choice).
export const config = design({
  id: 'dinner-party-001', name: 'Five Candles', occasion: 'parties', for: ['dinner-party'], titleSuffix: 'Dinner party invitation', single: true,
  words: { name: 'Dinner name or host', sub: 'Line below the name', date: 'Dinner date', time: 'Come at' },
  card: { opens: 'Strike one match', style: 'Modern', palette: 'dark',
    summary: 'A dinner party invitation: a dark room and a box of matches. Your guest strikes one along the strip, it flares, the first candle is lit and the room turns warm.',
    features: ['A match to strike', 'Five odd candles to light', 'Letter held to the fridge by fruit', 'Days on a kitchen scale', 'A silver cover to lift for every course', 'Photos in crooked frames', 'A scooter up to the tower', 'A spice box for your notes', 'A table plan with one empty chair', 'The last of the pudding'] },
  fonts: ['Gloock', 'Figtree:wght@400;500;600;700'],
  palette: { midnight: '#0F332D', apricot: '#F6A86F', butter: '#F3CF70', raspberry: '#B93A4E', linen: '#FFF3E0' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Who has the matches?', sayKick: 'Come and sit down at', prompt: 'Strike it along the strip', label: 'Invitation: a dinner party' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'We sit down in', events: 'Tonight’s menu', venue: 'Which bell to ring', info: 'From the kitchen', rsvp: 'Shall we lay your place?' },
  demo: {
    cover: { partnerA: 'Supper at 9B', subtitle: 'one long table, ten friends', heading: 'Anju & Thomas are cooking', message: 'The stew goes on at noon. The good plates are out and we borrowed two chairs from next door.', date: '2027-04-23', time: '19:30', city: 'Panampilly Nagar, Kochi' },
    invite: { greeting: 'Dear friend', hosts: 'Anju & Thomas Kurian (demo)', request: 'would love to have you at the table for', message: 'No occasion this time. We only want everyone in one room, eating slowly and arguing about pudding.' },
    events: [['Something to nibble', '19:30', '20:15', 'Banana blossom cutlets, beetroot pachadi on toast, lime and ginger coolers.'], ['The big pot', '20:15', '21:45', 'Appam with meen moilee or vegetable stew, mushroom ularthiyathu, a green mango salad.'], ['Pudding, then coffee', '21:45', '23:00', 'Tender coconut pudding, roast apricots and strong black coffee.']],
    venue: ['Flat 9B, Backwater Court (demo)', 'Panampilly Nagar, Kochi, Kerala', 'Tower 2, ninth floor (demo)'],
    info: [['diet', 'What do you not eat?', 'Vegan, Jain, nuts, shellfish: write it in your reply.'], ['clock', 'We eat at 8:15', 'Appam does not like to wait.'], ['gift', 'Bring nothing', 'Or one candle, the odder the better.'], ['parking', 'Parking', 'Visitor bays 14 and 15, basement one.']],
    rsvp: 'There are ten chairs, so a clear yes or no really helps.', deadline: '2027-04-18', closing: ['Come hungry', 'Ring the bell twice. If nobody answers, we are frying something.', 'Anju & Thomas']
  }
});
config.demo.gallery = { show: true, title: 'Above the sideboard', items: [{ photo: 'asset:anju', caption: 'Anju, before the frying' }, { photo: 'asset:thomas', caption: 'Thomas, who borrowed the chairs' }] };
config.assets = {
  anju: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman in a saree' },
  thomas: { src: '/assets/nyotly-birthday/04-adults/man-maroon-suit-b.webp', alt: 'A sample photograph of a man in a suit' }
};
export default config;
