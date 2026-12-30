// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Graduation party at home (not the ceremony): the cap waits on a stack of books at the party table. The guest pulls it up, it flies,
// three polaroids of the road here pop up, and the cap lands on the last one. Art: scripts/art/d_graduation_party.py.
// Demo date: Saturday 10 July 2027 (after the month of Muharram, which many Muslim families keep quiet).
export const config = design({
  id: 'graduation-party-001', name: 'Hats Off', occasion: 'achievements', for: ['graduation-party'], titleSuffix: 'Graduation party invitation',
  words: { name: 'Graduate’s name', sub: 'Line below (e.g. degree, or a proud line)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Pull up to throw the cap', style: 'Playful', palette: 'festive',
    summary: 'A graduation party at home: guests pull up to throw the cap, three polaroids of the student years pop up, and the graduate’s name appears.',
    features: ['Cap-toss opening', 'Original polaroid artwork', 'Party plan', 'Big countdown', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Shrikhand', 'Work Sans:wght@400;500;600;700'],
  palette: { coral: '#DD4A35', navy: '#1B2A52', butter: '#FFC857', cream: '#FFF6EA', mint: '#7CC6B8' },
  look: { foot: 'scene', cover: 'card', cards: 'panel', count: 'big', info: 'notes' },
  live: true, acts: { leave: [200, 480, 2.4], rsvp: { cam: [200, 500, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 190, dir: -1 }, kicker: 'Exams over, party on', sayKick: 'Hats off to', prompt: 'Pull up to throw the cap', label: 'Invitation: a graduation party',
    steps: [[10, 'fly'], [260, 'pop'], [900, 'land'], [1250, 'pow']], nameAt: 1500, leaveAt: 4900, bits: { n: 36, cls: 'gpBits' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Days until we party', events: 'The evening', venue: 'The party house', info: 'Read this, no exam', rsvp: 'Are you in?' },
  demo: {
    cover: { partnerA: 'Zoya Contractor', subtitle: 'B.Arch, five years and 212 models later', heading: 'Graduation party', message: 'The scroll is framed, the glue is off her fingers and the terrace is ready.', date: '2027-07-10', time: '18:30', city: 'Ahmedabad, Gujarat' },
    invite: { blessing: '', greeting: 'Dear friends, cousins and neighbours', hosts: 'Rukhsana & Imran Contractor (demo)', request: 'are throwing a party at home for our graduate', message: 'You heard about every deadline. Some of you even cut cardboard at two in the morning. Come and celebrate the architect who finished.' },
    events: [['Samosas and nimbu soda', '18:30', '19:30', 'Sign the big blueprint by the door.'], ['The terrace cap toss', '19:30', '20:00', 'We throw together at sunset. Paper caps for everyone.', 'Something coral or navy'], ['Dinner and dancing', '20:00', '22:30', 'Biryani, a vegetarian table, kulfi and her college playlist.']],
    venue: ['Contractor home (demo)', 'Navrangpura, Ahmedabad, Gujarat', 'Third floor and terrace (demo)'],
    info: [['camera', 'Bring a photo', 'One of you with Zoya, for the polaroid wall.'], ['gift', 'Gifts', 'A book you loved is perfect.'], ['weather', 'If it rains', 'We dance in the living room.'], ['food', 'Food', 'Two separate tables, vegetarian and non-vegetarian.']],
    rsvp: 'Tell us how many paper caps to fold.', deadline: '2027-07-04', closing: ['Caps up at sunset', 'Thank you for cheering all the way.', 'Zoya, Ammi and Abbu']
  }
});
export default config;
