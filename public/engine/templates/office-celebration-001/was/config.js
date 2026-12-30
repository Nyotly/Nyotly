// The look this design had until 2026-12-30T05:04:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Office celebration: the most ordinary machine in the office prints the party. One tap, the sheet comes up with the name on it,
// streamers follow, and the desk drawer slides open on four cupcakes. For any reason to stop work for an hour.
// Art: scripts/art/d_office_celebration.py. Demo date: Friday 16 April 2027 (free choice; a company milestone, not an observance).
export const config = design({
  id: 'office-celebration-001', name: 'Print the Party', occasion: 'corporate', for: ['office-celebration'], titleSuffix: 'Office celebration invitation',
  words: { name: 'Celebration or company name', sub: 'Line below (what we celebrate)', date: 'Date', time: 'Start time' },
  card: { opens: 'Tap the printer', style: 'Playful', palette: 'pastel',
    summary: 'An office celebration invitation: guests tap the office printer, it prints the party with your name on the sheet, streamers fly and the desk drawer opens on cupcakes.',
    features: ['Printer opening', 'Name printed on the sheet', 'Programme with time tabs', 'Countdown to cake', 'Venue with Google Maps', 'Team RSVP'] },
  fonts: ['Lilita One', 'Outfit:wght@400;500;600;700'],
  palette: { sky: '#BFE6FB', peach: '#FFC7A3', plum: '#5B2A86', coral: '#FF6F59', mint: '#4CC9A7' },
  look: { foot: 'scene', cover: 'card', cards: 'tag', count: 'round', info: 'chips' },
  live: true, acts: { leave: [200, 470, 2.4], rsvp: { cam: [200, 460, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'One document is waiting', sayKick: 'Printed for you', prompt: 'Tap the printer', label: 'Invitation to an office celebration',
    steps: [[0, 'print'], [1300, 'pop'], [1900, 'cake']], nameAt: 1900, leaveAt: 5400, bits: { n: 26, cls: 'ocbits' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Cake in', events: 'Agenda, for once a good one', venue: 'Follow the streamers', info: 'Reply all', rsvp: 'Shall we print one for you?' },
  demo: {
    cover: { partnerA: 'Order No. 10,000', subtitle: 'went out this morning. We are having cake.', heading: 'Office celebration', message: 'Six years ago the first parcel was packed on a dining table. Close your laptop at four and come to the big desk.', date: '2027-04-16', time: '16:00', city: 'Jaipur, Rajasthan' },
    invite: { blessing: '', greeting: 'Hello everyone', hosts: 'Mehr, Tanishq and Shweta, Gulmohar Post (demo)', request: 'invite the whole office to stop work for two hours and celebrate', message: 'Packing team, night shift and new joiners too. If your name is on the attendance sheet, there is a cupcake for you.' },
    events: [['Laptops closed', '16:00', '16:15', 'The bell at the packing table will tell you.'], ['Cake and thank-yous', '16:15', '17:00', 'The packer of parcel number one cuts the cake.', 'One bright thing, any colour'], ['Pyaaz kachori and paper planes', '17:00', '18:00', 'Hot kachoris, masala chai and a paper plane contest down the corridor.']],
    venue: ['Second floor, Gulmohar Post (demo)', 'Malviya Nagar, Jaipur, Rajasthan', 'Take the stairs by the notice board (demo)'],
    info: [['food', 'Eggless cake', 'All the cakes are eggless.'], ['contact', 'Phones covered', 'Customer calls are taken in turns.'], ['kids', 'Little ones', 'Children may come from half past four.'], ['transport', 'Home on time', 'The office van leaves at 6:15.']],
    rsvp: 'We need a cupcake count by Tuesday.', deadline: '2027-04-13', closing: ['Thank you, all of you', 'Ten thousand parcels, and somebody here touched every one of them.', 'Mehr, Tanishq and Shweta']
  }
});
export default config;
