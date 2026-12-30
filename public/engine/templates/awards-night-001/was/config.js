// The look this design had until 2026-12-30T11:38:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Awards night: a velvet rope between the guest and the evening. They unhook it, the carpet unrolls and the flashbulbs go (own.js). Company and people are invented.
// Artwork: lit lantern award, chandelier, musicians and spotlight from scripts/art/lit. No fixed day; sample date Saturday, 11 December 2027.
export const config = design({
  id: 'awards-night-001', name: 'And the Card Says', occasion: 'corporate', for: ['awards-night'], titleSuffix: 'Awards night invitation',
  words: { name: 'Event or company name', sub: 'Line below (e.g. presented by)', date: 'Awards date', time: 'Red carpet opens at' },
  card: { opens: 'Unhook the velvet rope', style: 'Luxury', palette: 'dark',
    summary: 'An awards night invitation: a velvet rope between your guest and the evening. They unhook it, the red carpet unrolls, and forty flashbulbs go off at once.',
    features: ['A velvet rope to unhook', 'Photographers on both sides', 'Your words in the golden envelope', 'Days found by searchlight', 'A gold shoe, a sealed envelope and dinner under the chandelier', 'Photos as magazine covers', 'A long black car to the garden side', 'Bow ties to straighten for your notes', 'The guest’s star on a dressing room door', 'A speech the band wants to end'] },
  fonts: ['Bodoni Moda:opsz,wght@6..96,600;6..96,700', 'Jost:wght@400;500;600;700'],
  palette: { black: '#14070B', crimson: '#B3122E', gold: '#E2B04A', champagne: '#FFF0BE', card: '#FFFDF4' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T09:44:00Z',
  opening: { kicker: 'For guests of the evening', sayKick: 'You are invited to', prompt: 'Unhook the rope', label: 'Invitation: awards night' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The red carpet opens in', events: 'Running order', venue: 'The hall', info: 'Before the evening', rsvp: 'Shall we save your seat?', closing: 'See you on the carpet' },
  demo: {
    cover: { partnerA: 'The Lantern Awards', subtitle: 'by Northwell Foods', heading: 'And the evening goes to', message: 'One night for the people whose work made the year. Dress up, sit close to the stage and cheer loudly.', date: '2027-12-11', time: '18:00', city: 'Mumbai, Maharashtra' },
    invite: { greeting: 'Dear nominees, colleagues and guests', hosts: 'The Board of Northwell Foods', request: 'requests your company at', message: 'Fourteen awards will be given, all of them voted for by our own teams. The names stay sealed until the night.' },
    events: [['Red carpet', '18:00', '19:00', 'Photographs, sparkling grape juice and time to find your friends.', 'Black tie or festive Indian'], ['The awards', '19:00', '20:45', 'Fourteen envelopes, one live band and very short speeches.'], ['Gala dinner', '20:45', '22:30', 'Sit-down dinner with the winners. Dancing after dessert.']],
    venue: ['The Marigold Ballroom', 'Lower Parel, Mumbai, Maharashtra', 'Entrance from the garden side'],
    info: [['clock', 'Doors', 'Please be seated by 6:50 PM. The hall doors close for the opening act.'], ['camera', 'Photographs', 'Your red carpet picture is sent to you the next day.'], ['food', 'Dinner', 'Vegetarian, Jain and non-vegetarian menus.'], ['parking', 'Arrivals', 'Valet at the porch from 5:30 PM.']],
    rsvp: 'Please reply by the date below so that your name is on a seat.', deadline: '2027-12-01', closing: ['See you on the carpet', 'Whatever the cards say, thank you for the year you gave us.', 'Northwell Foods']
  }
});
config.demo.gallery = { show: true, title: 'On the cover', items: [{ photo: 'asset:anaya', caption: 'She wore gold. So did the envelope' }, { photo: 'asset:rehan', caption: 'He says he has no speech. He has four' }] };
config.assets = {
  anaya: { src: '/assets/nyotly-birthday/04-adults/woman-gold-lace-b.webp', alt: 'A sample photograph of a woman in gold lace' },
  rehan: { src: '/assets/nyotly-birthday/04-adults/man-navy-waistcoat-d.webp', alt: 'A sample photograph of a man in a navy waistcoat' }
};
export default config;
