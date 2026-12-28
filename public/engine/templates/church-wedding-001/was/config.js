// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Church wedding: a stone Gothic nave. The guest pulls and walks up the aisle, past pews with lilies and one pointed arch after another,
// to the chancel, where the rose window fills with light. Art: scripts/art/d_church_wedding.py.
// Demo: a Protestant (Church of North India style) service in Kolkata, in the usual order: entrance, hymn, reading, sermon, vows and
// rings, blessing, signing of the register. Demo date: Saturday 20 November 2027 (before Advent, which begins on 28 November 2027).
// Verse: 1 Corinthians 13:8, World English Bible (public domain), opening words quoted exactly.
export const config = design({
  id: 'church-wedding-001', name: 'Rose Window', occasion: 'wedding', wedding: true, price: 999, for: ['church-wedding'], titleSuffix: 'Church wedding invitation',
  card: { opens: 'Walk up the aisle', style: 'Luxury', palette: 'light',
    summary: 'A church wedding invitation: guests pull to walk up the aisle, arch after arch, and the stained-glass rose window fills with light above the altar.',
    features: ['Walk up the aisle opening', 'Original Gothic nave and stained glass', 'Order of service and reception', 'Bible verse', 'Both families named', 'Countdown to the first hymn', 'Venue with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Goudy Bookletter 1911', 'Source Sans 3:wght@400;600;700'],
  palette: { limestone: '#F6F3EF', ruby: '#8E1733', cobalt: '#2A55B0', amber: '#EFA92B', ink: '#2B2238' },
  look: { foot: 'wide', cover: 'frame', cards: 'list', count: 'big', info: 'list' }, coverWide: 'wide.svg', blessingLang: 'en',
  live: true, acts: { leave: [200, 600, 3], rsvp: { cam: [200, 560, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 260, dir: 1 }, kicker: 'The church doors are open', sayKick: 'The wedding of', prompt: 'Pull down to walk in', label: 'Invitation: a church wedding',
    steps: [[60, 'light'], [900, 'beams']], nameAt: 1300, leaveAt: 5300, bits: { n: 16, cls: 'chMote' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'Until the first hymn', events: 'Order of the day', family: 'Our families', venue: 'The church', info: 'Notes for guests', rsvp: 'Shall we save you a pew?', closing: 'Until we meet in church' },
  demo: {
    cover: { partnerA: 'Sharon', partnerB: 'Nathaniel', heading: 'The marriage of', message: '', date: '2027-11-20', time: '16:00', city: 'Kolkata, West Bengal' },
    invite: { blessing: '“Love never fails.” First Corinthians 13:8', greeting: 'Dear family and friends', hosts: 'Sudeshna & Prabir Biswas (demo)', request: 'request the pleasure of your company at the marriage of their daughter', message: 'Please join us in church to sing, to pray and to witness the promises they make to each other.', connector: '&' },
    events: [['Guests are seated', '15:30', '16:00', 'The organ plays. Ushers will show you to your pew.', 'Formal'], ['Marriage service', '16:00', '17:15', 'Entrance, hymn, reading, sermon, vows and rings, the blessing, and the signing of the register.'], ['Tea on the lawn', '17:15', '18:15', 'Sandwiches, fruit cake and family photographs by the west door. It will be dusk, so the lawn is lit.'], ['Reception dinner', '19:00', '22:30', 'Dinner, toasts and the first dance in the parish hall.', 'Evening formals']],
    family: { brideTitle: 'Daughter of', brideFamily: 'Sudeshna & Prabir Biswas, Kolkata', groomTitle: 'Son of', groomFamily: 'Anita & Samuel Sarkar, Ranchi', message: '' },
    venue: ['St Barnabas Church (demo)', 'Ballygunge, Kolkata, West Bengal', 'West door, through the garden gate (demo)'],
    info: [['clock', 'Please be early', 'Please be in your pew by 3:50 PM, before the entrance.'], ['camera', 'Phones away', 'The service is photographed. Please watch it with your own eyes.'], ['accessible', 'Step-free entry', 'There is a ramp at the south door and space for wheelchairs.'], ['gift', 'Gifts', 'If you wish to give, a box for the parish school stands by the door.']],
    rsvp: 'Kindly reply so that we can keep a pew for your family.', deadline: '2027-11-08', closing: ['Until we meet in church', 'Your voice in the hymns and your prayers are what we would love most.', 'Sharon & Nathaniel']
  }
});
export default config;
