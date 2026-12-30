// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// School farewell: on the last day the class signs each other's white shirts. The guest touches four felt pens; each one flies up and
// signs the shirt, then the rest of the class signs too. All signatures are invented scribbles, no real names. No fixed date:
// farewells are held in January or February, before the Class XII board exams. Demo: Saturday 22 January 2028.
// Art: scripts/art/d_school_farewell.py.
export const config = design({
  id: 'school-farewell-001', name: 'Sign My Shirt', occasion: 'education', for: ['school-farewell'], titleSuffix: 'School farewell invitation',
  words: { name: 'Batch, class or school name', sub: 'Line below (e.g. Farewell by Class XI)', date: 'Farewell date', time: 'Starts at' },
  card: { opens: 'Sign the shirt with four pens', style: 'Playful', palette: 'light',
    summary: 'A Class XII farewell invitation: guests touch four felt pens, each one signs a white school shirt, and then the whole class fills it with scribbles.',
    features: ['Sign-the-shirt opening', 'Original hand-drawn artwork', 'Programme with timings', 'Dress note and what to bring', 'Countdown to the last bell', 'Map and directions', 'Guest RSVP'] },
  fonts: ['Permanent Marker', 'Karla:wght@400;500;600;700;800'],
  palette: { cotton: '#FFFFFF', blue: '#1E56D6', red: '#E22B3C', green: '#0C9A57', violet: '#8A35C8', wall: '#2288A8' },
  look: { foot: 'scene', cover: 'split', cards: 'path', count: 'tiles', info: 'chips' },
  live: true, acts: { leave: [200, 500, 2.2], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'each', eachWait: 1150, kicker: 'Last day of school', sayKick: 'One evening for', prompt: 'Pick up each pen', label: 'Invitation: Class XII farewell',
    steps: [[100, 'crowd']], nameAt: 1500, leaveAt: 5000 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Until the last bell', events: 'How the evening goes', venue: 'Same old place', info: 'Read this first', rsvp: 'Put your name down' },
  demo: {
    cover: { partnerA: 'The Class of 2028', subtitle: 'Farewell by Class XI', heading: 'Lakeview School · Class XII', message: 'Wear the uniform one last time. We are bringing the pens.', date: '2028-01-22', time: '16:00', city: 'Bhopal, Madhya Pradesh' },
    invite: { greeting: 'Dear seniors, parents and teachers', hosts: 'Class XI, Lakeview School', request: 'invite you to say goodbye, properly and loudly, to', message: 'Before study leave and the board exams begin, we want one evening together. Bring the shirt you do not mind losing. It will go home covered in ink.' },
    events: [['Shirts and pens', '16:00', '16:45', 'Everyone signs everyone. Teachers are not allowed to escape.', 'White school shirt'], ['On the stage', '17:00', '18:30', 'Class XI sings, Class XII remembers, and each senior gets a title card we argued over for weeks.'], ['Dinner and one last assembly', '18:45', '20:30', 'Chaat, pasta, gulab jamun, then the school song together on the front steps.']],
    venue: ['Lakeview School', 'Arera Colony, Bhopal, Madhya Pradesh', 'Main hall, then the front steps'],
    info: [['dress', 'Wear', 'White school shirt. Bring a dark top for later.'], ['gift', 'Bring', 'One photo from your first day at school.'], ['camera', 'Photos', 'Class photographs at 4:45 PM sharp, on the steps.'], ['kids', 'Going home', 'Gates close at 8:45 PM. Parents can wait in the porch.']],
    rsvp: 'Tell us if you are coming, so your title card is ready.', deadline: '2028-01-17', closing: ['Do not wash the shirt', 'Good luck for the boards. Come back and tell us everything.', 'Your juniors, Class XI']
  }
});
export default config;
