// The look this design had until 2026-12-30T08:25:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Business Dinner: a brass lamp on a linen-covered table in a bottle-green dining room. One touch lights the room and the
// standing napkin opens, fold by fold, into the menu; the evening is announced on the linen itself.
// Art: scripts/art/d_business_dinner.py. No fixed date in the year; the demo uses Thursday, 18 November 2027.
export const config = design({
  id: 'business-dinner-001', name: 'The Linen Menu', occasion: 'corporate', for: ['business-dinner'], titleSuffix: 'Business dinner invitation',
  words: { name: 'Event or company name', sub: 'Line below (e.g. host company)', date: 'Dinner date', time: 'Arrival time' },
  card: { opens: 'Touch the napkin, it unfolds', style: 'Luxury', palette: 'dark',
    summary: 'A business dinner invitation: the table lamp comes on, the folded napkin opens panel by panel, and your evening is announced on the linen menu.',
    features: ['Unfolding napkin opening', 'Original dining room artwork', 'Evening programme set like a menu', 'Dress, dining and parking notes', 'Countdown to the evening', 'Venue with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Gloock', 'Figtree:wght@400;600;700'],
  palette: { bottle: '#123D2E', ivory: '#F7F2E4', brass: '#C99A45', linen: '#FFFDF5', ink: '#13281F' },
  look: { foot: 'scene', cover: 'poster', cards: 'list', count: 'line', info: 'list' },
  live: true, acts: { leave: [200, 480, 2.4], rsvp: { cam: [200, 520, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Your table is ready', sayKick: 'You are invited to', prompt: 'Touch the napkin', label: 'Invitation: business dinner',
    steps: [[100, 'u0'], [520, 'u1'], [940, 'u2'], [1300, 'far']], nameAt: 1650, leaveAt: 5000 },
  music: { mood: 'elegant' },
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
export default config;
