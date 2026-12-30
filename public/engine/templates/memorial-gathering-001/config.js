import { design } from '../../kit.js';
// Memorial gathering: before dawn, one white flower. The guest lowers it to the water with one finger, the rings go out and the light comes up slowly (own.js).
// No religious sign, no countdown, no confetti, nothing that jumps; families add their own prayer in the text. Artwork: lit pieces made by scripts/art/lit/shant.py. Demo date: Sunday 11 July 2027 (no festival).
export const config = design({
  id: 'memorial-gathering-001', name: 'Still Water', occasion: 'personal', for: ['memorial-gathering'], titleSuffix: 'Memorial gathering',
  words: { name: 'Name of the person remembered', sub: 'Line below (e.g. years, or who they were to us)', date: 'Gathering date', time: 'Start time' },
  card: { opens: 'Set a flower on the water', style: 'Minimal', palette: 'pastel',
    summary: 'A quiet memorial or prayer meeting notice: your guest lowers one white flower to still water, the light comes up slowly, and the name appears.',
    features: ['One flower, set on still water', 'Calm, non-religious artwork', 'A plain letter from the family', 'No countdown unless you add it', 'Silence, songs and tea, with timings', 'Photographs in quiet frames', 'The way to the hall', 'Notes on smooth stones', 'A card to write to the family', 'A candle to sit with'] },
  fonts: ['Gilda Display', 'Mulish:wght@400;500;600;700'],
  palette: { mist: '#EDF1F4', white: '#FFFFFF', water: '#8FA6B4', slate: '#34495A', candle: '#FFE3AE' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Before the sun is up', sayKick: 'In loving memory of', prompt: 'Lower the flower to the water', label: 'Notice of a memorial gathering' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { events: 'The morning', venue: 'Where we will gather', info: 'For those attending', family: 'The family', rsvp: 'If you are able to come', contacts: 'To reach the family' },
  demo: {
    cover: { partnerA: 'Nirupama Chakladar', subtitle: '1946 to 2027', heading: 'In loving memory', message: 'Please join us for a prayer meeting and a quiet hour of remembrance.', date: '2027-07-11', time: '10:30', city: 'Kolkata, West Bengal' },
    invite: { blessing: '', greeting: 'Dear family and friends', hosts: 'Rohini, Partha and family (demo)', request: 'invite you to a gathering in memory of our mother', message: 'She taught mathematics for thirty-four years, kept a balcony full of jasmine, and never let anyone leave without tea. We would be grateful for your company.' },
    events: [['Silence and prayers', '10:30', '11:00', 'We begin with two minutes of silence. Each of us may pray in our own way.'], ['Songs and memories', '11:00', '12:00', 'Her favourite songs, sung by her students. Anyone who wishes to may say a few words.'], ['Tea and a simple lunch', '12:00', '13:30', 'Please stay and sit with the family. The food is vegetarian.']],
    venue: ['Lakeside Community Hall (demo)', 'Southern Avenue, Kolkata, West Bengal', 'Ground floor, beside the library (demo)'],
    info: [['dress', 'Clothing', 'White or any quiet colour.'], ['gift', 'Flowers', 'A single flower is enough. We will float them together in a bowl of water.'], ['accessible', 'Seating', 'Chairs for everyone, and a ramp at the side entrance.'], ['contact', 'If you cannot come', 'Please write a memory in your reply. We will read every one.']],
    rsvp: 'A short reply helps us arrange seating. Your thoughts are enough if you cannot travel.', deadline: '2027-07-08', closing: ['Thank you', 'Your kindness has meant a great deal to us in these weeks.', 'Rohini, Partha and family']
  }
});
config.demo.countdown.show = false;   // a memorial is not counted down to; the section can still be switched on in the editor
config.demo.gallery = { show: true, title: 'The family', items: [{ photo: 'asset:rohini', caption: 'Rohini, her daughter' }, { photo: 'asset:partha', caption: 'Partha, her son' }] };
config.assets = {
  rohini: { src: '/assets/nyotly-birthday/04-adults/woman-maroon-saree-b.webp', alt: 'A sample photograph of a woman in a saree' },
  partha: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man' }
};
export default config;
