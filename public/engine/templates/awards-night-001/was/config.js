// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Awards Night: the winner's envelope waits on a plinth above the red carpet. The guest draws the card out, the searchlights
// swing open, cameras flash, and the evening's name is what the card says.
// Art: scripts/art/d_awards_night.py (the statuette is our own shape). No fixed date; the demo uses Saturday, 11 December 2027.
export const config = design({
  id: 'awards-night-001', name: 'And the Card Says', occasion: 'corporate', for: ['awards-night'], titleSuffix: 'Awards night invitation',
  words: { name: 'Event or company name', sub: 'Line below (e.g. presented by)', date: 'Awards date', time: 'Red carpet opens at' },
  card: { opens: 'Pull the card from the envelope', style: 'Luxury', palette: 'dark',
    summary: 'An awards night invitation: draw the card out of the gold envelope, the searchlights swing open and the name of your evening is on the card.',
    features: ['Pull-the-card opening', 'Original red carpet artwork', 'Ticket-style programme', 'Countdown to the red carpet', 'Dress code and seating notes', 'Venue with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Bodoni Moda:opsz,wght@6..96,600;6..96,700', 'Jost:wght@400;500;600;700'],
  palette: { black: '#14070B', crimson: '#B3122E', gold: '#E2B04A', champagne: '#FFF0BE', card: '#FFFDF4' },
  look: { foot: 'wide', cover: 'full', cards: 'ticket', count: 'strip', info: 'grid' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 500, 2.2], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 160, dir: -1 }, kicker: 'The envelope, please', sayKick: 'You are invited to', prompt: 'Pull the card up', label: 'Invitation: awards night',
    steps: [[150, 'lights'], [650, 'flash']], nameAt: 900, leaveAt: 4700, bits: { n: 26, cls: 'aw-dust' } },
  music: { mood: 'elegant' },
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
export default config;
