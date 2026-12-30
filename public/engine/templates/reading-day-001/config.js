import { design } from '../../kit.js';
// Reading Day: a book whose pages were never cut. The guest runs a paper knife up the folded edge, the page falls open and small paper leaves fly out, with letters in Malayalam, Hindi and English (own.js).
// Artwork: lit pieces made by scripts/art/lit/pustak.py. Demo date: Saturday 19 June 2027, National Reading Day in India (19 June every year), in memory of P. N. Panicker, who built Kerala's library movement.
export const config = design({
  id: 'reading-day-001', name: 'The Page Tree', occasion: 'education', for: ['reading-day'], titleSuffix: 'Reading Day invitation',
  words: { name: 'Event or school name', sub: 'School name or class', date: 'Reading Day date', time: 'Start time' },
  card: { opens: 'Cut the page open', style: 'Storybook', palette: 'light',
    summary: 'A Reading Day invitation: a book whose pages were never cut. Your guest runs a paper knife up the edge, the page falls open, and paper leaves fly out with letters in Malayalam, Hindi and English.',
    features: ['Uncut pages and a paper knife', 'A tree with pages for leaves', 'A letter in a library pocket', 'Days as page numbers', 'Armchair, pop-up boat and book swap', 'Photos under a sheet of tissue', 'A red umbrella in the June rain', 'Paper boats for your notes', 'A bookplate with the guest’s name', 'An owl who wants one more chapter'] },
  fonts: ['Young Serif', 'Atkinson Hyperlegible:wght@400;700', 'Noto Serif Malayalam:wght@600', 'Tiro Devanagari Hindi'],
  palette: { forest: '#17402F', leaf: '#5FB07A', page: '#FFFFFF', ribbon: '#D8452F', sky: '#9ED8F0' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T06:08:00Z',
  opening: { kicker: 'Nobody has read this one', sayKick: 'Find a quiet corner at', prompt: 'Slide the knife up', label: 'Invitation: Reading Day' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Pages to turn until then', events: 'Contents', venue: 'Find the library', info: 'Margin notes', rsvp: 'Shall we keep you a seat?' },
  demo: {
    cover: { partnerA: 'Reading Day 2027', subtitle: 'Kayal View Public School (demo)', heading: 'One school, one quiet hour', message: 'Parents, children and teachers will sit down together and read. Phones will rest in a basket at the door.', date: '2027-06-19', time: '10:00', city: 'Kochi, Kerala' },
    invite: { blessing: '', greeting: 'Dear readers', hosts: 'Anitha Varghese, School Librarian (demo)', request: 'invites you to spend a morning with us on', message: 'National Reading Day remembers P. N. Panicker, who helped bring a library to village after village in Kerala. We remember him by reading.' },
    events: [['The quiet hour', '10:00', '11:00', 'Choose any book, any language, any corner. Everyone reads, even the principal.'], ['Read to me', '11:10', '11:50', 'Class 7 reads aloud to Class 1, in Malayalam and English.'], ['The book swap', '12:00', '12:45', 'Bring one book you have finished. Take one that is new to you.']],
    venue: ['Kayal View School Library (demo)', 'Thevara, Kochi, Kerala', 'Behind the main courtyard'],
    info: [['gift', 'For the swap', 'One clean children’s book, with your child’s name inside.'], ['weather', 'It may pour', 'June is June. The covered walk leads from the gate to the library.'], ['food', 'Tea break', 'Tea and banana chips outside the library, never inside.'], ['kids', 'Little ones', 'Picture books and mats are ready in the corner room.']],
    rsvp: 'Tell us how many readers to expect, and the last book you loved.', deadline: '2027-06-14', closing: ['To be continued, by you', 'Reading Month goes on until 18 July. The library card is free.', 'Anitha and the library team']
  }
});
config.demo.gallery = { show: true, title: 'Three good readers', items: [{ photo: 'asset:anitha', caption: 'Anitha Miss, who knows every shelf' }, { photo: 'asset:biju', caption: 'Biju Sir, on his fourth detective novel' }] };
config.assets = {
  anitha: { src: '/assets/nyotly-birthday/04-adults/woman-gold-saree-laughing-a.webp', alt: 'A sample photograph of a woman laughing' },
  biju: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
