// The look this design had until 2026-12-28T11:14:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Retirement party, hosted by the family: a necktie hangs on the cord of an office blind. The guest pulls it, the blind gathers up, the
// clock loses its hands and turns into the sun, and the office gives way to a beach with a chair kept ready.
// Art: scripts/art/d_retirement_party.py. No fixed date. Demo: he signs out on Tuesday, 30 November 2027 (many Indian services retire
// people on the last day of the month); the party is on Saturday, 4 December 2027, dry weather on the Mangaluru coast.
export const config = design({
  id: 'retirement-party-001', name: 'Out of Office', occasion: 'birthday', for: ['retirement-party'], titleSuffix: 'Retirement Party invitation',
  words: { name: 'Name of the person retiring', sub: 'Line below (e.g. retires after 36 years)', date: 'Party date', time: 'Starts at' },
  card: { opens: 'Pull the tie loose', style: 'Modern', palette: 'light',
    summary: 'A retirement party invitation: guests pull a necktie, the office blind rises, the clock drops its hands and becomes the sun, and a beach chair waits by the sea.',
    features: ['Pull-the-tie opening', 'Original office and beach artwork', 'Wide picture for laptops', 'Party plan with timings', 'Notes on gifts, photos and parking', 'Countdown to the party', 'Map and directions', 'Guest RSVP'] },
  fonts: ['Young Serif', 'Figtree:wght@400;500;600;700'],
  palette: { slate: '#43525F', sea: '#1F7F78', mist: '#CDEBDD', sand: '#F6E6C6', coral: '#E8705A' },
  look: { foot: 'wide', cover: 'full', cards: 'list', count: 'line', info: 'list', head: 'left', side: 'right' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 400, 2.4], rsvp: { cam: [200, 460, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 190, dir: 1 }, kicker: 'It is six o’clock', sayKick: 'No more meetings for', prompt: 'Pull the tie loose', label: 'Invitation: retirement party',
    steps: [[250, 'free'], [1000, 'sea']], nameAt: 2100, leaveAt: 5500 },
  music: { mood: 'elegant' },
  titles: { countdown: 'The long weekend starts in', events: 'The only agenda left', venue: 'Where we are meeting', info: 'Before you come', rsvp: 'Shall we save you a chair?' },
  demo: {
    cover: { partnerA: 'Mohan Shenoy', subtitle: 'retires after thirty-six years', heading: 'Retirement party', message: 'The alarm clock has been given away. Come and celebrate the man who never once missed the 8:10 bus.', date: '2027-12-04', time: '17:30', city: 'Mangaluru, Karnataka' },
    invite: { greeting: 'Dear colleagues, neighbours and family', hosts: 'Sudha, Nikhil & Pallavi Shenoy (demo)', request: 'invite you to an evening in honour of', message: 'Papa joined the port office in 1991 as a junior clerk and signs out on 30 November as its superintendent. He wants to learn swimming, grow jasmine and read the whole newspaper, in that order.' },
    events: [['Coffee and goli baje', '17:30', '18:30', 'Hot from the kitchen, with coconut chutney. Come straight from work if you like.'], ['Thirty-six years in twelve photos', '18:30', '19:30', 'Nikhil shows the pictures. Anyone may add a story, and Papa may object.'], ['Dinner by the lawn', '19:30', '22:00', 'Neer dosa, chicken ghee roast, a full vegetarian spread and ice cream.', 'Anything but a tie']],
    venue: ['Seabreeze Lawns (demo)', 'Panambur Beach Road, Mangaluru, Karnataka', 'Second gate after the fishing jetty road (demo)'],
    info: [['gift', 'Gifts', 'Please, no wall clocks. A plant or a book is perfect.'], ['camera', 'Old photos', 'Send us any office picture you have by 25 November.'], ['accessible', 'Easy access', 'Ramp at the entrance and chairs with backs for seniors.'], ['parking', 'Parking', 'Space for sixty cars inside the second gate.']],
    rsvp: 'Tell us how many of you are coming, so there is a chair and a hot dosa for each.', deadline: '2027-11-27', closing: ['See you at sundown', 'Thank you for walking beside him all these years. Now come and sit down with him.', 'Sudha, Nikhil and Pallavi']
  }
});
export default config;
