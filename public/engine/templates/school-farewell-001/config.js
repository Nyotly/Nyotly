import { design } from '../../kit.js';
// School farewell: a white shirt with nothing on it yet. The guest writes on it, anything at all, and then everybody else does (own.js). School and people are invented.
// Artwork: lit pens, chairs, people and bus from scripts/art/lit; the shirt is drawn in own.js. No fixed day; sample date Saturday, 22 January 2028.
export const config = design({
  id: 'school-farewell-001', name: 'Sign My Shirt', occasion: 'education', for: ['school-farewell'], titleSuffix: 'School farewell invitation',
  words: { name: 'Batch, class or school name', sub: 'Line below (e.g. Farewell by Class XI)', date: 'Farewell date', time: 'Starts at' },
  card: { opens: 'Write on the shirt', style: 'Playful', palette: 'light',
    summary: 'A school farewell invitation: a white shirt with nothing on it yet. Your guest writes on it, anything they like, and then the whole class does.',
    features: ['A shirt to write on', 'A blackboard to wipe', 'Your words on the last page of a notebook', 'Days on the hall pass', 'Shirts and pens, title cards and the front steps', 'Photos inside a locker', 'The school bus, the long way round', 'Folded chits for your notes', 'A title card for the guest', 'One last bell to ring'] },
  fonts: ['Passion One:wght@400;700', 'Karla:wght@400;500;600;700;800', 'Permanent Marker'],
  palette: { cotton: '#FFFFFF', blue: '#1E56D6', red: '#E22B3C', green: '#0C9A57', violet: '#8A35C8', wall: '#2288A8' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Last day of school', sayKick: 'One evening for', prompt: 'Write on the shirt', label: 'Invitation: Class XII farewell' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'Locker 28 and 29', items: [{ photo: 'asset:ishaan', caption: 'Ishaan, never once had a pen' }, { photo: 'asset:riya', caption: 'Riya, laughed first, asked later' }] };
config.assets = {
  ishaan: { src: '/assets/nyotly-birthday/03-teenagers/teen-boy-backpack-b.webp', alt: 'A sample photograph of a boy with a backpack' },
  riya: { src: '/assets/nyotly-birthday/03-teenagers/teen-girl-denim-e.webp', alt: 'A sample photograph of a girl in denim' }
};
export default config;
