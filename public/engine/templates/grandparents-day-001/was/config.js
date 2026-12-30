// The look this design had until 2026-12-30T07:29:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Grandparents' Day: an old valve radio before a mustard knit. One touch turns the dial, songs drift out, and the family photograph
// above it lights up. Art: scripts/art/d_grandparents_day.py.
// Date: India has no single fixed day; many schools follow the first Sunday after the first Monday of September: Sunday 12 September 2027.
export const config = design({
  id: 'grandparents-day-001', name: 'Songs on the Old Radio', occasion: 'education', for: ['grandparents-day'], titleSuffix: 'Grandparents’ Day invitation',
  words: { name: 'School or class name', sub: 'Line below (e.g. Grandparents’ Day)', date: 'Grandparents’ Day date', time: 'Starts at' },
  card: { opens: 'Turn the old radio on', style: 'Playful', palette: 'festive',
    summary: 'A Grandparents’ Day invitation: guests turn the dial of an old radio, songs drift out over a warm knit, and the family photograph lights up.',
    features: ['Turn-the-radio opening', 'Original radio, wool and family portrait', 'Songs, stories and tea programme', 'Seating and step-free access notes', 'Countdown', 'Map and directions', 'Easy RSVP for elders'] },
  fonts: ['Caprasimo', 'Albert Sans:wght@400;500;600;700'],
  palette: { mustard: '#F6C34E', berry: '#8C1D40', teal: '#17727A', cream: '#FFF6E0', walnut: '#A65A2A' },
  look: { foot: 'scene', cover: 'poster', cards: 'panel', count: 'big', info: 'grid', head: 'center' },
  live: true, acts: { leave: [200, 500, 2.4], rsvp: { cam: [200, 380, 380], ar: 1 } },
  opening: { act: 'tap', kicker: 'This one is for you', sayKick: 'Dada, Dadi, Nana, Nani, come to', prompt: 'Turn on the radio', label: 'Invitation: Grandparents’ Day at school',
    steps: [[30, 'tune'], [650, 'songs'], [1000, 'photo']], nameAt: 1800, leaveAt: 5400 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'We are counting', events: 'Songs, stories & tea', venue: 'The way to school', info: 'For your comfort', rsvp: 'Shall we save your chair?' },
  demo: {
    cover: { partnerA: 'Deodar Valley School', subtitle: 'Grandparents’ Day', heading: 'A morning with our elders', message: 'We have learnt your favourite songs. Come and tell us where we go wrong.', date: '2027-09-12', time: '10:30', city: 'Dehradun, Uttarakhand' },
    invite: { greeting: 'Dear Dada, Dadi, Nana and Nani', hosts: 'The children of Classes 1 to 5 (demo)', request: 'invite you to Grandparents’ Day at', message: 'You know the best stories, the oldest jokes and how to mend almost anything. For one morning, please be our teachers. We will carry your bag and find your spectacles.' },
    events: [['Old songs, young voices', '10:30', '11:10', 'The junior choir sings film songs from the 1950s and 60s. Please sing along.'], ['Story chairs', '11:15', '12:00', 'Sit with a small group and tell us about your own school days.'], ['Tea & carrom', '12:00', '13:00', 'Ginger tea, less sweet if you like, with dhokla, fruit and biscuits.']],
    venue: ['Deodar Valley School (demo)', 'Rajpur Road, Dehradun, Uttarakhand', 'Car drop is right at the hall door (demo)'],
    info: [['accessible', 'No stairs', 'Hall and washrooms are on the ground floor. Wheelchairs at the gate.'], ['medical', 'Nurse on duty', 'Beside the stage, all morning.'], ['camera', 'Bring a photo', 'One from your school days, for our wall.'], ['transport', 'Need a lift?', 'Tell us, and the school van will come for you.']],
    rsvp: 'Reply here, or ask your grandchild to do it for you. Every guest gets a chair with a cushion.', deadline: '2027-09-08', closing: ['We will be at the gate', 'Come early, stay for tea, and bring that story we like.', 'Your grandchildren']
  }
});
export default config;
