import { design } from '../../kit.js';
// Grandparents' Day: a wooden radio between two stations. The guest slides the needle until the hiss clears and a song comes in (own.js). School and children are invented.
// Artwork: lit radio, sweater, muffler and toffees made by scripts/art/lit/guru.py. Demo date: Sunday, 12 September 2027.
export const config = design({
  id: 'grandparents-day-001', name: 'Songs on the Old Radio', occasion: 'education', for: ['grandparents-day'], titleSuffix: 'Grandparents’ Day invitation',
  words: { name: 'School or class name', sub: 'Line below (e.g. Grandparents’ Day)', date: 'Grandparents’ Day date', time: 'Starts at' },
  card: { opens: 'Find the station', style: 'Warm', palette: 'light',
    summary: 'A Grandparents’ Day invitation: an old wooden radio sits between two stations. Your guest slides the needle along the dial, the hiss clears, a song comes in and the school’s name appears.',
    features: ['A radio dial to tune', 'Two chairs that rock', 'A note with a crochet edge', 'Days knitted into a sweater', 'Songs, story chairs and tea', 'Photos that clear through spectacles', 'An old white car up the hill', 'Toffees for your notes', 'The guest’s name on a muffler', 'A top to spin'] },
  fonts: ['Caprasimo', 'Albert Sans:wght@400;500;600;700'],
  palette: { mustard: '#F6C34E', berry: '#8C1D40', teal: '#17727A', cream: '#FFF6E0', walnut: '#A65A2A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T07:29:00Z',
  opening: { kicker: 'A song you know', sayKick: 'Dada, Dadi, Nana, Nani, come to', prompt: 'Slide the needle to the red dot', label: 'Invitation: Grandparents’ Day at school' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'We are counting', events: 'Songs, stories & tea', venue: 'The way to school', info: 'For your comfort', rsvp: 'Shall we save your chair?' },
  demo: {
    cover: { partnerA: 'Deodar Valley School', subtitle: 'Grandparents’ Day', heading: 'A morning with our elders', message: 'We have learnt your favourite songs. Come and tell us where we go wrong.', date: '2027-09-12', time: '10:30', city: 'Dehradun, Uttarakhand' },
    invite: { greeting: 'Dear Dada, Dadi, Nana and Nani', hosts: 'The children of Classes 1 to 5 (demo)', request: 'invite you to Grandparents’ Day at', message: 'You know the best stories, the oldest jokes and how to mend almost anything. For one morning, please be our teachers. We will carry your bag and find your spectacles.' },
    events: [['Old songs, young voices', '10:30', '11:10', 'The junior choir sings film songs from the 1950s and 60s. Please sing along.'], ['Story chairs', '11:15', '12:00', 'Sit with a small group and tell us about your own school days.'], ['Tea & carrom', '12:00', '13:00', 'Ginger tea, less sweet if you like, with dhokla, fruit and biscuits.']],
    venue: ['Deodar Valley School (demo)', 'Rajpur Road, Dehradun, Uttarakhand', 'Car drop is right at the hall door (demo)'],
    info: [['accessible', 'No stairs', 'Hall and washrooms are on the ground floor. Wheelchairs at the gate.'], ['medical', 'Nurse on duty', 'Beside the stage, all morning.'], ['camera', 'Bring a photo', 'One from your school days, for our wall.'], ['transport', 'Need a lift?', 'Tell us, and the school van will come for you.']],
    rsvp: 'Reply here, or ask your grandchild to do it for you. Every guest gets a chair with a cushion.', deadline: '2027-09-08', closing: ['We will be at the gate', 'Come early, stay for tea, and bring that story we like.', 'Your grandchildren']
  }
});
config.demo.gallery = { show: true, title: 'Our favourite people', items: [{ photo: 'asset:naniji', caption: 'Nani, knows every song' }, { photo: 'asset:nanaji', caption: 'Nana, knows every shortcut' }] };
config.assets = {
  naniji: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman smiling' },
  nanaji: { src: '/assets/nyotly-birthday/04-adults/man-maroon-suit-b.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
