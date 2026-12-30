// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Product launch: a black box on a round platform shows one slit of light. The guest pulls the lid up, the beam comes out, the box
// opens and an abstract polished orb stands on a pedestal (it is nobody's product; the launch itself keeps its secret).
// Art: scripts/art/d_product_launch.py. Company, product and venue are invented. Demo date: Wednesday 12 May 2027.
export const config = design({
  id: 'product-launch-001', name: 'First Light', occasion: 'corporate', for: ['product-launch'], titleSuffix: 'Product launch invitation',
  words: { name: 'Event, product or company name', sub: 'Line below the name', date: 'Launch date', time: 'Doors open at' },
  card: { opens: 'Pull the lid off the box', style: 'Modern', palette: 'dark',
    summary: 'A product launch invitation: guests lift the lid of a black box, light pours out and a pedestal appears. The unveiling time and reply form follow.',
    features: ['Pull-to-unbox opening', 'Large day countdown', 'Unveiling and demo schedule', 'Press and photography notes', 'Venue with Google Maps', 'Guest and press RSVP'] },
  fonts: ['Unbounded:wght@400;600;700', 'Hanken Grotesk:wght@400;600;700'],
  palette: { black: '#0A0A0B', graphite: '#17191C', steel: '#5A6068', white: '#F5F7F0', neon: '#C8FF2E' },
  look: { foot: 'scene', cover: 'poster', cards: 'ticket', count: 'big', info: 'list', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 190, dir: -1 }, kicker: 'Something new is inside', sayKick: 'You are invited to meet', prompt: 'Pull the lid up', label: 'Invitation: product launch',
    steps: [[60, 'away'], [350, 'open'], [900, 'lit']], nameAt: 1500 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Doors open in', events: 'The evening', venue: 'Where it happens', info: 'Good to know', rsvp: 'Save your place', closing: 'Come and see it first' },
  demo: {
    cover: { partnerA: 'Ujvaren One', subtitle: 'The first public look', heading: 'Product launch', message: 'We have worked on it for three years. On 12 May you can hold it in your hands.', date: '2027-05-12', time: '18:30', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'Hello', hosts: 'Ujvaren Labs (demo)', request: 'invites you to the launch of its first product', message: 'The unveiling is at 7:15 PM sharp. After that the demo tables open and the people who built it will answer your questions.' },
    events: [['Doors & welcome', '18:30', '19:10', 'Collect your pass and find a seat.'], ['The unveiling', '19:15', '19:50', 'Kavitha Hegde and the design team on stage.'], ['Hands-on demos', '20:00', '21:30', 'Six tables, ten minutes each. Snacks and coffee all evening.']],
    venue: ['The Old Press Hall (demo)', 'Indiranagar, Bengaluru, Karnataka', 'Lift to the second floor (demo)'],
    info: [['camera', 'Photography', 'Please wait for the unveiling. After that, shoot freely.'], ['contact', 'Press', 'A press kit and a quiet room for interviews are ready.'], ['transport', 'Getting here', 'The metro is a ten-minute walk. Parking is limited.']],
    rsvp: 'Seats are limited to 180. Please reply for each guest.', deadline: '2027-05-05', closing: ['Come and see it first', 'Until then, we are saying nothing more.', 'The team at Ujvaren']
  }
});
export default config;
