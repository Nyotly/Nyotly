import { design } from '../../kit.js';
// Parent teacher meeting: a classroom door with its bolt still across. The guest slides the bolt and the door swings in on a small table, chairs and a child who has been waiting (own.js). School and people are invented.
// Artwork: lit children, plants and lost property made by scripts/art/lit. The school sets the date; the demo uses Saturday 16 October 2027, after the half-yearly exams.
export const config = design({
  id: 'parent-teacher-meeting-001', name: 'Ten Good Minutes', occasion: 'education', for: ['parent-teacher-meeting'], titleSuffix: 'Parent Teacher Meeting invitation',
  words: { name: 'Class or school name', sub: 'Line below (e.g. Parent Teacher Meeting)', date: 'Meeting date', time: 'First slot at' },
  card: { opens: 'Slide the classroom bolt', style: 'Playful', palette: 'light',
    summary: 'A parent teacher meeting invitation: a green classroom door with its bolt across. Your guest slides it, the door swings in on a small table and three chairs, and somebody is very glad to see them.',
    features: ['A bolt to slide', 'Five beans that want water', 'Your words in the school diary', 'Days on a protractor', 'An answer sheet with its ticks', 'Teachers with the class peeping up', 'Two parents on the way to Room 12', 'Fruit magnets on the fridge', 'A brown-paper notebook with the guest’s name', 'A lost property box'] },
  fonts: ['Bricolage Grotesque:wght@500;800', 'Atkinson Hyperlegible:wght@400;700'],
  palette: { paper: '#FAFCFF', ink: '#1D3E9E', yellow: '#FFE36B', pink: '#FFA9C0', mint: '#9FE8CB' }, coverWide: 'wide.svg',
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'We are inside', sayKick: 'Come and talk with us', prompt: 'Slide the bolt', label: 'Invitation: parent teacher meeting' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'Who you will meet', items: [{ photo: 'asset:farida', caption: 'Ms Farida Khan, Class 4 B' }, { photo: 'asset:verma', caption: 'Mr Verma, maths, kinder than he sounds' }] };
config.assets = {
  farida: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  verma: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
