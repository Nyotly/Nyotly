// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Cultural fest: a block-printed folk poster in pieces. One touch and the mask, dance hands, dhol, palette, mike and ghungroos
// fly in and print themselves into one picture. The mask is a generic folk-theatre mask, not a deity or one named tradition.
// Art: scripts/art/d_cultural_fest.py. No fixed date in the year; the demo uses Saturday, 27 November 2027.
export const config = design({
  id: 'cultural-fest-001', name: 'Block Print Poster', occasion: 'education', for: ['cultural-fest'], titleSuffix: 'Cultural fest invitation',
  words: { name: 'Fest or school name', sub: 'Line below (e.g. school name)', date: 'Fest date', time: 'Gates open' },
  card: { opens: 'Put the poster together', style: 'Playful', palette: 'festive',
    summary: 'A school cultural fest invitation: guests touch a poster in pieces and the mask, dance hands, dhol and mike print into one folk picture.',
    features: ['Self-assembling poster opening', 'Original block-print artwork', 'Stage programme with timings', 'Craft and food stalls', 'Countdown to the fest', 'Venue with Google Maps', 'Family RSVP', 'Festive music'] },
  fonts: ['Rozha One', 'Hind:wght@400;500;600;700'],
  palette: { turmeric: '#FFC93C', indigo: '#23256B', madder: '#A31A28', pink: '#F0467E', leaf: '#157A5A' },
  look: { foot: 'wide', cover: 'frame', cards: 'tag', count: 'tiles', info: 'notes', head: 'center' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 390, 2.4], rsvp: { cam: [200, 420, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Something colourful is coming', sayKick: 'Our school celebrates', prompt: 'Tap to print the poster', label: 'Invitation: school cultural fest',
    steps: [[60, 'fly'], [1500, 'beat']], nameAt: 1700, leaveAt: 5400 },
  music: { mood: 'festive' },
  titles: { countdown: 'The dhol begins in', events: 'On stage and on the lawn', venue: 'Find us here', info: 'Before you come', rsvp: 'Is your family coming?' },
  demo: {
    cover: { partnerA: 'Rangdhara 2027', subtitle: 'Mango Grove School, Bhubaneswar', heading: 'The school cultural fest', message: 'Fourteen dances, one street play, and a great deal of dhol. All by our students.', date: '2027-11-27', time: '15:00', city: 'Bhubaneswar, Odisha' },
    invite: { greeting: 'Dear parents and grandparents', hosts: 'Itishree Mohapatra, Principal, and the arts teachers', request: 'invite you to an afternoon of dance, music, theatre and craft', message: 'Each class has learnt an art form from one part of India. They have sewn, painted and rehearsed since July.' },
    events: [['Craft lane opens', '15:00', '18:00', 'Pattachitra painting, clay work and block printing. Try your hand at each table.'], ['Dances of India', '16:00', '17:15', 'Odissi, Ghoomar, Bihu and Koli by Classes 3 to 9.', 'Something handloom, if you like'], ['Street play', '17:30', '18:00', 'Class 10 performs “Who Left the Tap Open?” in the courtyard.'], ['Dhol circle', '18:15', '19:00', 'The school percussion group plays. Everyone may join the last round.']],
    venue: ['Mango Grove School', 'Patia, Bhubaneswar, Odisha', 'Main stage behind the library block'],
    info: [['clock', 'Performers', 'Drop your child at the green room by 1:30 PM.'], ['food', 'Food stalls', 'Dahi bara, chaat, idli and lemonade, run by Class 11.'], ['camera', 'Photos', 'Please take them from your seat and not from the aisle.'], ['kids', 'Small guests', 'Little brothers and sisters get their own painting wall.']],
    rsvp: 'Tell us how many are coming, so there is a chair for every grandparent.', deadline: '2027-11-20', closing: ['Come in your brightest', 'The children have been humming these songs for months. Now you will hear them properly.', 'Mango Grove School']
  }
});
export default config;
