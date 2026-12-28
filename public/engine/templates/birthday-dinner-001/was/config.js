// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Birthday dinner: a corner table by candlelight. The guest lifts the brass cloche, the menu card stands up on the plate and the
// name is on it. Small guest list, so the reply date and food notes come first. Art: scripts/art/d_birthday_dinner.py.
// Demo date: Friday 22 October 2027.
export const config = design({
  id: 'birthday-dinner-001', name: 'Table for Twelve', occasion: 'birthday', for: ['birthday-dinner'], titleSuffix: 'birthday dinner invitation',
  words: { name: 'Birthday person’s name', sub: 'Line below the name (e.g. a fortieth birthday dinner)', date: 'Dinner date', time: 'Table time' },
  card: { opens: 'Lift the brass cloche', style: 'Luxury', palette: 'royal',
    summary: 'A birthday dinner invitation at a candlelit table: guests lift the brass cloche, and a menu card with the birthday name stands on the plate.',
    features: ['Cloche-lifting opening', 'Name on a menu card', 'Evening set out as courses', 'Countdown to dinner', 'Venue with Google Maps', 'Guest RSVP with food notes', 'Background music'] },
  fonts: ['Gloock', 'Karla:wght@400;500;600;700'],
  palette: { oxblood: '#4A0C18', linen: '#FBF3E6', brass: '#E3B565', coral: '#F0826B', leaf: '#6E8B57' },
  look: { foot: 'scene', cover: 'split', cards: 'plain', count: 'big', info: 'list' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 230, dir: -1 }, kicker: 'Your table is ready', sayKick: 'Tonight we toast', prompt: 'Lift the cloche', label: 'Invitation: a birthday dinner',
    steps: [[120, 'rise'], [380, 'cheer']], nameAt: 1100, bits: { n: 26, cls: 'bdbits' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'Dinner is served in', events: 'The menu', venue: 'The restaurant', info: 'Before you arrive', rsvp: 'Shall we keep your chair?', closing: 'Come hungry' },
  demo: {
    cover: { partnerA: 'Ananya', subtitle: 'turns forty over a long dinner', heading: 'A place is laid for you', message: 'One long table, twelve favourite people and no phones between courses.', date: '2027-10-22', time: '20:00', city: 'Ballygunge, Kolkata' },
    invite: { blessing: '', greeting: 'Dear friend', hosts: 'Arko & Mishti Basu (demo)', request: 'invite you to a fortieth birthday dinner for', message: 'She has chosen the food, the music and the people. All you need to bring is a good story.' },
    events: [['To begin', '20:00', '20:30', 'Gondhoraj lime coolers, beetroot chops and hellos.', 'Dress up a little'], ['The long course', '20:30', '22:00', 'Kosha mangsho or chhanar dalna, with luchi and pulao.'], ['Something sweet', '22:00', '23:00', 'Mishti doi, a fruit tart and one candle. Off-key singing is expected.']],
    venue: ['The Garden Room (demo)', 'Ballygunge Place, Kolkata', 'Booking under “Basu”, first floor (demo)'],
    info: [['diet', 'Tell us what you do not eat', 'Vegan, Jain, no nuts: write it in your reply.'], ['clock', 'We sit down at half past eight', 'The kitchen cooks once, for everybody.'], ['gift', 'No presents', 'Bring a story from the year you met her.'], ['parking', 'Parking', 'Valet at the restaurant door.']],
    rsvp: 'There are only twelve chairs, so a firm yes or no helps.', deadline: '2027-10-15', closing: ['Come hungry', 'The candles will be lit at eight. We cannot wait to see you all at one table.', 'Arko and Mishti']
  }
});
export default config;
