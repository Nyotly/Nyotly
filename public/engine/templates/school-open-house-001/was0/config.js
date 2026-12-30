// The look this design had until 2026-12-30T09:26:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// School admission open house: the guest slides the school gate aside; the rooms light one by one (globe, flask, music, books …),
// the door opens and the pinwheels turn. Art: scripts/art/d_school_open_house.py. The school sets the date; the demo uses
// Saturday 20 November 2027, for the session April 2028 to March 2029.
export const config = design({
  id: 'school-open-house-001', name: 'The Gate Is Open', occasion: 'education', for: ['school-open-house'], titleSuffix: 'School Admission Open House invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. Admission Open House)', date: 'Open house date', time: 'Gates open at' },
  card: { opens: 'Slide the school gate open', style: 'Playful', palette: 'light',
    summary: 'An admission open house invitation: parents slide the school gate aside, every classroom lights up, and the visit plan, papers and map follow.',
    features: ['Sliding-gate opening', 'Original school building with nine lit rooms', 'Campus tour and talk timings', 'What to bring and age guide', 'Questions and answers for parents', 'Map and directions', 'Visit RSVP'] },
  fonts: ['Bricolage Grotesque:wght@500;700;800', 'Hanken Grotesk:wght@400;600;700'],
  palette: { sky: '#BDEBF5', sunshine: '#FFCB3D', green: '#0F6B42', pink: '#F0589B', ink: '#12402D' },
  look: { foot: 'scene', cover: 'split', cards: 'ticket', count: 'tiles', info: 'grid', head: 'left' },
  live: true, acts: { leave: [200, 480, 2.4], rsvp: { cam: [200, 480, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 190, dir: 1 }, kicker: 'Admission open house', sayKick: 'Come in and look around', prompt: 'Slide the gate open', label: 'Invitation: school admission open house',
    steps: [[150, 'door'], [350, 'rooms'], [1200, 'play']], nameAt: 1700, leaveAt: 5200 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Gates open in', events: 'Plan your visit', venue: 'Find the school', info: 'Before you come', faq: 'Parents often ask', rsvp: 'Book your visit', contacts: 'Admission office' },
  demo: {
    cover: { partnerA: 'Neem Grove School', subtitle: 'Admission Open House 2028–29', heading: 'Nursery to Class 8', message: 'Walk through the classrooms, meet the teachers and let your child try the playground.', date: '2027-11-20', time: '09:30', city: 'Hyderabad, Telangana' },
    invite: { greeting: 'Dear parents', hosts: 'Principal and staff, Neem Grove School', request: 'invite you and your child to visit', message: 'See a normal school morning, ask us anything about fees, transport and homework, and take the form home if you like what you see. There is no test or interview for children.' },
    events: [['Campus tour', '09:30', '10:30', 'Small groups, every fifteen minutes, led by a teacher.'], ['Talk with the Principal', '10:45', '11:30', 'How we teach, fees, transport and the admission steps, then your questions.'], ['Meet the teachers', '11:30', '13:00', 'Sit with the class teacher while your child plays, paints or reads.']],
    venue: ['Neem Grove School', 'Lake View Road, Kompally, Hyderabad, Telangana', 'Enter by Gate 2, beside the sports ground'],
    info: [['info', 'Papers', 'Copies of the birth certificate, address proof and last report card, if any. Two photos of your child.'], ['kids', 'Age guide', 'Nursery: 3 years complete on 1 June 2028. Ask us about other classes.'], ['food', 'Snacks', 'Water, fruit and idli in the lunch hall till noon.'], ['parking', 'Parking', 'On the sports ground. Guards will guide you.']],
    faq: { items: [{ q: 'Can we take the admission form that day?', a: 'Yes. Forms are free at the front desk, and also online.' }, { q: 'Should our child come along?', a: 'Please do. There is a play corner with two teachers all morning.' }, { q: 'Is there a school bus from our area?', a: 'The transport desk has the route map and stop timings.' }] },
    rsvp: 'Tell us how many are coming, so that we can keep the tour groups small.', deadline: '2027-11-17', closing: ['See you at the gate', 'Come with your questions, and let your child wear shoes that can run.', 'Neem Grove School']
  }
});
export default config;
