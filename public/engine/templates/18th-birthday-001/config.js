import { design } from '../../kit.js';
// 18th birthday: a city roof at night, told in neon. The guest bends the light into the 18 with a finger; one cable then lights the page sign by sign (own.js, neon.js).
// Demo date: Saturday 19 June 2027; the cake is cut at midnight, when the birthday starts.
export const config = design({
  id: '18th-birthday-001', name: 'Rooftop Neon', occasion: 'birthday', for: ['18th-birthday'], titleSuffix: '18th birthday invitation',
  words: { name: 'Birthday name', sub: 'Line below (e.g. is officially eighteen)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Draw the 18 in light', style: 'Modern', palette: 'dark',
    summary: 'An 18th birthday invitation: guests draw the 18 with a finger, the glass fills with light, and a sleeping city wakes up sign by sign.',
    features: ['Draw the 18 in light', 'Your name in real bent neon', 'A city that wakes as you scroll', 'One cable that lights every sign', 'A clock of sixty tubes', 'Signs with pull cords for the evening', 'A turning billboard for photographs', 'Notes behind window blinds', 'A lift with directions', 'A plug to answer with'] },
  fonts: ['Tilt Neon', 'Sora:wght@400;600;700'],
  palette: { midnight: '#0D0B2B', hot: '#FF2E88', cyan: '#22E3FF', yellow: '#FFE14A', plum: '#7A2478' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T10:16:00Z',
  live: true,
  opening: { type: 'own', kicker: 'The power is off', prompt: 'Draw the 18', label: 'Invitation: an 18th birthday party' },
  music: { mood: 'festive', optIn: true },
  order: ['cover', 'invite', 'star', 'countdown', 'events', 'gallery', 'venue', 'info', 'family', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Lights on in', events: 'Till midnight', venue: 'Way up', info: 'Across the street', rsvp: 'On the list?' },
  demo: {
    cover: { partnerA: 'Simran', subtitle: 'is officially eighteen', heading: 'One night on the roof', message: 'Eighteen years of being told to come home early. This time home is coming to the party.', date: '2027-06-19', time: '20:30', city: 'Chandigarh' },
    invite: { greeting: 'Dear friends and cousins', hosts: 'Harpreet & Manjit Gill (demo)', request: 'invite you to a rooftop night for the 18th birthday of', message: 'Her birthday starts at midnight, so that is when we cut the cake. Please stay for it.' },
    events: [['Doors and dinner', '20:30', '22:00', 'Kulcha counter, noodles and cold mango shakes under the lights.', 'Black with one bright colour'], ['Dance floor', '22:00', '23:50', 'Half Punjabi, half everything else. Wireless headphones after ten, so the street can sleep.'], ['Midnight cake', '00:00', '00:30', 'Count down from eighteen, in your loudest whisper.', '', '2027-06-20']],
    venue: ['The Gill family rooftop (demo)', 'Sector 35, Chandigarh', 'Lift to the top floor, then one flight up (demo)'],
    info: [['transport', 'Getting home', 'Cars leave together at 12:45 AM. Ask for a seat.'], ['food', 'Food and drinks', 'Vegetarian and chicken. No alcohol.'], ['contact', 'For parents', 'Harpreet and Manjit are there all night.'], ['weather', 'If it rains', 'Same time, one floor down.']],
    rsvp: 'Add your name and one song you will dance to.', deadline: '2027-06-13', closing: ['See you under the sign', 'Come dressed to dance. Leave with a cousin you did not know you had.', 'Simran']
  }
});
Object.assign(config.demo, {
  star: { show: true, title: 'Meet Simran', photo: 'asset:simran', line: 'Eighteen, and still loses every coin toss.', text: '', facts: [{ k: 'Always playing', v: 'Something with a bass line' }, { k: 'Known for', v: 'Leaving last' }, { k: 'First plan as an adult', v: 'Sleeping until noon' }] },
  gallery: { show: true, title: 'Before the lights', items: [{ photo: 'asset:roof', caption: 'The roof, one test run ago' }, { photo: 'asset:friends', caption: 'Half the guest list' }, { photo: 'asset:hug', caption: 'The dance floor, before you' }] }
});
const A = '/assets/nyotly-birthday/';
config.assets = {
  simran: { src: `${A}03-teenagers/teen-girl-denim-e.webp`, alt: 'A sample portrait', w: 247, h: 482 },
  roof: { src: `${A}17-party-scenes/scene-rooftop.webp`, alt: 'A roof set for a party at night', w: 760, h: 334 },
  friends: { src: `${A}23-birthday-moments/moment-group-selfie.webp`, alt: 'Friends taking a selfie', w: 394, h: 225 },
  hug: { src: `${A}17-party-scenes/theme-disco.webp`, alt: 'A dance floor under a mirror ball', w: 501, h: 315 }
};
export default config;
