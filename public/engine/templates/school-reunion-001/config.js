import { design } from '../../kit.js';
// School reunion: the brass gong outside the staff room. The guest swings the mallet three times, the long bell, and the class comes running back (own.js). School and names are invented.
// Artwork: lit pieces made by scripts/art/lit/school.py. No fixed date in the year. Demo: Sunday, 23 May 2027 (summer holidays).
export const config = design({
  id: 'school-reunion-001', name: 'What Is in the Tiffin', occasion: 'parties', for: ['school-reunion'], titleSuffix: 'School reunion invitation',
  words: { name: 'Class or batch name', sub: 'Line below (e.g. the batch of 2009, all grown up)', date: 'Reunion date', time: 'Starts at' },
  card: { opens: 'Ring the long bell', style: 'Playful', palette: 'light',
    summary: 'A school reunion invitation: the brass gong still hangs outside the staff room. Your guest swings the mallet three times, the long bell, and the class comes running back.',
    features: ['A brass gong to ring', 'Your old desk, with everything still inside', 'Answer sheet marked in red', 'Days on an abacus', 'Register, flask, tiffin and top', 'Photos in the geometry box', 'The way there by bicycle', 'Four bottles of ink for your notes', 'A notebook with the guest’s own label', 'One last game of marbles'] },
  fonts: ['Londrina Solid:wght@400;900', 'Nunito Sans:wght@400;600;700;800'],
  palette: { navy: '#16305C', blue: '#2F5FA8', steel: '#C9D2DA', ribbon: '#B52A41', chalk: '#F5C945' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T05:46:00Z',
  opening: { kicker: 'Last period', sayKick: 'The bell has rung for', prompt: 'Swing the mallet', label: 'Invitation: school reunion' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The bell rings in', events: 'The day\'s timetable', venue: 'Same gate', info: 'Diary notes', rsvp: 'Present or absent?' },
  demo: {
    cover: { partnerA: 'Section 10-B', subtitle: 'The batch of 2009, all grown up', heading: 'School reunion', message: 'Same classroom, same benches. This time you may eat in class.', date: '2027-05-23', time: '10:00', city: 'R.S. Puram, Coimbatore' },
    invite: { greeting: 'Dear classmate', hosts: 'Kavin, Yazhini, Shabana & Prakash (demo)', request: 'have asked the watchman to open the gate for', message: 'Our class teacher, Vasantha Miss, will take attendance at ten. She remembers who used to answer for whom.' },
    events: [['Attendance', '10:00', '10:30', 'Sit where you sat in tenth standard. Filter coffee at the back.'], ['A walk around school', '10:30', '12:00', 'The lab, the library, the neem tree, and the wall we painted.'], ['Lunch break', '12:30', '14:00', 'Bring one tiffin box to share. Meals on banana leaf for everyone as well.', 'Something in blue or white'], ['Games period', '14:30', '16:30', 'Marbles, tops, throwball and a slow cycle race. Prizes are pencils.']],
    venue: ['Vaigarai Higher Secondary School (demo)', 'R.S. Puram, Coimbatore, Tamil Nadu', 'Enter by the small gate near the playground'],
    info: [['camera', 'Class photo', 'Bring your copy of the 2009 photo. We will take it again at noon.'], ['kids', 'Children', 'Very welcome. The games period is really for them.'], ['stay', 'Coming from far', 'Prakash has held ten rooms nearby until 10 May.'], ['gift', 'For the library', 'One book each, please, with your name and batch inside.']],
    rsvp: 'Say present, and tell us how many tiffins are coming with you.', deadline: '2027-05-14', closing: ['Do not be late', 'Four of us are still missing from the list. If you have their numbers, please pass this on.', 'Your class leaders, 10-B']
  }
});
config.demo.gallery = { show: true, title: 'In the geometry box', items: [{ photo: 'asset:yazhini', caption: 'Yazhini, first bench. Always' }, { photo: 'asset:prakash', caption: 'Prakash, last bench. Also always' }] };
config.assets = {
  yazhini: { src: '/assets/nyotly-birthday/04-adults/woman-maroon-saree-b.webp', alt: 'A sample photograph of a woman in a saree' },
  prakash: { src: '/assets/nyotly-birthday/04-adults/man-maroon-suit-b.webp', alt: 'A sample photograph of a man in a suit' }
};
export default config;
