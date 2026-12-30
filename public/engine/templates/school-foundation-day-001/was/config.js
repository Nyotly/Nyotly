// The look this design had until 2026-12-30T06:58:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// School foundation day: the screen is an old sepia photograph of the first schoolhouse; only the brass bell on its bough is in
// colour. As the guest pulls the rope the colour comes back and the school grows into what it is today.
// Art: scripts/art/d_school_foundation_day.py. Every school has its own date; the demo school (invented) was founded on
// 14 August 1962, so it turns 65 in 2027. 14 August 2027 is a Saturday.
export const config = design({
  id: 'school-foundation-day-001', name: 'The First Bell', occasion: 'education', for: ['school-foundation-day'], titleSuffix: 'School foundation day invitation',
  words: { name: 'School name', sub: 'Line below (e.g. 65th Foundation Day)', date: 'Foundation day', time: 'First bell' },
  card: { opens: 'Ring the old school bell', style: 'Traditional', palette: 'light',
    summary: 'A school foundation day invitation: guests pull the bell rope and an old photograph of the first schoolhouse grows into the school of today, in full colour.',
    features: ['Bell-rope opening', 'Then-and-now school artwork', 'Programme for the day', 'Notes for old students', 'Countdown to the first bell', 'Venue with Google Maps', 'RSVP for families and alumni', 'Cheerful music'] },
  fonts: ['Zilla Slab:wght@500;600;700', 'Karla:wght@400;500;600;700;800'],
  palette: { brick: '#A23E28', green: '#2F7A4F', sky: '#7CC5E6', sepia: '#D9C4A0', leaf: '#F1F8EE' },
  look: { foot: 'scene', cover: 'split', cards: 'path', count: 'strip', info: 'list', head: 'left', side: 'left' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 520, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 170, dir: 1 }, kicker: 'An old photograph from school', sayKick: 'Come back to', prompt: 'Pull the bell rope down', label: 'Invitation: school foundation day',
    steps: [[40, 'ring'], [500, 'dress']], nameAt: 1100, leaveAt: 4800 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'The first bell rings in', events: 'The day, bell by bell', venue: 'The same gate', info: 'Good to know', rsvp: 'Will you come back for a day?' },
  demo: {
    cover: { partnerA: 'Sheesham Hill School', subtitle: '65th Foundation Day', heading: 'Since 14 August 1962', message: 'Five rooms, two teachers and one bell. The bell is still here, and so are you.', date: '2027-08-14', time: '09:00', city: 'Dehradun, Uttarakhand' },
    invite: { greeting: 'Dear parents, students and old students', hosts: 'Kamla Negi, Principal, and the school council (demo)', request: 'invite you to our sixty-fifth foundation day', message: 'The youngest child in school and the oldest student present will ring the first bell together.' },
    events: [['First bell & assembly', '09:00', '09:45', 'The bell, the old school song and a garland for the foundation stone.'], ['Then and now walk', '10:00', '11:00', 'Class 9 takes you through the building with photographs from 1962 onwards.'], ['One period with old students', '11:15', '12:00', 'A nurse, a farmer, a pilot and a judge each teach one class.'], ['Lunch in the long hall', '12:30', '14:00', 'Rajma, rice, kheer, and a place next to someone from your batch.']],
    venue: ['Sheesham Hill School (demo)', 'Rajpur Road, Dehradun, Uttarakhand', 'Old brick gate, opposite the post office (demo)'],
    info: [['camera', 'Old photographs', 'Bring them. We scan them at the library desk while you wait.'], ['weather', 'If it rains', 'August is wet here. Everything can move into the long hall.'], ['parking', 'Parking', 'On the lower field. A school van brings you up the hill.'], ['contact', 'Old students', 'Write your batch year with your reply, for your name badge.']],
    rsvp: 'Tell us who is coming, and your batch year if you studied here.', deadline: '2027-08-05', closing: ['Your bench is still there', 'It has been painted green again, but we did not sand away the initials.', 'Sheesham Hill School']
  }
});
export default config;
