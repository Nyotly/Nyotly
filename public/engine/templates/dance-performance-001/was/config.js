// The look this design had until 2026-12-30T07:47:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Dance performance: a dancer drawn with one ribbon. As the guest pulls, the line runs in from the wings, becomes her leg, back and arm,
// leaves her hand as silk, circles the stage and returns as the raised leg. A stage for contemporary, classical or folk dance.
// Art: scripts/art/d_dance_performance.py. No fixed date in the year. Demo: Saturday, 21 August 2027, Kolkata. Company, artists and hall are invented.
// "Dhaaga" is Hindi/Urdu for thread.
export const config = design({
  id: 'dance-performance-001', name: 'One Ribbon', occasion: 'entertainment', for: ['dance-performance'], titleSuffix: 'Dance Performance invitation',
  words: { name: 'Dancer’s or show’s name', sub: 'Line below (e.g. the form, the dancer or guru)', date: 'Performance date', time: 'Curtain at' },
  card: { opens: 'Pull a ribbon into a dancer', style: 'Luxury', palette: 'royal',
    summary: 'A dance performance invitation: guests pull a silk ribbon across a crimson stage, and the single line draws a dancer, circles her and lights the floor.',
    features: ['One-line dancer opening', 'Original ribbon artwork', 'Repertoire in order, with timings', 'Dancer, guru and musicians named', 'Countdown to the curtain', 'Venue with Google Maps', 'Seat count by RSVP', 'Your own music'] },
  fonts: ['Gloock', 'Albert Sans:wght@400;500;600;700'],
  palette: { crimson: '#C3142F', wine: '#8F0F22', black: '#120609', cream: '#FFF3E0', rose: '#F0968F' },
  look: { foot: 'scene', cover: 'poster', cards: 'path', count: 'line', info: 'list', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 240, dir: 1 }, kicker: 'It begins with a ribbon', sayKick: 'An evening of dance', prompt: 'Pull the ribbon right', label: 'Invitation: dance performance',
    steps: [[60, 'drawn'], [350, 'lit']], nameAt: 1200, leaveAt: 4900 },
  music: { mood: 'elegant' },
  titles: { countdown: 'The curtain rises in', events: 'The evening, in order', venue: 'The hall', info: 'For the audience', rsvp: 'Shall we keep your seat?' },
  demo: {
    cover: { partnerA: 'Dhaaga', subtitle: 'a solo by Shreyoshi Nandi (demo)', heading: 'One dancer, one thread, seventy minutes', message: 'A new work about the things that tie us, from a mother’s sewing box to a kite string.', date: '2027-08-21', time: '18:30', city: 'Kolkata, West Bengal' },
    invite: { greeting: 'Dear friends of the stage', hosts: 'The Lalmati Dance Company (demo)', request: 'invites you to the first performance of', message: 'Choreographed with her guru, Smt. Madhuchhanda Pal. Live music by Ritwik Hazra on sarod, Tamal Sardar on pakhawaj and Anwesha Dutta, voice.' },
    events: [['Doors and tea', '17:45', '18:25', 'Tea in the foyer. Please be seated by the second bell.'], ['Part one: Knot', '18:30', '19:05', 'Slow, close to the floor, with voice alone.'], ['Part two: Kite', '19:20', '19:55', 'The full ensemble plays. The ribbon is eleven metres long.'], ['Meet the dancer', '20:00', '20:30', 'Questions, photographs and sandesh in the foyer.']],
    venue: ['Lalmati Auditorium (demo)', 'Southern Avenue, Kolkata, West Bengal', 'Beside the lake gate (demo)'],
    info: [['clock', 'Latecomers', 'You can enter in the interval at 7:05 PM.'], ['camera', 'No flash, no filming', 'It is dark, and she dances close to the edge.'], ['kids', 'Children', 'Welcome from age six.'], ['accessible', 'Step-free seats', 'Row A has a ramp. Tell us in your reply.']],
    rsvp: 'The hall has 180 seats. Tell us how many to hold for you.', deadline: '2027-08-16', closing: ['Until the curtain rises', 'Every guest goes home with a short piece of the thread.', 'Shreyoshi & Lalmati']
  }
});
export default config;
