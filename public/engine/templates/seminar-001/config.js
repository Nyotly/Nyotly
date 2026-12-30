import { design } from '../../kit.js';
// Seminar on how a city sounds: the noise of the street stands as a wall of lines. The guest draws it down with one finger until a single bird is left (own.js). Artwork: original NYOTLY drawings,
// in own.js. Demo date: Friday 19 March 2027 (any date works).
export const config = design({
  id: 'seminar-001', name: 'First Word', occasion: 'corporate', for: ['seminar'], titleSuffix: 'Seminar invitation',
  words: { name: 'Seminar title or company name', sub: 'Subject or theme', date: 'Seminar date', time: 'Start time' },
  card: { opens: 'Turn the city down', style: 'Minimal', palette: 'light',
    summary: 'A seminar invitation: horns, drills and pressure cookers, all at once. Your guest draws the noise down with one finger until a single bird is left, and in that quiet the title is spoken.',
    features: ['A city to turn down', 'A street that listens', 'Letter on a speaker’s card', 'Days on a tuning fork', 'A glass that rings for every hour', 'Photos drawn in sound', 'A tram through the rain', 'Paper cups on a string', 'A folded name card for the guest', 'A phone to put away'] },
  fonts: ['Instrument Serif', 'Instrument Sans:wght@400;600;700'],
  palette: { burgundy: '#7E1F38', wine: '#4B0E20', grey: '#ECE9E8', paper: '#FFFFFF', ink: '#2B2527' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Too loud to think', sayKick: 'Now that it is quiet', prompt: 'Draw the noise down', label: 'Invitation to a seminar' },
  music: { mood: 'elegant', optIn: true },
  eyebrows: { events: 'From start to finish' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The first word is in', events: 'How the day runs', venue: 'The hall', info: 'Before you come', rsvp: 'Keep a seat for me' },
  demo: {
    cover: { partnerA: 'Cities That Listen', subtitle: 'A seminar on quieter, kinder streets', heading: 'One-day seminar', message: 'Planners, doctors and shopkeepers share what they hear, and what can be done about it.', date: '2027-03-19', time: '10:00', city: 'Kolkata, West Bengal' },
    invite: { blessing: '', greeting: 'Dear colleague', hosts: 'Alipore Urban Study Circle (demo)', request: 'invites you to a day of short talks and long questions', message: 'Each talk is twenty minutes. The same time again is kept for your questions, so bring a few.' },
    events: [['Opening talk', '10:00', '10:45', 'What a street sounds like at six in the morning. Dr. Madhumita Sanyal.'], ['Three short talks', '11:15', '13:00', 'Hospitals, markets and schools: three places, three small fixes.'], ['Open discussion', '14:00', '15:30', 'Tables of eight, one question each. Every table reports back in two minutes.'], ['Closing notes & tea', '15:45', '16:30', 'A one-page summary to take home, and time to meet the speakers.']],
    venue: ['Gangetic Hall (demo)', 'Alipore, Kolkata, West Bengal', 'Second gate, first floor (demo)'],
    info: [['clock', 'Registration', 'The desk opens at 9:15. Please be seated by 9:50.'], ['food', 'Lunch and tea', 'Vegetarian and fish options. Tell us about allergies.'], ['accessible', 'Easy access', 'Lift, ramp and front-row wheelchair places.'], ['essentials', 'Bring', 'A notebook. Slides will be sent to you afterwards.']],
    rsvp: 'The hall has 120 seats. Please reply so that we can keep one for you.', deadline: '2027-03-12', closing: ['We are all ears', 'Come with a question. Leave with a few people to ask it with.', 'Alipore Urban Study Circle']
  }
});
config.demo.gallery = { show: true, title: 'Two of the speakers', items: [{ photo: 'asset:sanyal', caption: 'Dr. Sanyal, on six in the morning' }, { photo: 'asset:basu', caption: 'Mr. Basu, on one very loud market' }] };
config.assets = {
  sanyal: { src: '/assets/nyotly-birthday/04-adults/woman-gold-saree-laughing-a.webp', alt: 'A sample photograph of a woman in a saree' },
  basu: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man with folded arms' }
};
export default config;
