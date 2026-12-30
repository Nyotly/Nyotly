import { design } from '../../kit.js';
// Award ceremony: a hand-cut crystal in a dark hall with one beam of light on it. The guest turns it until the light goes through and opens into seven colours (own.js). The Trust and its people are invented.
// Artwork: lit crystal made by scripts/art/lit/kapda.py. Demo date: Saturday, 21 August 2027.
export const config = design({
  id: 'award-ceremony-001', name: 'The Unveiling', occasion: 'corporate', for: ['award-ceremony'], titleSuffix: 'Award ceremony invitation',
  words: { name: 'Name of the award or ceremony', sub: 'Line below (e.g. who is honoured)', date: 'Ceremony date', time: 'Ceremony starts at' },
  card: { opens: 'Turn the crystal', style: 'Refined', palette: 'light',
    summary: 'An award ceremony invitation: a hand-cut crystal in a dark hall, with one beam of light on it. Your guest turns it, the light goes through, opens into seven colours and the name appears.',
    features: ['A crystal that splits the light', 'Seven crystals and who they are for', 'A citation in a silver border', 'Days inside a ring of colour', 'Veena, crystal, lectern and coffee', 'Photos in silver frames', 'A city bus to the hall', 'Silver discs for your notes', 'The guest’s name cut in crystal', 'A hall that stands up'] },
  fonts: ['Marcellus', 'Figtree:wght@400;500;600;700'],
  palette: { silver: '#EFEDF6', violet: '#5B2A9D', velvet: '#35105F', steel: '#8C86A3', white: '#FFFFFF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T07:47:00Z',
  opening: { kicker: 'It only needs the light', sayKick: 'You are invited to', prompt: 'Turn the crystal', label: 'Invitation: award ceremony' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The cover lifts in', events: 'Order of the ceremony', venue: 'The hall', info: 'For our guests', rsvp: 'Will you be with us?', closing: 'With gratitude' },
  demo: {
    cover: { partnerA: 'The Rajat Honours', subtitle: 'for people who quietly serve our city', heading: 'Third year of the awards', message: 'Seven citizens will be honoured this evening: a nurse, a bus driver, a lake warden and four others you may already know.', date: '2027-08-21', time: '17:00', city: 'Mysuru, Karnataka' },
    invite: { greeting: 'Respected guests and friends', hosts: 'The Trustees, Kaveri Citizens Trust (demo)', request: 'request the pleasure of your company at', message: 'The names were suggested by residents and chosen by a jury of five. Each honour is a hand-cut crystal, a citation and a room full of thanks.' },
    events: [['Welcome & lamp lighting', '17:00', '17:20', 'Guests are seated to the sound of the veena.', 'Formal or traditional'], ['The seven honours', '17:20', '18:40', 'A short film, a citation and the award for each honouree.'], ['A few words', '18:40', '19:00', 'Our chief guest and last year’s honourees speak.'], ['High tea', '19:00', '20:00', 'Meet the honourees over filter coffee and Mysore pak.']],
    venue: ['Sampige Hall (demo)', 'Jayalakshmipuram, Mysuru, Karnataka', 'Opposite the lending library (demo)'],
    info: [['clock', 'Seating', 'Please take your seats by 4:50 PM. Doors close during citations.'], ['etiquette', 'Phones', 'Kindly keep phones silent. Our photographer will share every picture.'], ['accessible', 'Easy access', 'Ramp, front-row wheelchair places and a sign language interpreter.'], ['parking', 'Parking', 'In the school ground next door, free for guests.']],
    rsvp: 'Please reply so that we can keep a seat in your name.', deadline: '2027-08-14', closing: ['With gratitude', 'An award means more when the hall is full. Thank you for coming to clap.', 'Kaveri Citizens Trust']
  }
});
config.demo.gallery = { show: true, title: 'Last year', items: [{ photo: 'asset:savitri', caption: 'Sister Savitri, thirty-one years of nights' }, { photo: 'asset:basavaraj', caption: 'Basavaraj, never left a stop early' }] };
config.assets = {
  savitri: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman smiling' },
  basavaraj: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man with folded arms' }
};
export default config;
