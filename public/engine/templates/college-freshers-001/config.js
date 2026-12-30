import { design } from '../../kit.js';
// College freshers' party: a dark hall and one glow stick. The guest bends it until it cracks, it lights up and the rest of the hall answers (own.js). College and people are invented.
// Artwork: lit hands, microphone, headphones and bus made by the scripts in scripts/art/lit; light drawn in own.js and theme.css. Demo date: Saturday, 28 August 2027.
export const config = design({
  id: 'college-freshers-001', name: 'Swipe In', occasion: 'education', for: ['college-freshers'], titleSuffix: 'College Freshers’ Party invitation',
  words: { name: 'Party name', sub: 'Line below (e.g. your department and college)', date: 'Party date', time: 'Gates open at' },
  card: { opens: 'Crack the glow stick', style: 'Bold', palette: 'dark',
    summary: 'A college freshers’ invitation: a dark hall and one glow stick. Your guest bends it until it cracks, it lights up, the rest of the hall answers and the name appears.',
    features: ['A glow stick to crack', 'Raised hands that wave', 'An ID card on a lanyard', 'Days in neon tube', 'Card swap, open mic and a DJ', 'Photos outlined in light', 'A night bus to the gate', 'Wristbands for your house rules', 'A card printed with the guest’s name', 'A turnstile to push'] },
  fonts: ['Unbounded:wght@600;700;800', 'Chakra Petch:wght@400;500;600;700'],
  palette: { acid: '#C8FF00', black: '#0A0C0A', aqua: '#5BFFB0', white: '#F6F9F2', red: '#FF3B3B' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'The hall is dark', sayKick: 'Access granted', prompt: 'Bend it until it cracks', label: 'Invitation: college freshers’ party' },
  music: { mood: 'festive', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Gate opens in', events: 'Set times', venue: 'Drop pin', info: 'House rules', rsvp: 'Get on the list' },
  demo: {
    cover: { partnerA: 'First Swipe', subtitle: 'Freshers’ party, School of Design (demo)', heading: 'College freshers’ party', message: 'Your ID card finally works. Use it for something better than the library.', date: '2027-08-28', time: '18:00', city: 'Hyderabad, Telangana' },
    invite: { greeting: 'Hello, first years', hosts: 'The second years, School of Design, Musi University (demo)', request: 'are throwing you a party called', message: 'You have found the canteen, lost your timetable and learnt four new names. Come and learn the other hundred and twenty.' },
    events: [['Card swap', '18:00', '18:45', 'You get a stranger’s card at the gate. Find them, say hello, swap back.'], ['Open mic, first years only', '18:45', '20:00', 'Two minutes each, only if you want to. Sing, rap or tell us a bad joke.', 'Black, and one neon thing'], ['Lights off, sound on', '20:00', '22:00', 'Student DJs Ayaan and Srilekha, then biryani and double ka meetha.']],
    venue: ['Student Centre, Musi University (demo)', 'Gachibowli, Hyderabad, Telangana', 'Turnstile 3, opposite the workshop (demo)'],
    info: [['etiquette', 'Zero ragging', 'Nobody has to perform or prove anything. National helpline: 1800-180-5522.'], ['info', 'Entry', 'College ID only. No card yet? Bring your fee receipt.'], ['food', 'Food and drink', 'Veg and non-veg dinner. No alcohol, no smoking.'], ['transport', 'Going back', 'Hostel buses from 9:30 PM. The last one leaves at 10:30.']],
    rsvp: 'Put your name down so we can print your card for the swap.', deadline: '2027-08-24', closing: ['See you inside', 'Come alone if you like. You will not leave that way.', 'Second years, School of Design']
  }
});
config.demo.gallery = { show: true, title: 'Who is who', items: [{ photo: 'asset:srilekha', caption: 'Srilekha, second year, decks' }, { photo: 'asset:ayaan', caption: 'Ayaan, second year, also decks' }] };
config.assets = {
  srilekha: { src: '/assets/nyotly-birthday/04-adults/woman-pink-offshoulder-b.webp', alt: 'A sample photograph of a woman smiling' },
  ayaan: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
