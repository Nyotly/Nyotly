import { design } from '../../kit.js';
// Educational excursion: a stone sundial before sunrise. The guest carries the sun up the sky, the shadow comes round, the stone turns gold and the class is already there (own.js). School and teachers are invented.
// Artwork: lit sundial, blue pottery and children made by scripts/art/lit/halla.py and baal.py. No fixed date in the year; sample date Friday, 19 November 2027 (Jaipur day trip).
export const config = design({
  id: 'educational-excursion-001', name: 'Three Stamps', occasion: 'education', for: ['educational-excursion'], titleSuffix: 'Educational excursion invitation',
  words: { name: 'Trip name', sub: 'Line below (e.g. class and school)', date: 'Trip date', time: 'Reporting time' },
  card: { opens: 'Carry the sun up the sky', style: 'Playful', palette: 'light',
    summary: 'An educational excursion invitation: a great stone sundial before sunrise. Your guest carries the sun up the sky, the shadow comes round, the stone turns gold and the class is already there.',
    features: ['A sun to carry up', 'A fort and a class climbing to it', 'A sketchbook that draws itself', 'Days on an entry ticket', 'A gate, a sundial, a tiffin and a blue vase', 'Teachers on map pins', 'The green coach to Gate 1', 'Blue pottery plates for your notes', 'A school bag with the guest’s name', 'A coach full of sleepers'] },
  fonts: ['Bitter:wght@600;700;800', 'Work Sans:wght@400;500;600;700'],
  palette: { khaki: '#CDBB78', red: '#C8332B', blue: '#1F4E9E', green: '#1E7A55', ink: '#15305F' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T08:39:00Z',
  opening: { kicker: 'Before the sun is up', sayKick: 'Ready to go on', prompt: 'Lift the sun', label: 'Invitation: educational excursion' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The coach leaves in', events: 'Our day, stop by stop', venue: 'Drop-off and pick-up', info: 'What to pack and know', rsvp: 'Is your child coming?' },
  demo: {
    cover: { partnerA: 'One Day in Jaipur', subtitle: 'Class 7, Khejri Lane School', heading: 'Educational excursion', message: 'A fort, a stone sundial and a museum. The children have read about all three. Now they will see them.', date: '2027-11-19', time: '06:15', city: 'Starting from Ajmer, Rajasthan' },
    invite: { greeting: 'Dear parents', hosts: 'Farida Naqvi and Rohit Chundawat, Class 7 teachers', request: 'invite your child on our history and science trip', message: 'We travel by school coach with six teachers and a nurse. Each child carries a small sketchbook and three questions to answer on the way.' },
    events: { show: true, title: 'Our day, stop by stop', layout: 'spotlight', timer: 'none', items: [
      ['Amber Fort', 'Amer, Jaipur', '09:15', '11:30', 'Gates, courtyards and the mirror hall. The task: sketch one gate and explain how it was defended.'],
      ['Jantar Mantar', 'Near the City Palace, Jaipur', '12:15', '13:15', 'The children read the time from the great stone sundial and check it with a watch.'],
      ['Picnic lunch', 'Ram Niwas Garden, Jaipur', '13:30', '14:15', 'Packed vegetarian lunch, fruit and water from the school kitchen.'],
      ['Albert Hall Museum', 'Ram Niwas Garden, Jaipur', '14:30', '16:00', 'Coins, carpets and pottery. Each group chooses one object to present in class.']
    ].map(([name, venue, start, end, description]) => ({ name, venue, start, end, description, date: '2027-11-19', style: 'classic', tone: 'auto', dressCode: '' })) },
    venue: ['Khejri Lane School, Gate 1', 'Vaishali Nagar, Ajmer, Rajasthan', 'Coach leaves 6:30 AM and is back by 7:30 PM'],
    info: [['dress', 'Uniform', 'Sports uniform, cap and shoes that are good for climbing.'], ['essentials', 'In the bag', 'Water bottle, light jacket, sketchbook, pencil and the ID card.'], ['medical', 'Allergies, medicines', 'Tell us about any allergy when you reply. Hand medicines to the class teacher in a named pouch.'], ['contact', 'On the way', 'Please keep phones at home. We message the class group at every stop, and a teacher’s number is on each ID card.']],
    rsvp: 'Your reply here is your consent for the trip. We will also send a paper slip to sign.', deadline: '2027-11-10', closing: ['Bags packed, eyes open', 'Ask them about the sundial when they come home.', 'The Class 7 teachers']
  }
});
config.demo.gallery = { show: true, title: 'Two of the teachers', items: [{ photo: 'asset:naqvi', caption: 'Farida Naqvi, history, walks fast' }, { photo: 'asset:chundawat', caption: 'Rohit Chundawat, science, has the tickets' }] };
config.assets = {
  naqvi: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
  chundawat: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man with folded arms' }
};
export default config;
