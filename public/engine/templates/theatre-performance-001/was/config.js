// The look this design had until 2026-12-30T04:21:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Theatre performance: the guest sits in the stalls. A touch is the third bell: house lights fall, brass footlights rise around
// the prompter's box, and the masks of comedy and tragedy lift into the light. The page is set like a printed playbill.
// Art: scripts/art/d_theatre_performance.py. Demo date: Saturday 27 March 2027, World Theatre Day.
export const config = design({
  id: 'theatre-performance-001', name: 'Third Bell', occasion: 'entertainment', for: ['theatre-performance'], titleSuffix: 'Theatre performance invitation',
  words: { name: 'Name of the play', sub: 'Line below (e.g. a new play in two acts)', date: 'Date of the show', time: 'Curtain time' },
  card: { opens: 'House lights fall, footlights rise', style: 'Traditional', palette: 'dark',
    summary: 'A theatre invitation: guests ring the third bell, the house lights fall, the footlights rise and two masks lift before a green velvet curtain.',
    features: ['Footlights opening', 'Original masks and painted set', 'Playbill style running order', 'Countdown to curtain up', 'Venue with Google Maps', 'Seat request (RSVP)', 'Elegant music'] },
  fonts: ['Abril Fatface', 'Alegreya Sans:wght@400;500;700;800'],
  palette: { green: '#0F4334', crimson: '#B3213A', ivory: '#F8F1E2', brass: '#C9A45C', ink: '#14241E' },
  look: { foot: 'scene', cover: 'poster', cards: 'list', count: 'strip', info: 'list' },
  live: true, acts: { leave: [200, 560, 2.4], rsvp: { cam: [200, 560, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Please take your seats', sayKick: 'Coming to this stage', prompt: 'Tap to ring the third bell', label: 'Invitation to a play',
    steps: [[100, 'dim'], [900, 'feet'], [1300, 'lamps'], [1900, 'rise']], nameAt: 2800, leaveAt: 6300, bits: { n: 18, cls: 'tpdust' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'Curtain up in', events: 'The running order', venue: 'The playhouse', info: 'Before the bell', rsvp: 'Shall we keep your seat?' },
  demo: {
    cover: { partnerA: 'A Letter for Leela', subtitle: 'A new play in two acts', heading: 'The Mezzanine Players present', message: 'A postman, a locked house and a letter that is thirty years late. Come and find out what it says.', date: '2027-03-27', time: '19:30', city: 'Pune, Maharashtra' },
    invite: { blessing: '', greeting: 'Dear friends of the theatre', hosts: 'The Mezzanine Players (demo)', request: 'invite you to the opening night of our new play', message: 'We open on World Theatre Day. Eleven actors, two musicians and one very old postbox have been working towards this evening since December.' },
    events: [['The foyer opens', '18:30', '19:15', 'Collect your seat number and have a cup of filter coffee.'], ['Act One: The Postman', '19:30', '20:25', 'The third bell rings at half past seven. Please be seated by then.'], ['Interval', '20:25', '20:40', 'Fifteen minutes. Tea, batata vada and opinions.'], ['Act Two: The Letter', '20:40', '21:30', 'Stay after the bows to meet the cast on the stage.']],
    venue: ['Lantern Lane Playhouse (demo)', 'Erandwane, Pune, Maharashtra', 'Behind the public library (demo)'],
    info: [['clock', 'Latecomers', 'Doors close at the third bell. Late guests are seated at the interval.'], ['camera', 'Phones and photos', 'Please switch phones off. Photos are welcome at the curtain call.'], ['kids', 'Age', 'Suitable for ages ten and above. The play is in English and Marathi.'], ['accessible', 'Access', 'Step-free seats in row A. Tell us and we will keep one.']],
    rsvp: 'The house has 140 seats. Tell us how many to hold for you.', deadline: '2027-03-20', closing: ['See you at the third bell', 'Thank you for keeping live theatre alive. The best seat in the house is the one you fill.', 'The Mezzanine Players']
  }
});
export default config;
