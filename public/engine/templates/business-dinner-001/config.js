import { design } from '../../kit.js';
// Business dinner: a silver dome on a linen table. The guest lifts it; there is steam, candlelight and a folded card, and the evening has a name (own.js). Firm, hosts and staff are invented.
// Artwork: lit dome, waiter, filter coffee and chocolates made by scripts/art/lit/baal.py. No fixed date in the year; the demo uses Thursday, 18 November 2027.
export const config = design({
  id: 'business-dinner-001', name: 'The Linen Menu', occasion: 'corporate', for: ['business-dinner'], titleSuffix: 'Business dinner invitation',
  words: { name: 'Event or company name', sub: 'Line below (e.g. host company)', date: 'Dinner date', time: 'Arrival time' },
  card: { opens: 'Lift the silver dome', style: 'Luxury', palette: 'dark',
    summary: 'A business dinner invitation: a silver dome on ivory linen, two candles lit. Your guest lifts it by the brass knob, there is steam and a folded card, and the evening is announced.',
    features: ['A silver dome to lift', 'A waiter with four courses', 'Your words in a leather menu', 'Days on a charger plate', 'Glasses, a spoon on crystal, dinner and coffee', 'Portraits in napkin pockets', 'The waiter on his way to the room', 'Folded napkins for your notes', 'A place card with the guest’s name', 'A box of chocolates'] },
  fonts: ['Gloock', 'Figtree:wght@400;600;700'],
  palette: { bottle: '#123D2E', ivory: '#F7F2E4', brass: '#C99A45', linen: '#FFFDF5', ink: '#13281F' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Your table is ready', sayKick: 'You are invited to', prompt: 'Lift the dome', label: 'Invitation: business dinner' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The evening begins in', events: 'The evening', venue: 'The table', info: 'For your comfort', rsvp: 'May we set a place for you?', closing: 'We look forward to the evening' },
  demo: {
    cover: { partnerA: 'The Partners’ Dinner', subtitle: 'hosted by Kaveri Arc Advisory (demo)', heading: 'An evening at one table', message: 'Good food, a short welcome and time to talk properly. No slides, no stage.', date: '2027-11-18', time: '19:00', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'Dear colleague', hosts: 'Radhika Menon and Farhan Siddiqui, for Kaveri Arc Advisory (demo)', request: 'request the pleasure of your company at', message: 'We are bringing together thirty people we have worked with this year. Come as you are after work, and stay as long as you like.' },
    events: [['Arrival and welcome drinks', '19:00', '19:45', 'Tender coconut coolers, kokum spritz and small plates by the garden doors.', 'Smart office wear'], ['A short welcome', '19:45', '20:00', 'Radhika says a few words of thanks. Ten minutes, we promise.'], ['Dinner', '20:00', '21:45', 'Four courses from the Karnataka coast and the hills, served at the table.'], ['Coffee and conversation', '21:45', '22:30', 'Filter coffee and chocolates from Coorg in the library.']],
    venue: ['The Fern Room, Residency House (demo)', 'Richmond Town, Bengaluru, Karnataka', 'First floor, above the courtyard (demo)'],
    info: [['diet', 'Your plate', 'Tell us if you eat vegetarian, Jain, vegan or halal, and about any allergy.'], ['etiquette', 'Seating', 'Places are named. Please reply so that yours is ready.'], ['parking', 'Parking', 'Valet at the main porch from 6:45 PM.'], ['contact', 'On the evening', 'Ask for Nandini at the front desk.']],
    rsvp: 'Please reply with your food preference so that the kitchen can plan your courses.', deadline: '2027-11-11', closing: ['We look forward to the evening', 'Thank you for a year of good work together.', 'Kaveri Arc Advisory']
  }
});
config.demo.gallery = { show: true, title: 'Your hosts', items: [{ photo: 'asset:radhika', caption: 'Radhika Menon, says a few words' }, { photo: 'asset:farhan', caption: 'Farhan Siddiqui, chose the menu' }] };
config.assets = {
  radhika: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
  farhan: { src: '/assets/nyotly-birthday/04-adults/man-navy-suit-a.webp', alt: 'A sample photograph of a man in a suit' }
};
export default config;
