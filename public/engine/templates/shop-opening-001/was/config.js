// The look this design had until 2026-12-30T11:23:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Shop Opening: a bazaar shop before its first morning. The guest pushes the rolling shutter up; it is heavy, then it goes by itself, and the lit shelves are behind it (own.js).
// Artwork: original NYOTLY drawings, in own.js. Demo date: Sunday 28 February 2027 (no muhurat is claimed; the family sets its own time).
export const config = design({
  id: 'shop-opening-001', name: 'Shutter Up', occasion: 'housewarming', for: ['shop-opening'], titleSuffix: 'Shop Opening invitation',
  words: { name: 'Shop name', sub: 'What you sell, in one line', date: 'Opening date', time: 'Opening time' },
  card: { opens: 'Push up the shutter', style: 'Traditional', palette: 'festive',
    summary: 'A shop opening invitation: a painted shutter on its first morning. Your guest pushes it up; it is heavy, it rattles, then it goes by itself and the shelves behind it are lit.',
    features: ['A shutter with real weight', 'Jars to open', 'Letter on the painter’s board', 'Days rung up on the till', 'A paper bag for every hour', 'Photos in sweet jars', 'A delivery cycle', 'Price tags for your notes', 'Bill no. 1 in the guest’s name', 'A door board to turn'] },
  fonts: ['Shrikhand', 'Hind:wght@400;600;700', 'Tiro Devanagari Hindi'], palette: ['#C62A1E', '#FFCF3A', '#14506B', '#7CC5AE'],
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T03:40:00Z',
  opening: { kickerHi: 'शुभ लाभ', kicker: 'A new shop in the bazaar', sayKick: 'Now open for you', prompt: 'Push the shutter up', label: 'Invitation: Shop Opening' },
  music: { mood: 'festive', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Opening day begins in', events: 'Opening day', venue: 'Find the shop', rsvp: 'Coming on opening day?' },
  demo: {
    cover: { partnerA: 'Bansal & Daughters', subtitle: 'Spices, dry fruit and good tea', heading: 'Shop Opening', message: 'Thirty years behind other people’s counters, and now one of our own. Come and be among our first customers.', date: '2027-02-28', time: '10:30', city: 'Jaipur, Rajasthan' },
    invite: { blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family, neighbours and customers', hosts: 'Mahesh Bansal with Kavya & Charu', request: 'invite you to the opening of our shop', message: 'We begin with a small puja and break the coconut. Then the first bill of the day is written in our new account book.' },
    events: [['Puja & coconut', '10:30', '11:15', 'A short puja with family and the neighbouring shopkeepers.'], ['Shutter up, first sale', '11:15', '12:00', 'The first bill goes to our oldest neighbour, Shanti ji.'], ['Open to everyone', '12:00', '20:00', 'Taste the roasted almonds, the masala chai and the fresh garam masala.']],
    venue: ['Bansal & Daughters', 'Shop 14, near Chandpole Bazar, Jaipur, Rajasthan', 'Yellow board, opposite the bangle shop'],
    info: [['gift', 'Sweets for all', 'A box of besan laddoos with every visit on opening day.'], ['parking', 'Parking', 'Use the public parking and walk three minutes.'], ['clock', 'Daily hours', '10 AM to 8:30 PM. Closed on Tuesday.'], ['contact', 'Home delivery', 'Ask at the counter for our phone order list.']],
    rsvp: 'A quick yes helps us order enough laddoos.', deadline: '2027-02-25', closing: ['The kettle is on', 'Your good wishes are our best opening. Please come, even if only for chai.', 'The Bansal family']
  }
});
config.demo.gallery = { show: true, title: 'The people behind the counter', items: [{ photo: 'asset:mahesh', caption: 'Mahesh and Sunita, day one' }, { photo: 'asset:kavya', caption: 'Kavya, who does the sums' }] };
config.assets = {
  mahesh: { src: '/assets/nyotly-birthday/05-couples/couple-fifties-green-saree-d.webp', alt: 'A sample photograph of two people laughing' },
  kavya: { src: '/assets/nyotly-birthday/04-adults/woman-gold-saree-laughing-a.webp', alt: 'A sample photograph of a woman laughing' }
};
export default config;
