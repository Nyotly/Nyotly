// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Channel partner meet: two puzzle halves, each with its own gears. Pulled together they lock, the gears mesh and turn, and the name appears.
// Company, venue and people are invented. Art: scripts/art/d_channel_partner_meet.py. Demo date: Thursday 19 August 2027.
export const config = design({
  id: 'channel-partner-meet-001', name: 'In Gear', occasion: 'corporate', for: ['channel-partner-meet'], titleSuffix: 'Channel partner meet invitation',
  words: { name: 'Meet or company name', sub: 'Company or theme below the name', date: 'Meet date', time: 'Start time' },
  card: { opens: 'Pull the two halves together', style: 'Modern', palette: 'pastel',
    summary: 'A partner meet invitation: guests pull two puzzle halves together, the gears on both sides mesh and turn, and the plan for the day opens.',
    features: ['Interlocking gears opening', 'Session plan in one panel', 'Countdown to the meet', 'Partner notes and one-to-one slots', 'Venue with Google Maps', 'Partner RSVP with count'] },
  fonts: ['Bricolage Grotesque:wght@600;700;800', 'Figtree:wght@400;600;700'],
  palette: { shell: '#FFF3EB', indigo: '#2C2A7C', peach: '#FFD9C4', coral: '#EE8259', lilac: '#8E8AE6' },
  look: { foot: 'scene', cover: 'card', cards: 'panel', count: 'tiles', info: 'grid', side: 'right' },
  live: true, acts: { leave: [200, 450, 2.4], rsvp: { cam: [200, 450, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 150, dir: 1 }, kicker: 'Two halves, one machine', sayKick: 'You are invited to', prompt: 'Pull the halves together', label: 'Invitation: channel partner meet',
    steps: [[60, 'lock'], [260, 'mesh']], nameAt: 1100, leaveAt: 4700 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'We sit down in', events: 'How the day runs', venue: 'Where we meet', info: 'Good to know', rsvp: 'Shall we expect you?', closing: 'Better together' },
  demo: {
    cover: { partnerA: 'Partner Connect 2027', subtitle: 'Nilavu Cloud Systems (demo)', heading: 'Channel partner meet', message: 'You know the customers. We know the product. One day in the same room to plan the next year together.', date: '2027-08-19', time: '10:00', city: 'Chennai, Tamil Nadu' },
    invite: { greeting: 'Dear partner', hosts: 'Revathi Subramanian & the partner team', request: 'invite you to a working day called', message: 'We will share the product plan early, listen to what slowed you down this year, and agree on what each side will do about it.' },
    events: [['Coffee & hellos', '10:00', '10:30', 'Filter coffee, name badges and a seat with your region.'], ['What is coming next', '10:30', '12:00', 'The product plan for the year, with time for hard questions.'], ['One-to-one tables', '12:00', '13:15', 'Fifteen minutes each with pricing, support and marketing.'], ['Lunch & joint plans', '13:15', '16:00', 'Lunch first. Then every region writes its plan and shares it.']],
    venue: ['The Banyan Room (demo)', 'Old Mahabalipuram Road, Chennai, Tamil Nadu', 'Second floor, above the library (demo)'],
    info: [['clock', 'Your slots', 'Pick your one-to-one times when you reply.'], ['essentials', 'Bring', 'Your open deals and one honest complaint.'], ['food', 'Lunch', 'South Indian meals, vegetarian and non-vegetarian.'], ['parking', 'Parking', 'Free in the basement. Show this page.']],
    rsvp: 'Tell us who is coming from your firm, so we can book the right tables.', deadline: '2027-08-09', closing: ['Better together', 'Thank you for building this with us. See you over coffee.', 'The Nilavu partner team']
  }
});
export default config;
