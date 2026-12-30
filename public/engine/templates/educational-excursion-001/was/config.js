// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Educational excursion: a class-trip passport lies open on a khaki rucksack. The guest taps the rubber stamp; it hops over the
// map and marks the three stops of the day, then the school coach drives the route.
// Art: scripts/art/d_educational_excursion.py. No fixed date in the year; the demo uses Friday, 19 November 2027 (Jaipur day trip).
export const config = design({
  id: 'educational-excursion-001', name: 'Three Stamps', occasion: 'education', for: ['educational-excursion'], titleSuffix: 'Educational excursion invitation',
  words: { name: 'Trip name', sub: 'Line below (e.g. class and school)', date: 'Trip date', time: 'Reporting time' },
  card: { opens: 'Stamp the class trip passport', style: 'Playful', palette: 'light',
    summary: 'A class trip invitation for parents: guests tap a rubber stamp, it marks three stops on a map, and the school coach sets off along the route.',
    features: ['Trip passport opening', 'Original map, stamps and coach', 'Stop-by-stop plan for the day', 'Packing and safety notes', 'Countdown to departure', 'Pick-up point with Google Maps', 'Parent consent reply', 'Cheerful music'] },
  fonts: ['Bitter:wght@600;700;800', 'Work Sans:wght@400;500;600;700'],
  palette: { khaki: '#CDBB78', red: '#C8332B', blue: '#1F4E9E', green: '#1E7A55', ink: '#15305F' },
  look: { foot: 'scene', cover: 'poster', cards: 'path', count: 'strip', info: 'list', head: 'left' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 540, 380], ar: 1 } },
  opening: { act: 'tap', kicker: 'Class trip passport', sayKick: 'Ready to go on', prompt: 'Tap to stamp the map', label: 'Invitation: educational excursion',
    steps: [[430, 'a'], [1060, 'b'], [1690, 'c'], [2250, 'drive']], nameAt: 2150, leaveAt: 6000 },
  music: { mood: 'cheerful' },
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
export default config;
