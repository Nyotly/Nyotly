import { design } from '../../kit.js';
// School picnic in winter Bengal: a bus window white with breath. The guest slides it open and the mustard fields come in (own.js). Date palms carry clay pots of sap for nolen gur. School and people are invented.
// Artwork: lit date palm, bus, ducks and children made by scripts/art/lit. No fixed date in the year; sample date Saturday, 4 December 2027.
// the bus stops are at the school gate, the rest at the farm
const stop = ([name, start, end, description, dressCode], i) => ({ name, date: '2027-12-04', start, end, venue: i % 3 ? 'Khejurtala Farm Garden' : 'School gate', description, style: 'classic', tone: 'auto', dressCode: dressCode || '' });
export const config = design({
  id: 'school-picnic-001', name: 'The Picnic Bus', occasion: 'education', for: ['school-picnic'], titleSuffix: 'School picnic invitation',
  words: { name: 'Class or school name', sub: 'Line below (e.g. where the bus goes)', date: 'Picnic date', time: 'Bus leaves at' },
  card: { opens: 'Slide the bus window open', style: 'Playful', palette: 'light',
    summary: 'A school picnic invitation: a bus window that always sticks. Your guest slides it open, the wind and the mustard fields rush in, and the class is off for the day.',
    features: ['A bus window to slide open', 'Ducks to call on the pond', 'Your words on the consent slip', 'Days on the bus board', 'A bus, a buried treasure, luchi and the way home', 'Photos in the window seats', 'A village road to the farm', 'Clay sap pots for your notes', 'The guest’s name on a misty window', 'One last ball to hit'] },
  fonts: ['Titan One', 'Rubik:wght@400;500;600;700'],
  palette: { bus: '#FDBB16', leaf: '#4FA23A', red: '#C92A1E', sky: '#6CCBF3', page: '#F4FBE6', ink: '#1F3A1C' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'This one always sticks', sayKick: 'All aboard for the', prompt: 'Slide the window open', label: 'Invitation: school picnic' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The bus leaves in', events: 'The day, stop by stop', venue: 'Where we are going', info: 'Pack this bag', rsvp: 'Save a seat' },
  demo: {
    cover: { partnerA: 'Class 5 Winter Picnic', subtitle: 'Shimul Lane School', heading: 'One bus, one day, no homework', message: 'We are off to the fields for the day. Please read the timings and save your child’s seat.', date: '2027-12-04', time: '08:00', city: 'Kolkata to Baruipur' },
    invite: { greeting: 'Dear parents', hosts: 'The teachers of Class 5, Shimul Lane School', request: 'would like to take your child to the', message: 'Four teachers and two helpers travel with forty children, so nobody is out of sight. The cost is ₹450 for each child, with the bus, lunch and snacks included.' },
    events: { show: true, title: 'The day, stop by stop', layout: 'spotlight', timer: 'none', items: [['Bus leaves the school gate', '08:00', '09:15', 'Please come by 7:45 AM. Banana, boiled egg and cake on the way.'], ['Games and a farm walk', '09:30', '12:30', 'Ducks, date palms, a treasure hunt, and cricket with a tennis ball.', 'School sports uniform'], ['Lunch on the grass', '12:30', '13:45', 'Luchi, alur dom, chicken or paneer curry, oranges and nolen gurer sandesh. The bus starts back at 3 PM.'], ['Back at the gate', '16:30', '17:00', 'We send a message when the bus is fifteen minutes away.']].map(stop) },
    venue: ['Khejurtala Farm Garden', 'Baruipur, South 24 Parganas, West Bengal', 'About 25 km from school'],
    info: [['dress', 'Wear', 'Sports uniform, closed shoes, a cap and a light sweater.'], ['gift', 'In the bag', 'Water bottle, small towel, one change of clothes. No phones, please.'], ['food', 'Food and medicine', 'Tell us about allergies, travel sickness and daily medicine.'], ['info', 'On the day', 'The class teacher’s number is on the consent slip.']],
    rsvp: 'Reply by Monday so that we can fix the seats and the lunch.', deadline: '2027-11-29', closing: ['Window seats go fast', 'Send the reply, sign the slip, and pack a cap.', 'Your Class 5 teachers']
  }
});
config.demo.gallery = { show: true, title: 'Window seats', items: [{ photo: 'asset:left', caption: 'Neel, who has packed for a week' }, { photo: 'asset:right', caption: 'Mithi, on her third banana' }] };
config.assets = {
  left: { src: '/assets/nyotly-birthday/02-children/boy-explorer-d.webp', alt: 'A sample photograph of a boy dressed to explore' },
  right: { src: '/assets/nyotly-birthday/02-children/girl-sunflower-c.webp', alt: 'A sample photograph of a girl with a sunflower' }
};
export default config;
