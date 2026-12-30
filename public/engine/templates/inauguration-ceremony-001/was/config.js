// The look this design had until 2026-12-30T08:25:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Inauguration ceremony: a five-wick brass samai on marble steps. The guest holds, the wicks light one by one,
// the maroon ribbon falls and the doors open. Civic and institutional, no deity shown.
// The institution, chief guest and venue are invented. Art: scripts/art/d_inauguration_ceremony.py. Demo date: Monday 15 November 2027.
export const config = design({
  id: 'inauguration-ceremony-001', name: 'Five Wicks', occasion: 'corporate', for: ['inauguration-ceremony'], titleSuffix: 'Inauguration ceremony invitation',
  words: { name: 'Institution or building name', sub: 'Line below (e.g. what is opening)', date: 'Inauguration date', time: 'Lamp lighting time' },
  card: { opens: 'Hold to light five wicks', style: 'Luxury', palette: 'light',
    summary: 'An inauguration invitation: guests hold to light the five wicks of a brass lamp, the ribbon falls, the doors open and the ceremony plan follows.',
    features: ['Five-wick lamp opening', 'Order of the ceremony', 'Countdown to the lamp lighting', 'Seating and protocol notes', 'Venue with Google Maps', 'Guest RSVP'] },
  fonts: ['Cinzel:wght@500;600', 'Alegreya Sans:wght@400;500;700'],
  palette: { marble: '#FBF9F7', maroon: '#7A1730', brass: '#C08A2A', vein: '#CFC7C0', ink: '#2E1218' },
  coverWide: 'wide.svg',
  look: { foot: 'wide', cover: 'full', cards: 'list', count: 'round', info: 'grid' },
  live: 'wide', acts: { leave: [200, 450, 3], rsvp: { cam: [200, 500, 370], ar: 1.05 } },
  opening: { act: 'hold', holdMs: 2000, kicker: 'Before the doors open', sayKick: 'Inauguration of', prompt: 'Hold to light the lamp', label: 'Invitation: inauguration ceremony',
    steps: [[250, 'fall'], [850, 'open']], nameAt: 1500, leaveAt: 5000 },
  music: { mood: 'elegant' },
  titles: { countdown: 'The lamp is lit in', events: 'Order of the ceremony', venue: 'The new building', info: 'For our guests', rsvp: 'Will you honour us?', closing: 'With our regards' },
  demo: {
    cover: { partnerA: 'Shantivan Library', subtitle: 'The new reading hall opens its doors', heading: 'Inauguration ceremony', message: 'Forty thousand books, a children’s room and a quiet garden. Please be with us when the lamp is lit.', date: '2027-11-15', time: '10:30', city: 'Mysuru, Karnataka' },
    invite: { greeting: 'Respected Sir / Madam', hosts: 'The Trustees, Shantivan Library Trust (demo)', request: 'request the honour of your presence at the inauguration of', message: 'Prof. Sharada Hegde, who gave the library its first thousand books, has kindly agreed to light the lamp.' },
    events: [['Arrival & welcome', '10:00', '10:30', 'Coffee in the garden. Please be seated by 10:25.'], ['Lighting of the lamp', '10:30', '10:45', 'Prof. Sharada Hegde lights the lamp and opens the reading hall.'], ['Short addresses', '10:45', '11:30', 'The chief guest, the architect and two young readers.'], ['Walk through & lunch', '11:30', '13:30', 'Librarians will show you around. Lunch is served on the lawn.']],
    venue: ['Shantivan Library (demo)', 'Saraswathipuram, Mysuru, Karnataka', 'Main steps, east side (demo)'],
    info: [['clock', 'Seating', 'Kindly take your seat five minutes before the lamp is lit.'], ['accessible', 'Access', 'A ramp and wheelchairs are at the north door.'], ['parking', 'Parking', 'Guest parking is on the school ground next door.'], ['gift', 'No bouquets', 'A book for the children’s room would make us happier.']],
    rsvp: 'Please tell us if you can come, so we may reserve your seat.', deadline: '2027-11-08', closing: ['With our regards', 'Your presence will mean a great deal to everyone who built this place.', 'The Trustees']
  }
});
export default config;
