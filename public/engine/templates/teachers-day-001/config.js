import { design } from '../../kit.js';
// Teachers' Day: a roller chart above the blackboard. The guest pulls it down until it catches; it is a flower, labelled the way Class 11 sees a teacher (own.js). School and people are invented.
// Artwork: lit chair and apple made by scripts/art/lit/guru.py, chart and chalk drawn in own.js, with the owner's painted globe. Demo date: Sunday, 5 September 2027.
export const config = design({
  id: 'teachers-day-001', name: 'Chalk Garden', occasion: 'education', for: ['teachers-day'], titleSuffix: 'Teachers’ Day invitation',
  words: { name: 'Class or school name', sub: 'Line below (e.g. invites its teachers)', date: 'Teachers’ Day date', time: 'Starts at' },
  card: { opens: 'Pull the chart down', style: 'Playful', palette: 'light',
    summary: 'A Teachers’ Day invitation: a roller chart waits above the blackboard. Your guest pulls it down until it catches and finds a flower labelled patience, red ink and early mornings.',
    features: ['A classroom chart to pull down', 'Chalk drawings with every tap', 'A soft board with a paper frill', 'Days marked in red ink', 'Coffee, a front-row chair and lunch', 'Photos on brown paper notebooks', 'A sailing boat down the lane', 'A flower for each note', 'The guest’s name on a chair', 'A duster that wipes the board'] },
  fonts: ['Patua One', 'Cabin:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { board: '#22654C', chalk: '#F7F5EC', yellow: '#FFE07A', pink: '#FF9DB9', mint: '#EFF9F2', wood: '#CE8D49' }, coverWide: 'wide.svg',
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'One last chart', sayKick: 'With thanks from', prompt: 'Pull the chart down', label: 'Invitation: Teachers’ Day at school' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The bell rings in', events: 'Today’s timetable', venue: 'Which room', info: 'Notes for our teachers', rsvp: 'Shall we mark you present?' },
  demo: {
    cover: { partnerA: 'Class 11, Boat Lane School', subtitle: 'invites its teachers for Teachers’ Day', heading: 'Thank you, teachers', message: 'You have stood at the board all year. For one morning, please take our seats.', date: '2027-09-05', time: '10:00', city: 'Visakhapatnam' },
    invite: { greeting: 'Respected teachers', hosts: 'The students of Class 11 (demo)', request: 'invite you, and all who have taught here before, to a thank-you morning by', message: 'Teachers’ Day falls on a Sunday this year, so there are no bells and no registers. We have cooked, rehearsed and cleaned the classroom ourselves. You only have to sit down.' },
    events: [['Coffee and a welcome', '10:00', '10:30', 'Filter coffee at the door, and a flower for each of you from the junior classes.'], ['The lesson in reverse', '10:30', '11:45', 'Students teach, teachers answer. Then two songs and a short film of old photographs.'], ['Lunch in the hall', '12:00', '13:30', 'Pulihora, pesarattu, vegetable pulao and payasam, served by Class 11.', 'Whatever is comfortable']],
    venue: ['Boat Lane School, Room 11 A (demo)', 'MVP Colony, Visakhapatnam, Andhra Pradesh', 'First floor, above the library (demo)'],
    info: [['gift', 'No presents', 'Please bring nothing. This one is from us to you.'], ['info', 'Retired teachers', 'You are the guests we most hope to see.'], ['camera', 'Old photographs', 'Send us one from your first year here.'], ['parking', 'Parking', 'The front ground is open for cars and scooters.']],
    rsvp: 'Please reply so we can put your name on a chair.', deadline: '2027-09-01', closing: ['Class dismissed, with love', 'Everything we know how to do, somebody here showed us first.', 'Class 11']
  }
});
config.demo.gallery = { show: true, title: 'The ones who stayed late', items: [{ photo: 'asset:meera', caption: 'Lakshmi ma’am, never raised her voice' }, { photo: 'asset:rao', caption: 'Rao sir, one more example' }] };
config.assets = {
  meera: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman smiling' },
  rao: { src: '/assets/nyotly-birthday/04-adults/man-maroon-suit-b.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
