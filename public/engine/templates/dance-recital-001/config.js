import { design } from '../../kit.js';
// Dance recital: a dancer seen from above, standing still. The guest draws circles round them, the skirt opens like a flower and the stage lights come up (own.js). Artwork: lit pieces made by
// scripts/art/lit/dance.py. Demo date: International Dance Day, 29 April (fixed date; a Thursday in 2027).
export const config = design({
  id: 'dance-recital-001', name: 'Ribbon and Ghungroo', occasion: 'education', for: ['dance-recital'], titleSuffix: 'Dance recital invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. annual dance recital)', date: 'Recital date', time: 'Curtain time' },
  card: { opens: 'Turn the dancer', style: 'Modern', palette: 'festive',
    summary: 'A dance recital invitation: a dancer seen from above, standing still. Your guest draws a circle round them and round again, and the skirt opens like a flower.',
    features: ['A dancer to turn', 'Ankle bells to shake', 'Letter tied with a satin ribbon', 'Days on a metronome', 'A spotlight for every item', 'Photos in a ring of jasmine', 'Footprints to the hall', 'Stage lamps for your notes', 'A costume label with the guest’s name', 'Roses to throw on the stage'] },
  fonts: ['Yeseva One', 'Figtree:wght@400;500;600;700'],
  palette: { aubergine: '#3B1238', plum: '#7A2A5E', coral: '#F2644B', peach: '#FFE1D2', bell: '#E9B244' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Ta thei thei tat', sayKick: 'You are invited to', prompt: 'Draw a circle to turn', label: 'Invitation: school dance recital' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the curtain', events: 'On the stage', venue: 'The auditorium', info: 'For families', rsvp: 'Shall we keep your seats?' },
  demo: {
    cover: { partnerA: 'Taal & Tarang', subtitle: 'The dance recital of Kaveri Vidyalaya', heading: 'Classes 3 to 12 · 84 dancers', message: 'Kathak, Bharatanatyam and contemporary dance, all on one evening, on International Dance Day.', date: '2027-04-29', time: '17:30', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'Dear parents and friends', hosts: 'The dance department, Kaveri Vidyalaya (demo)', request: 'invites you to our annual dance recital', message: 'Your children have practised since January, and through the first weeks of the summer holidays. Please come and clap for every one of them.' },
    events: [['Kathak and Bharatanatyam', '17:30', '18:20', 'Alarippu, a tarana, and first steps by our youngest dancers.'], ['Contemporary and folk', '18:35', '19:25', 'A piece about the monsoon, then a Kolata with sticks.'], ['Teachers’ thank you', '19:25', '19:45', 'Flowers for the gurus and musicians, and one group photo.']],
    venue: ['School auditorium (demo)', 'Jayanagar, Bengaluru, Karnataka', 'Use the side gate near the basketball court (demo)'],
    info: [['info', 'Dancers arrive by 3:30 PM', 'Costume and make-up are done at school. Send hair pins and safety pins.'], ['food', 'Before they dance', 'A light lunch and plenty of water, please.'], ['info', 'Photos', 'No flash during the dances. We will share our pictures with parents only.'], ['parking', 'Parking', 'On the playground, open from 4:45 PM.']],
    rsvp: 'Each family has three seats. Tell us how many you will use.', deadline: '2027-04-24', closing: ['See you in the front rows', 'Doors close at 5:25 PM so the first dancers can begin in silence.', 'Kaveri Vidyalaya dance department']
  }
});
config.demo.gallery = { show: true, title: 'Before the curtain', items: [{ photo: 'asset:guru', caption: 'Guru Meenakshi, who counts out loud' }, { photo: 'asset:tabla', caption: 'Our tabla master, for once not playing' }] };
config.assets = {
  guru: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman in a saree' },
  tabla: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man with folded arms' }
};
export default config;
