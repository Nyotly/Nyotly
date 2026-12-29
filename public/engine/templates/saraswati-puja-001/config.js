import { design } from '../../kit.js';
// Saraswati Puja / Basant Panchami: a veena rests on a white lotus beside a mustard field. One touch plucks its strings; the
// four strings flow out across the sky and mustard and palash flowers open along them.
// Art: scripts/art/d_saraswati_puja.py. Vasant Panchami 2027: Thursday 11 February (drikpanchang.com, prokerala.com).
export const config = design({
  id: 'saraswati-puja-001', name: 'Veena in Bloom', occasion: 'puja', for: ['saraswati-puja'], titleSuffix: 'Saraswati Puja invitation',
  words: { name: 'Family, school or club name', sub: 'Line below (e.g. invites you for Saraswati Puja)', date: 'Puja date', time: 'Puja time' },
  card: { opens: 'Run a finger across the veena strings', style: 'Modern', palette: 'light',
    summary: 'Guests run a finger across seven strings that rise from a white lotus, and each one flowers. The words arrive as ink, the day is played on the neck of a veena, and a mustard field holds a flower for every day left.',
    features: ['Seven strings that flower', 'A veena you can play', 'Words that arrive as ink', 'The day on a veena’s frets', 'A mustard field that counts the days', 'Photographs behind yellow silk', 'A bee that shows the way', 'Books to open for the notes', 'A slate with your guest’s name', 'Sa Re Ga Ma on palash flowers', 'Venue with Google Maps', 'RSVP with guest count'] },
  fonts: ['Laila:wght@500;600;700', 'Mulish:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { mustard: '#FFD21F', white: '#FFFDF2', ink: '#1F3F7A', palash: '#E8481A', leaf: '#4F7F2C' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { kickerHi: '॥ ॐ सरस्वत्यै नमः ॥', kicker: 'Basant Panchami', sayKick: 'Saraswati Puja with', prompt: 'Run a finger across the strings', label: 'Invitation: Saraswati Puja on Basant Panchami' },
  music: { mood: 'devotional' },
  titles: { countdown: 'Days until Basant Panchami', events: 'The day, hour by hour', venue: 'Where we meet', info: 'Before you come', rsvp: 'Will you be with us?' },
  demo: {
    cover: { partnerA: 'Swaranjali Music School', subtitle: 'invites you for Saraswati Puja', heading: 'Basant Panchami 2027', message: 'Come in yellow. We offer flowers, place our books and instruments before Maa, and let the youngest write their first letters.', date: '2027-02-11', time: '09:00', city: 'Patna, Bihar' },
    invite: { blessing: '॥ ॐ सरस्वत्यै नमः ॥', greeting: 'Dear parents, students & friends', hosts: 'Meenakshi Jha and the students (demo)', request: 'invite you to our Saraswati Puja', message: 'Bring a book, a pen or your ghungroo. It rests before Maa through the puja, and the first notes we play on it are for her, at the evening baithak.' },
    events: [['Puja & pushpanjali', '09:00', '10:30', 'We offer palash and marigold together. Flowers will be ready at the door.', 'Yellow or white'], ['Vidyarambh', '10:45', '11:45', 'Little ones write their first letters on a slate, with Pandit ji and Meenakshi ma’am.'], ['Prasad & khichdi', '12:00', '13:30', 'Boondi, ber and carrot prasad, then hot khichdi on leaf plates.'], ['Students’ baithak', '17:00', '19:00', 'Short vocal, sitar and tabla pieces, starting with a Saraswati vandana.']],
    venue: ['Swaranjali Music School (demo)', 'Boring Road, Patna, Bihar', 'First floor, above the book shop (demo)'],
    info: [['gift', 'Bring', 'One book or instrument for the blessing.'], ['info', 'First letters', 'Tell us your child’s name. We keep a slate ready.'], ['food', 'Food', 'Vegetarian, no onion or garlic.'], ['parking', 'Parking', 'Two-wheelers inside, cars on the main road.']],
    rsvp: 'Tell us how many will eat with us, and if a child will write their first letters.', deadline: '2027-02-08', closing: ['See you in yellow', 'May this spring bring you a new song and a good book.', 'Meenakshi & everyone at Swaranjali']
  }
});
Object.assign(config.demo, {
  gallery: { show: true, title: 'From last year’s baithak', items: [{ photo: 'asset:girl', caption: 'Flowers for Maa, before the first note' }, { photo: 'asset:gurus', caption: 'Our first teachers, always in the front row' }, { photo: 'asset:kids', caption: 'Two of our youngest singers' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  girl: { src: `${LIB}32-family-moments/family-flowers-girl.webp`, alt: 'A sample photograph of a girl with flowers' },
  gurus: { src: `${LIB}06-seniors/couple-sixties-pastel-e.webp`, alt: 'A sample photograph of two teachers' },
  kids: { src: `${LIB}32-family-moments/family-siblings-hug.webp`, alt: 'A sample photograph of two children' }
};
export default config;
