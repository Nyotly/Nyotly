import { design } from '../../kit.js';
// School annual day: a cardboard cloud on two strings. The guest shakes it from side to side until paper rain falls and cardboard flowers come up (own.js). School and play are invented.
// Artwork: lit cardboard cloud, frog, flowers and children in costume made by scripts/art/lit/natak.py. No fixed date in the year; sample date Saturday, 18 December 2027.
export const config = design({
  id: 'school-annual-day-001', name: 'Paper Theatre', occasion: 'education', for: ['school-annual-day'], titleSuffix: 'School Annual Day invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. your school’s name)', date: 'Annual day date', time: 'Curtain time' },
  card: { opens: 'Shake the cardboard cloud', style: 'Playful', palette: 'light',
    summary: 'A school annual day invitation: a cardboard cloud on two strings. Your guest shakes it from side to side until the paper rain comes down, the flowers come up and a small boy dances.',
    features: ['A cardboard cloud to shake', 'Children dressed as the weather', 'Your words on the back of a painted hill', 'Days in a borrowed bucket', 'A costume rail, a choir, a thunder sheet and tea', 'Photos with a face through the board', 'A frog on his way to the gate', 'Raindrops on threads for your notes', 'A line for the guest on the cast list', 'A curtain that will not stay down'] },
  fonts: ['Lilita One', 'Nunito:wght@400;600;700;800'],
  palette: { sky: '#E6F5FD', cobalt: '#1E4FA8', tomato: '#C92A24', sun: '#FFC52E', ink: '#14264D' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T10:06:00Z',
  opening: { kicker: 'The clouds are cardboard', sayKick: 'Please take your seats for', prompt: 'Shake the cloud side to side', label: 'Invitation: School Annual Day' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { invite: 'Dear parents', countdown: 'Curtain up in', events: 'The evening', venue: 'Find the auditorium', info: 'Notes for parents', rsvp: 'Shall we save your seats?' },
  demo: {
    cover: { partnerA: 'Rang Manch 2027', subtitle: 'The Annual Day of Palash Grove School', heading: 'Our children are on stage', message: 'They have built the sets, learnt the songs and practised for eight weeks. Now they need an audience.', date: '2027-12-18', time: '16:30', city: 'Bhopal, Madhya Pradesh' },
    invite: { greeting: 'Dear parents and grandparents', hosts: 'Principal Meenakshi Shrivastava and the staff', request: 'invite you to our Annual Day', message: 'This year’s show is “The Boy Who Borrowed the Rain”, a musical play by Classes 1 to 8. Every child has a part, on the stage or behind it.' },
    events: [['Children report', '15:00', '15:45', 'Please bring your child in costume to the green room, Gate 2.', 'Costume'], ['Welcome & class awards', '16:30', '17:15', 'A song by the junior choir, the year’s report and prizes for each class.'], ['The musical play', '17:20', '18:50', 'Dance, drama and a live school band. There is a ten-minute interval.'], ['Tea & tasty things', '18:50', '19:30', 'Meet the teachers and take photographs on the set.']],
    venue: ['Palash Grove School Auditorium', 'Arera Colony, Bhopal, Madhya Pradesh', 'Enter by the main gate on the garden side'],
    info: [['info', 'Your seats', 'Please be seated by 4:20 PM. Doors close when the show begins.'], ['kids', 'After the show', 'Collect your child from the class teacher with the ID card.'], ['camera', 'Photographs', 'The school will share pictures with parents only. Please keep the aisles free.'], ['parking', 'Parking', 'On the school football ground, Gate 3.']],
    rsvp: 'Tell us how many of you are coming. We keep up to four seats for each family.', deadline: '2027-12-10', closing: ['See you in the front row', 'Clap loudly. They will be looking for you.', 'All of us at Palash Grove School']
  }
});
config.demo.gallery = { show: true, title: 'Put your face through', items: [{ photo: 'asset:aarav', caption: 'Aarav, who borrowed the rain' }, { photo: 'asset:tara', caption: 'Tara, the sun, most evenings' }] };
config.assets = {
  aarav: { src: '/assets/nyotly-birthday/02-children/boy-curls-chin-b.webp', alt: 'A sample photograph of a boy with curls' },
  tara: { src: '/assets/nyotly-birthday/02-children/girl-sunflowers-hat-d.webp', alt: 'A sample photograph of a girl in a hat' }
};
export default config;
