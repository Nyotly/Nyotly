// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Ring ceremony: a modern city evening. The guest presses and holds; the velvet box opens, the ring rises and turns to face them
// while the stone's facets catch the light one group after another. Behind it the Bandra-Worli Sea Link, Mumbai.
// Art: scripts/art/d_ring_ceremony.py. Demo date: Saturday 4 December 2027 (a weekend; no ritual date claimed).
export const config = design({
  id: 'ring-ceremony-001', name: 'Solitaire', occasion: 'engagement', for: ['ring-ceremony'], titleSuffix: 'Ring ceremony invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Ring ceremony date', time: 'Arrival time' },
  card: { opens: 'Hold to open the box', style: 'Minimal', palette: 'dark',
    summary: 'A modern ring ceremony invitation: guests hold to open a velvet box, the ring turns to face them and its facets catch the light above the city at night.',
    features: ['Press-and-hold opening', 'Solitaire drawn facet by facet', 'Mumbai skyline at night', 'Evening schedule with dress code', 'Countdown to the evening', 'Venue with Google Maps', 'Guest RSVP and music'] },
  fonts: ['Italiana', 'Jost:wght@400;500;600;700'],
  palette: { charcoal: '#111113', champagne: '#E6CDA6', ice: '#DDEBF1', velvet: '#2A282C', ivory: '#F6F0E6' },
  look: { foot: 'wide', cover: 'full', cards: 'list', count: 'big', info: 'list', head: 'left' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 400, 2.6], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 2300, kicker: 'Something small, for a long time', sayKick: 'With love', prompt: 'Press and hold the box', label: 'Invitation: a ring ceremony',
    steps: [[80, 'shine'], [500, 'tw']], nameAt: 1000, leaveAt: 4800 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Soon', events: 'The evening', venue: 'The terrace', info: 'Details', rsvp: 'Can you make it?' },
  demo: {
    cover: { partnerA: 'Anaya', partnerB: 'Neel', subtitle: 'are exchanging rings', heading: 'An evening above the city', message: 'Twenty floors up, two rings, and the people we love most.', date: '2027-12-04', time: '19:30', city: 'Worli, Mumbai' },
    invite: { greeting: 'Dear friends and family', hosts: 'Anaya, Neel and their parents (demo)', request: 'would love you to be there for the ring ceremony of', message: 'We are keeping it short and close. One ceremony, one long dinner, and the sea below us.', connector: '&' },
    events: [['Arrivals', '19:30', '20:15', 'Fresh lime, cold brew and small plates on the terrace.', 'Black, ivory or metallics'], ['The rings', '20:30', '21:00', 'We will dim the lights for this. Please keep your phones away for ten minutes.'], ['Dinner and jazz', '21:00', '23:30', 'A sit-down dinner with a live trio.']],
    venue: ['The Twentieth (demo)', 'Worli Sea Face, Mumbai, Maharashtra', 'Lift lobby B (demo)'],
    info: [['dress', 'Dress', 'Evening wear. The terrace can be breezy, so carry a wrap.'], ['camera', 'Photos', 'Our photographer will share every picture by Monday.'], ['parking', 'Arrival', 'Valet at the main porch from 7 PM.'], ['diet', 'Dinner', 'Vegetarian, Jain and vegan menus on request.']],
    rsvp: 'Seats are limited on the terrace. Please tell us who is coming.', deadline: '2027-11-22', closing: ['See you at the top', 'Thank you for making time for us. It means a great deal.', 'Anaya & Neel']
  }
});
export default config;
