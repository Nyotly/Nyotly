import { design } from '../../kit.js';
// School book fair: a dark library and a ladder on wheels. The guest rolls it along the shelves, its lamp finds one gold spine and that is the book (own.js). Artwork: lit pieces made by
// scripts/art/lit/bookfair.py. The demo opens on World Book Day, Friday, 23 April 2027 (23 April every year, UNESCO).
export const config = design({
  id: 'book-fair-001', name: 'Pop-Up Town', occasion: 'education', for: ['book-fair'], titleSuffix: 'Book Fair invitation',
  words: { name: 'Fair or school name', sub: 'Line below (e.g. your school’s name)', date: 'First day of the fair', time: 'Opens at' },
  card: { opens: 'Roll the library ladder', style: 'Playful', palette: 'light',
    summary: 'A book fair invitation: a library after hours and a ladder on wheels. Your guest rolls it along the shelves until its lamp finds one gold spine, and the book comes out.',
    features: ['A library ladder to roll', 'A cat asleep on the books', 'Letter in a library card pocket', 'Days with a date stamp', 'A book that opens for every item', 'Photos on dust jackets', 'A yellow taxi past the bridge', 'Bookmarks to pull for your notes', 'A bookplate with the guest’s name', 'A reading lamp with a chain'] },
  fonts: ['Young Serif', 'Mulish:wght@400;600;700;800'],
  palette: { teal: '#12807C', brick: '#C4512D', paper: '#FFFDF6', mustard: '#F4B73B', ink: '#0C3B40' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T05:04:00Z',
  opening: { kicker: 'School book fair', sayKick: 'Open a book, find', prompt: 'Roll the ladder along', label: 'Invitation: school book fair' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The first page turns in', events: 'Contents', venue: 'Find Book Street', info: 'Before you browse', rsvp: 'Shall we expect you?' },
  demo: {
    cover: { partnerA: 'Book Street', subtitle: 'Book fair, Shiuli Lane School (demo)', heading: '23 to 25 April 2027', message: 'Four thousand books, a story corner and one very long table for reading. Come with a bag.', date: '2027-04-23', time: '10:00', city: 'Kolkata, West Bengal' },
    invite: { greeting: 'Dear parents and young readers', hosts: 'Paromita Sengupta, Librarian (demo)', request: 'invites you to our school book fair', message: 'We open on World Book Day and stay open all weekend. There are books in Bangla, English and Hindi, for ages two to sixteen, and for you.' },
    events: [['The fair opens', '10:00', '17:00', 'Twelve bookshops and publishers under shade in the school courtyard. Open all three days.'], ['Author hour', '11:30', '12:30', 'A children’s writer reads a new story and signs copies.', '', '2027-04-24'], ['Bring one, take one', '10:30', '13:00', 'Swap a book you have finished for one you have not.', '', '2027-04-25']],
    venue: ['Shiuli Lane School, Courtyard (demo)', 'Ballygunge, Kolkata, West Bengal', 'Entry from the library side (demo)'],
    info: [['essentials', 'Bring a bag', 'We do not give plastic bags. Cloth bags are at the door.'], ['gift', 'Book coupons', 'Every child gets one coupon from the class teacher.'], ['kids', 'Story corner', 'Children under six can listen to a story every hour.'], ['food', 'Snack table', 'Jhalmuri, fruit, lemonade and drinking water. Away from the books, please.']],
    rsvp: 'Entry is free. Tell us how many are coming, so there are enough coupons and chairs.', deadline: '2027-04-19', closing: ['Save us a chapter', 'Stay as long as you like. Nobody will ask you to close the book.', 'The library team, Shiuli Lane School']
  }
});
config.demo.gallery = { show: true, title: 'About the author', items: [{ photo: 'asset:paromita', caption: 'Paromita di, who knows where it is' }, { photo: 'asset:writer', caption: 'The author, reading the funny part' }] };
config.assets = {
  paromita: { src: '/assets/nyotly-birthday/04-adults/woman-maroon-saree-b.webp', alt: 'A sample photograph of a woman in a saree' },
  writer: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
