// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Dandiya: raas is danced with two sticks (Garba is danced with the hands, round a lamp). The guest slides two ribbon-wrapped
// dandiya together; they strike, beat rings run over the party plot, the coloured bulbs light and the circle starts to dance.
// Art: scripts/art/d_dandiya.py. Sharad Navratri 2027: Thursday 30 September to Friday 8 October; Dussehra 9 October (Drik Panchang).
// The demo is the Saturday inside it, 2 October 2027 (third night).
export const config = design({
  id: 'dandiya-001', name: 'Dandiya Beats', occasion: 'festivals', for: ['dandiya'], titleSuffix: 'Dandiya Night invitation',
  words: { name: 'Host, family or club name', sub: 'Line below (e.g. invites you to dandiya raas)', date: 'Date of the dandiya night', time: 'Gates open at' },
  card: { opens: 'Slide to strike the sticks', style: 'Playful', palette: 'dark',
    summary: 'A Dandiya Night invitation: guests slide two decorated sticks together, they strike with a burst of light, and the whole party plot starts to dance.',
    features: ['Two sticks that strike under the finger', 'Original dancers, stage and mirror work', 'Ticket-style programme', 'Countdown to the first beat', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Shrikhand', 'Hind Vadodara:wght@400;500;600;700'],
  palette: { night: '#170A38', pink: '#FF3D9A', lime: '#C6F432', cyan: '#2FD9E8', sun: '#FFC22E' },
  look: { foot: 'scene', cover: 'full', cards: 'ticket', count: 'strip', info: 'chips', head: 'badge' },
  live: true, acts: { leave: [200, 372, 2.6], rsvp: { cam: [200, 500, 400], ar: .95 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 150, dir: 1 }, kickerHi: 'દાંડિયા રાસ', kickerLang: 'gu', kicker: 'Dandiya Night', sayKick: 'Come and play dandiya with', prompt: 'Slide to strike the sticks', label: 'Invitation: Dandiya Night',
    steps: [[60, 'hit'], [380, 'lit'], [600, 'dance']], nameAt: 1500, leaveAt: 5000, bits: { n: 28, cls: 'dnBits' } },
  music: { mood: 'festive' },
  titles: { countdown: 'First beat in', events: 'The night', venue: 'Find the plot', info: 'Before you dance', rsvp: 'Are you in the circle?' },
  demo: {
    cover: { partnerA: 'Nupur & Jigar Trivedi', subtitle: 'invite you to a night of dandiya raas', heading: 'Navratri 2027 · third night', message: 'Two sticks, one big circle and a live dhol. Come dressed up and stay till the last taal.', date: '2027-10-02', time: '19:30', city: 'Vadodara, Gujarat' },
    invite: { blessing: 'જય માતાજી', greeting: 'Dear friends and neighbours', hosts: 'Nupur & Jigar Trivedi (demo)', request: 'are booking one whole circle for the people they love', message: 'Bring your partner, your cousins or only yourself. In raas you change partners all night, so nobody stands alone.' },
    events: [['Mataji’s aarti', '19:30', '20:00', 'We begin together with the aarti and prasad.', 'Chaniya choli, kediyu or anything bright'], ['Learn the steps', '20:00', '20:45', 'A short, slow class for first-timers and children.'], ['Dandiya raas', '21:00', '23:45', 'Live dhol and singers. The best-dressed pair wins a silver-tipped set of sticks.']],
    venue: ['Navrang Party Plot (demo)', 'Gotri Road, Vadodara, Gujarat', 'Enter from the side lane (demo)'],
    info: [['gift', 'Sticks', 'We have extra pairs at the gate. Your own are welcome.'], ['dress', 'Shoes', 'Flat shoes or bare feet. The ground is swept and carpeted.'], ['food', 'Food', 'Fafda, dabeli and fasting food with sabudana.'], ['parking', 'Parking', 'Open ground behind the plot, free till midnight.']],
    rsvp: 'Tell us how many pairs of sticks to keep ready.', deadline: '2027-09-28', closing: ['See you in the circle', 'Rest your feet this week. You will need them on Saturday.', 'Nupur & Jigar']
  }
});
export default config;
