// The look this design had until 2026-12-30T07:47:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Investor Meet: a night sky ruled like a star map. The guest pulls the lit point up; a line climbs from star to star, with its
// dips, and becomes a constellation above an observatory. The picture carries the word "Illustrative" and no scale or figures,
// and the demo promises nothing about returns.
// Art: scripts/art/d_investor_meet.py. No fixed date in the year; the demo uses Thursday, 16 September 2027.
export const config = design({
  id: 'investor-meet-001', name: 'The Long View', occasion: 'corporate', for: ['investor-meet'], titleSuffix: 'Investor Meet invitation',
  words: { name: 'Event or company name', sub: 'Line below (e.g. company and occasion)', date: 'Date of the meet', time: 'Starts at' },
  card: { opens: 'Pull a star up the chart', style: 'Luxury', palette: 'dark',
    summary: 'An Investor Meet invitation: guests pull a point of light upward, a line climbs from star to star, and it settles as a constellation over an observatory.',
    features: ['Pull-the-star opening', 'Original observatory artwork', 'Evening programme with timings', 'Notes on entry, questions and recording', 'Countdown to the meet', 'Venue with Google Maps', 'Seat booking by RSVP', 'Quiet background music'] },
  fonts: ['Familjen Grotesk:wght@500;600;700', 'Figtree:wght@400;600;700'],
  palette: { midnight: '#070F24', blue: '#17325C', mint: '#7CF0C8', mist: '#C3D2EA', pale: '#E4FFF5' },
  look: { foot: 'wide', cover: 'full', cards: 'path', count: 'big', info: 'grid', head: 'left' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 440, 2.2], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 230, dir: -1 }, kicker: 'Look a little further', sayKick: 'You are invited to', prompt: 'Pull the bright star up', label: 'Invitation: Investor Meet',
    steps: [[150, 'kin']], nameAt: 1000, leaveAt: 4400 },
  music: { mood: 'elegant', volume: .25 },
  titles: { countdown: 'Until we meet', events: 'The evening', venue: 'Where we meet', info: 'Before you come', rsvp: 'Reserve your seat', closing: 'Bring your hardest question' },
  demo: {
    cover: { partnerA: 'The Long View', subtitle: 'Investor Meet, Dhruvani Water (demo)', heading: 'By invitation', message: 'An evening with the founders: what we built, what went wrong, and what we plan next.', date: '2027-09-16', time: '17:00', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'Dear investors and friends', hosts: 'Savita Hegde and Imran Qureshi, founders (demo)', request: 'invite you to an evening called', message: 'We clean and reuse water for small factories. Come and see the working plant, read the year with us and ask anything.' },
    events: [['See the plant', '17:00', '17:45', 'A short walk with the engineers through the working unit behind the hall.'], ['The year, plainly told', '18:00', '19:00', 'The founders present the business, the delays and the plan.'], ['Your questions', '19:00', '19:45', 'An open floor with the full leadership team.'], ['Dinner under the sky', '20:00', '21:30', 'On the covered terrace. If the clouds part, two telescopes and an astronomer are ready.']],
    venue: ['Terrace Hall, Dhruvani Campus (demo)', 'Whitefield, Bengaluru, Karnataka', 'Visitor entrance, Gate 3 (demo)'],
    info: [['info', 'Please note', 'This page is only an invitation. It is not an offer or investment advice, and it promises no returns.'], ['essentials', 'Entry', 'Bring a photo ID. Your badge is at the front desk.'], ['camera', 'Recording', 'Please do not record the presentation.'], ['dress', 'Shoes', 'Flat, closed shoes for the plant walk.']],
    rsvp: 'Seats are limited. Tell us your name and if a colleague is coming with you.', deadline: '2027-09-09', closing: ['Bring your hardest question', 'We would rather hear it over dinner than guess it later.', 'Savita, Imran and the team']
  }
});
export default config;
