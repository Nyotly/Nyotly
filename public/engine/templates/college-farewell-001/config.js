import { design } from '../../kit.js';
// College farewell: four years of lecture notes folded into one paper plane. The guest pulls it back and lets go, and the city lights up under it (own.js). College and people are invented.
// Artwork: lit paper plane, cutting glass, pigeon and phone made by scripts/art/lit/chhat.py. No fixed date in the year; sample date Saturday, 22 April 2028.
export const config = design({
  id: 'college-farewell-001', name: 'Last Evening on the Terrace', occasion: 'education', for: ['college-farewell'], titleSuffix: 'College Farewell invitation',
  words: { name: 'Batch or department name', sub: 'Line below (e.g. a farewell by the third years)', date: 'Farewell date', time: 'Starts at' },
  card: { opens: 'Fly the paper plane', style: 'Modern', palette: 'dark',
    summary: 'A college farewell invitation: four years of lecture notes folded into one paper plane. Your guest pulls it back, lets go off the hostel terrace, and the city lights up under it.',
    features: ['A paper plane to fly', 'A terrace with too many switches', 'Your words on a drawing sheet', 'Days on the mess kettle', 'Bun maska, a guitar and kulfi', 'Photos on a phone at three per cent', 'A pair of chappals up the stairs', 'Room locks for your notes', 'The guest’s name taped on a glass', 'Lights that will not go off'] },
  fonts: ['Shrikhand', 'Rubik:wght@400;500;600;700'],
  palette: { night: '#1A1740', peach: '#FFB48A', bulb: '#FFE29A', rose: '#C2405A', teal: '#2B9E95' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T10:23:00Z',
  opening: { kicker: 'Four years of notes', sayKick: 'This one is for', prompt: 'Pull it back, then let go', label: 'Invitation: college farewell' },
  music: { mood: 'romantic', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The kettle goes on in', events: 'Till someone finds the switch', venue: 'Up the stairs', info: 'Before you climb up', rsvp: 'Shall we keep you a glass?' },
  demo: {
    cover: { partnerA: 'The Final Years', subtitle: 'A farewell by the third years, Mechanical', heading: 'College farewell', message: 'Four years, one terrace, and a guitar that never stayed in tune.', date: '2028-04-22', time: '17:45', city: 'Pune, Maharashtra' },
    invite: { greeting: 'Dear seniors', hosts: 'The third years, Karvanda Engineering College', request: 'want one more evening with', message: 'You taught us which mess to avoid, which professor to trust and how to pass Thermodynamics in two nights. Come up before you pack.' },
    events: [['Tea at sunset', '17:45', '19:00', 'Cutting chai, bun maska and the good corner of the parapet.'], ['Open terrace', '19:00', '20:30', 'Songs, a short film from four years of phone videos, and the awards nobody wants.', 'Easy to sit on the floor in'], ['Dinner and the long goodbye', '20:30', '22:30', 'Pav bhaji, tawa pulao and kulfi. Then one song, all together.']],
    venue: ['Hostel 5 terrace, Karvanda Engineering College', 'Shivajinagar, Pune, Maharashtra', 'Take the stairs beside the mess'],
    info: [['essentials', 'Bring', 'One thing you want to leave for a junior.'], ['camera', 'Photos', 'Batch photo at 6:30 PM, before the light goes.'], ['transport', 'Day scholars', 'The college bus leaves at 10:45 PM.'], ['etiquette', 'Be safe', 'Please stay off the parapet and the tank.']],
    rsvp: 'Tell us you are coming, so your award is ready and the tea does not run out.', deadline: '2028-04-17', closing: ['Leave the lights on', 'We will look after the terrace. Come back and check on it.', 'Your juniors, third year Mechanical']
  }
});
config.demo.gallery = { show: true, title: 'Three per cent left', items: [{ photo: 'asset:omkar', caption: 'Omkar: who has the charger' }, { photo: 'asset:ira', caption: 'Ira: on the terrace. Bring tea' }] };
config.assets = {
  omkar: { src: '/assets/nyotly-birthday/03-teenagers/teen-boy-headphones-a.webp', alt: 'A sample photograph of a boy with headphones' },
  ira: { src: '/assets/nyotly-birthday/03-teenagers/teen-girl-floral-d.webp', alt: 'A sample photograph of a girl in a floral top' }
};
export default config;
