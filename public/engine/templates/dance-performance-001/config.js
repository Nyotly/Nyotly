import { design } from '../../kit.js';
// Dance performance: a needle and a red thread. The guest brings the thread to the eye; it runs through, widens into eleven metres of ribbon and the name appears (own.js). "Dhaaga" is Hindi for thread. The company, the dancer and the hall are invented.
// Artwork: lit needle, tin, kite and bells made by scripts/art/lit/kala.py and kapda.py. Demo date: Saturday, 21 August 2027.
export const config = design({
  id: 'dance-performance-001', name: 'One Ribbon', occasion: 'entertainment', for: ['dance-performance'], titleSuffix: 'Dance Performance invitation',
  words: { name: 'Dancer’s or show’s name', sub: 'Line below (e.g. the form, the dancer or guru)', date: 'Performance date', time: 'Curtain at' },
  card: { opens: 'Thread the needle', style: 'Luxury', palette: 'royal',
    summary: 'A dance performance invitation: a needle and a loose red thread. Your guest brings the thread to the eye, it runs through, widens into a long silk ribbon across the stage and the name appears.',
    features: ['A thread that turns into a ribbon', 'A ribbon that follows the finger', 'A sewing tin for your words', 'Days in running stitch', 'Tea, knot, kite and ankle bells', 'Photos wrapped in ribbon', 'A kite that flies to the hall', 'Buttons for your notes', 'The guest’s name on the ribbon', 'A piece of thread to keep'] },
  fonts: ['Gloock', 'Albert Sans:wght@400;500;600;700'],
  palette: { crimson: '#C3142F', wine: '#8F0F22', black: '#120609', cream: '#FFF3E0', rose: '#F0968F' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T07:47:00Z',
  opening: { kicker: 'One end is loose', sayKick: 'An evening of dance', prompt: 'Bring the thread to the needle', label: 'Invitation: dance performance' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The curtain rises in', events: 'The evening, in order', venue: 'The hall', info: 'For the audience', rsvp: 'Shall we keep your seat?' },
  demo: {
    cover: { partnerA: 'Dhaaga', subtitle: 'a solo by Shreyoshi Nandi (demo)', heading: 'One dancer, one thread, seventy minutes', message: 'A new work about the things that tie us, from a mother’s sewing box to a kite string.', date: '2027-08-21', time: '18:30', city: 'Kolkata, West Bengal' },
    invite: { greeting: 'Dear friends of the stage', hosts: 'The Lalmati Dance Company (demo)', request: 'invites you to the first performance of', message: 'Choreographed with her guru, Smt. Madhuchhanda Pal. Live music by Ritwik Hazra on sarod, Tamal Sardar on pakhawaj and Anwesha Dutta, voice.' },
    events: [['Doors and tea', '17:45', '18:25', 'Tea in the foyer. Please be seated by the second bell.'], ['Part one: Knot', '18:30', '19:05', 'Slow, close to the floor, with voice alone.'], ['Part two: Kite', '19:20', '19:55', 'The full ensemble plays. The ribbon is eleven metres long.'], ['Meet the dancer', '20:00', '20:30', 'Questions, photographs and sandesh in the foyer.']],
    venue: ['Lalmati Auditorium (demo)', 'Southern Avenue, Kolkata, West Bengal', 'Beside the lake gate (demo)'],
    info: [['clock', 'Latecomers', 'You can enter in the interval at 7:05 PM.'], ['camera', 'No flash, no filming', 'It is dark, and she dances close to the edge.'], ['kids', 'Children', 'Welcome from age six.'], ['accessible', 'Step-free seats', 'Row A has a ramp. Tell us in your reply.']],
    rsvp: 'The hall has 180 seats. Tell us how many to hold for you.', deadline: '2027-08-16', closing: ['Until the curtain rises', 'Every guest goes home with a short piece of the thread.', 'Shreyoshi & Lalmati']
  }
});
config.demo.gallery = { show: true, title: 'On either end', items: [{ photo: 'asset:shreyoshi', caption: 'Shreyoshi, who holds one end' }, { photo: 'asset:ritwik', caption: 'Ritwik, who plays the other' }] };
config.assets = {
  shreyoshi: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
  ritwik: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man with folded arms' }
};
export default config;
