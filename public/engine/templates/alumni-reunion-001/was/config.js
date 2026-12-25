// The look this design had until 2026-12-25T21:59:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Alumni reunion: the class photograph in the school corridor is still an orange film negative. One touch switches on the picture lamp,
// the photograph develops row by row, and the old lockers open on what was left inside. Pupils are drawn types, not likenesses.
// Art: scripts/art/d_alumni_reunion.py. No fixed date in the year; December suits those who fly home. Demo: Saturday, 18 December 2027,
// twenty-five years after 2002.
export const config = design({
  id: 'alumni-reunion-001', name: 'Class of 2002', occasion: 'education', for: ['alumni-reunion'], titleSuffix: 'Alumni Reunion invitation',
  words: { name: 'Batch, class or school name', sub: 'Line below (e.g. 25 years on)', date: 'Reunion date', time: 'Gates open at' },
  card: { opens: 'Develop the old class photo', style: 'Modern', palette: 'light',
    summary: 'An alumni reunion invitation: guests touch an old film negative, the class photograph develops row by row, and the school lockers open on forgotten things.',
    features: ['Photo-develops opening', 'Original class photo and locker artwork', 'Programme of the day', 'Notes for people coming from far', 'Countdown to the reunion', 'Venue with Google Maps', 'RSVP with family count'] },
  fonts: ['Zilla Slab:wght@600;700', 'Cabin:wght@400;500;600;700'],
  palette: { mint: '#9BDAC7', film: '#3A1C0E', negative: '#C9763C', green: '#1F5F50', paper: '#F1FBF7' },
  look: { foot: 'scene', cover: 'card', cards: 'plain', count: 'line', info: 'list' },
  live: true, acts: { leave: [200, 340, 2.4], rsvp: { cam: [200, 420, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Found in the darkroom', sayKick: 'Back in the corridor', prompt: 'Tap to develop the photo', label: 'Invitation: alumni reunion',
    steps: [[50, 'lamp'], [350, 'dev'], [1500, 'doors']], nameAt: 2300, leaveAt: 6000 },
  music: { mood: 'romantic' },
  titles: { countdown: 'Until the bell rings', events: 'Same school, one day', venue: 'You know the way', info: 'Notes from the back bench', rsvp: 'Present, or absent?', gallery: 'From the album' },
  demo: {
    cover: { partnerA: 'Class of 2002', subtitle: 'Twenty-five years later', heading: 'Alumni reunion', message: 'The lockers are still mint green. The canteen still runs out of samosas. Come and check.', date: '2027-12-18', time: '10:30', city: 'Dehradun, Uttarakhand' },
    invite: { greeting: 'Dear batchmate', hosts: 'Farida, Tenzin, Gurleen and Mohit, the four who still answer emails (demo)', request: 'call you back to school with the', message: 'We found the negative of our Class XII photograph behind a cupboard in the lab. Come and stand in the same place for a new one.' },
    events: [['Assembly, late as usual', '10:30', '11:30', 'Tea on the front steps, name badges with your school photo, and a walk through the old classrooms.'], ['The same photograph', '12:00', '12:45', 'Three rows, same places, same side parting if you still can. The original will be on the bench.', 'Any shade of mint or green'], ['Lunch and long stories', '13:00', '16:30', 'Canteen favourites, a slow cricket match, and an hour with the teachers who taught us.']],
    venue: ['Deodar Hill School (demo)', 'Rajpur Road, Dehradun, Uttarakhand', 'Enter by the old gate, near the bell (demo)'],
    info: [['camera', 'Bring one photo', 'Old prints and slam books are welcome. We will scan them for everyone.'], ['stay', 'Coming from far', 'We hold ten rooms nearby until 30 November. Ask Tenzin.'], ['kids', 'Families', 'Partners and children are welcome from lunch onwards.'], ['weather', 'December in the hills', 'Sunny by noon, cold by four. Carry a jacket.']],
    rsvp: 'Answer the roll call, and tell us how many will be with you for lunch.', deadline: '2027-12-01', closing: ['Your locker is waiting', 'If you are in touch with someone we have lost, please send this on.', 'Roll call by the batch of 2002']
  }
});
export default config;
