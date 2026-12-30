import { design } from '../../kit.js';
// Annual Sports Meet: a running shoe on the starting block and a loud quiet. The guest holds a finger down (set...) and lets go: the floodlights come up and the lanes fly past (own.js).
// Artwork: lit running shoe from scripts/art/lit; the rest is drawn in own.js. No fixed day; sample dates Friday 10 and Saturday 11 December 2027.
export const config = design({
  id: 'annual-sports-meet-001', name: 'Light the Cauldron', occasion: 'education', for: ['annual-sports-meet'], titleSuffix: 'Annual Sports Meet invitation',
  words: { name: 'Event or school name', sub: 'School name and classes', date: 'First day of the meet', time: 'Start time' },
  card: { opens: 'Hold, then let go', style: 'Modern', palette: 'dark',
    summary: 'A Sports Meet invitation for older students: a running shoe on the starting block. Your guest holds, waits for the set, lets go, and the whole stadium lights up.',
    features: ['A start to hold and release', 'Floodlights to switch on', 'A runner lapping your words', 'Days on the stopwatch', 'House flags, hurdles, shot put and a relay change', 'Photos at the photo finish', 'A warm-up run to Gate 2', 'Water bottles for your notes', 'The guest’s name in lane four', 'A high jump bar to raise'] },
  fonts: ['Teko:wght@500;600', 'Archivo:wght@400;600;700'],
  palette: { ink: '#0E1430', night: '#26347A', flame: '#FF7A1A', track: '#C2480F', light: '#FFF1CF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Quiet, please', sayKick: 'Take your seats for the', prompt: 'Hold, then let go', label: 'Invitation: Annual Sports Meet' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'To the starting gun', events: 'Order of events', venue: 'The ground', info: 'For spectators', rsvp: 'Shall we hold your seats?' },
  demo: {
    cover: { partnerA: 'Annual Sports Meet 2027', subtitle: 'Sabar Ridge Senior School', heading: 'Athletics, Classes 8 to 12', message: 'Two evenings of track and field, 214 athletes, and one relay that nobody wants to miss.', date: '2027-12-10', time: '16:30', city: 'Ahmedabad, Gujarat' },
    invite: { blessing: '', greeting: 'Dear parents and alumni', hosts: 'Coach Imran Shaikh and the student sports council', request: 'invite you to the stands for the', message: 'Our athletes have trained since July, most mornings before class. They run faster when somebody they know is shouting.' },
    events: [['March past and torch', '16:30', '17:15', 'Four houses march in. Last year’s champion lights the cauldron.'], ['Sprints and jumps', '17:30', '20:00', '100 m, 200 m, hurdles, long jump and high jump: heats and finals.'], ['Middle distance and throws', '16:30', '18:45', '800 m, 1500 m, shot put and discus.', '', '2027-12-11'], ['4 × 400 m relay and medals', '19:00', '20:15', 'The house relay, then the medals and the trophy.', '', '2027-12-11']],
    venue: ['Sabar Ridge Athletics Ground', 'Bopal, Ahmedabad, Gujarat', 'Spectators enter by Gate 2'],
    info: [['clock', 'Seats', 'Stands open at 4 PM. The first two rows are for elders and anyone who cannot climb steps.'], ['weather', 'Cool after sunset', 'Bring a light jacket for the evening.'], ['medical', 'First aid', 'A doctor and an ambulance stay beside the finish line.'], ['parking', 'Parking', 'In the back field. The school lane is kept clear for buses.']],
    rsvp: 'Tell us how many seats you need and on which evening.', deadline: '2027-12-04', closing: ['On your marks', 'We will keep the lights on for you.', 'The Student Sports Council']
  }
});
config.demo.gallery = { show: true, title: 'Photo finish', items: [{ photo: 'asset:arav', caption: 'Arav, 100 m, up before the sun since July' }, { photo: 'asset:zara', caption: 'Zara, last leg of the relay' }] };
config.assets = {
  arav: { src: '/assets/nyotly-birthday/03-teenagers/teen-boy-black-hoodie-d.webp', alt: 'A sample photograph of a boy in a black hoodie' },
  zara: { src: '/assets/nyotly-birthday/03-teenagers/teen-girl-pink-peace-d.webp', alt: 'A sample photograph of a girl making a peace sign' }
};
export default config;
