// The look this design had until 2026-12-30T10:06:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Client appreciation: a gift box from above. One touch undoes the copper ribbon, the lid slides away, flowers open and the name
// is on a letterpress card inside. Company, people and venue are invented. Art: scripts/art/d_client_appreciation.py. Demo date: Friday 3 December 2027.
export const config = design({
  id: 'client-appreciation-001', name: 'Tied in Copper', occasion: 'corporate', for: ['client-appreciation'], titleSuffix: 'Client appreciation invitation',
  words: { name: 'Evening or company name', sub: 'Company or line below the name', date: 'Evening date', time: 'Guests arrive at' },
  card: { opens: 'Tap to undo the ribbon', style: 'Luxury', palette: 'pastel',
    summary: 'A client appreciation invitation: one tap undoes a copper ribbon, the box opens on a letterpress card and flowers, then guests see the evening plan.',
    features: ['Gift-box and ribbon opening', 'Letterpress card with the name', 'Evening plan as tickets', 'Countdown to the evening', 'Venue with Google Maps', 'Guest RSVP with count'] },
  fonts: ['Gilda Display', 'Karla:wght@400;600;700'],
  palette: { mist: '#F0F4F7', blue: '#7F9BB1', slate: '#2F4A5F', copper: '#C27A4C', cotton: '#FBF7F1' },
  look: { foot: 'scene', cover: 'split', cards: 'ticket', count: 'line', info: 'chips', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'A small thank you', sayKick: 'You are invited to', prompt: 'Tap to undo the ribbon', label: 'Invitation: client appreciation evening',
    steps: [[0, 'untie'], [700, 'lift'], [1150, 'bloom']], nameAt: 1700, leaveAt: 5000 },
  music: { mood: 'elegant' },
  titles: { countdown: 'The table is laid in', events: 'The evening', venue: 'Where we meet', info: 'A few notes', rsvp: 'May we expect you?', closing: 'Thank you, truly' },
  demo: {
    cover: { partnerA: 'An Evening of Thanks', subtitle: 'from Marwaha & Sethi Interiors', heading: 'For our clients', message: 'You trusted us with your homes and offices. Let us cook you dinner for once, with no drawings on the table.', date: '2027-12-03', time: '19:00', city: 'Chandigarh' },
    invite: { greeting: 'Dear client, dear friend', hosts: 'Harleen Marwaha & Rohan Sethi', request: 'would be delighted to have you at', message: 'This is not a presentation. There is good food, live santoor, and a chance to meet the other people whose homes we love.' },
    events: [['Welcome drinks', '19:00', '19:45', 'Kahwa, fresh juices and small plates on the terrace.'], ['A few words', '19:45', '20:00', 'Ten minutes, we promise. Only to say thank you.'], ['Santoor & dinner', '20:00', '22:00', 'A long table, a slow dinner and a santoor player by the window.'], ['Your keepsake', '22:00', '22:30', 'A small gift made in our workshop. Please do not leave without it.']],
    venue: ['The Glass Courtyard', 'Sector 9, Chandigarh', 'Behind the rose garden lane'],
    info: [['dress', 'Dress', 'Smart and comfortable. Carry a shawl for the terrace.'], ['diet', 'Food', 'Vegetarian and non-vegetarian. Tell us about any allergy.'], ['parking', 'Parking', 'Valet at the gate from 6:45 PM.'], ['kids', 'Family', 'Your partner and children are welcome too.']],
    rsvp: 'Tell us how many are coming, so we can lay the table.', deadline: '2027-11-24', closing: ['Thank you, truly', 'Good work needs good clients. We have been lucky with ours.', 'Harleen, Rohan & the studio']
  }
});
export default config;
