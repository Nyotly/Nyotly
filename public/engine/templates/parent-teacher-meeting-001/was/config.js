// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Parent teacher meeting: a ruled notebook page with four sticky notes. Each note peels off a practical answer (when, what to bring,
// what to ask, who comes); then the two chairs move in to the table and the child's chair joins them.
// Art: scripts/art/d_parent_teacher_meeting.py. The school sets the date; the demo uses Saturday 16 October 2027, after the half-yearly exams.
export const config = design({
  id: 'parent-teacher-meeting-001', name: 'Ten Good Minutes', occasion: 'education', for: ['parent-teacher-meeting'], titleSuffix: 'Parent Teacher Meeting invitation',
  words: { name: 'Class or school name', sub: 'Line below (e.g. Parent Teacher Meeting)', date: 'Meeting date', time: 'First slot at' },
  card: { opens: 'Peel the four sticky notes', style: 'Minimal', palette: 'light',
    summary: 'A parent teacher meeting invitation: guests peel four sticky notes to see when, what and who, then the chairs pull up to the table.',
    features: ['Peel-the-notes opening', 'Hand-drawn ink and paper artwork', 'Slot times for each group', 'What to bring and ask', 'Questions and answers', 'Map and room details', 'Slot request by RSVP'] },
  fonts: ['Kalam:wght@400;700', 'Atkinson Hyperlegible:wght@400;700'],
  palette: { paper: '#FAFCFF', ink: '#1D3E9E', yellow: '#FFE36B', pink: '#FFA9C0', mint: '#9FE8CB' }, coverWide: 'wide.svg',
  look: { foot: 'wide', cover: 'full', cards: 'tag', count: 'line', info: 'notes', head: 'left' },
  live: 'wide', acts: { leave: [220, 640, 2], rsvp: { cam: [210, 480, 380], ar: 1 } },
  opening: { act: 'each', eachWait: 1000, kicker: 'A note for parents', sayKick: 'Come and talk with us', prompt: 'Peel all four notes', label: 'Invitation: parent teacher meeting',
    steps: [[50, 'sit'], [700, 'child'], [1100, 'tick']], nameAt: 1300, leaveAt: 5000 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Until we meet', events: 'Find your slot', venue: 'Room & directions', info: 'Stick this on the fridge', faq: 'Quick answers', rsvp: 'Ask for a slot' },
  demo: {
    cover: { partnerA: 'Class 4 B', subtitle: 'Parent Teacher Meeting', heading: 'Half-yearly review', message: 'Ten minutes for each family: what your child enjoys, what needs work, and what we do next.', date: '2027-10-16', time: '08:30', city: 'Jaipur, Rajasthan' },
    invite: { greeting: 'Dear parents', hosts: 'Ms Farida Khan, class teacher (demo)', request: 'would like to meet you and your child from', message: 'You will see the answer sheets, the art folder and the reading record. Nothing here is a surprise test. If something at home is worth knowing, please tell me.' },
    events: [['Roll numbers 1 to 14', '08:30', '10:50', 'Ten minutes for each family, in roll number order, unless you ask for another time.'], ['Roll numbers 15 to 28', '11:10', '13:30', 'After a short break for the teachers.'], ['Subject teachers', '08:30', '13:30', 'Maths, Hindi, Science and Sports sit in the library. No slot needed.']],
    venue: ['Kachnar Public School (demo)', 'Malviya Nagar, Jaipur, Rajasthan', 'Primary block, first floor, Room 12 (demo)'],
    info: [['clock', 'Come 5 minutes early', 'The teacher will show you your child’s answer sheets.'], ['essentials', 'Bring', 'The school diary and a pen.'], ['kids', 'Your child', 'Should come too, in uniform.'], ['parking', 'Parking', 'Gate 3, till 2 pm.']],
    faq: { items: [{ q: 'What if we cannot come on Saturday?', a: 'Reply with a good time and we will call you in the following week.' }, { q: 'Can one parent come?', a: 'Yes. A grandparent or guardian is welcome too.' }] },
    rsvp: 'Write the time that suits you in the message box. We confirm every slot by Thursday.', deadline: '2027-10-13', closing: ['Thank you for coming', 'Ten good minutes can change a whole term.', 'Ms Farida Khan & the Class 4 team']
  }
});
export default config;
