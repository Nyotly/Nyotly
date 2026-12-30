// The look this design had until 2026-12-30T05:04:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// School book fair: a full teal bookshelf. One tap slides a brick-red book off the shelf; it opens on the table and a paper
// pop-up town stands up from its pages. The first screen of the page is Book Street, where the houses are books.
// Art: scripts/art/d_book_fair.py. The demo opens on World Book Day, Friday, 23 April 2027 (23 April every year, UNESCO).
export const config = design({
  id: 'book-fair-001', name: 'Pop-Up Town', occasion: 'education', for: ['book-fair'], titleSuffix: 'Book Fair invitation',
  words: { name: 'Fair or school name', sub: 'Line below (e.g. your school’s name)', date: 'First day of the fair', time: 'Opens at' },
  card: { opens: 'Pull a book, meet a town', style: 'Playful', palette: 'light',
    summary: 'A book fair invitation: guests tap a red book on a full shelf, it opens on the table, and a paper pop-up town rises from its pages.',
    features: ['Pop-up book opening', 'Original paper town and Book Street', 'Fair hours, author hour and book swap', 'Notes for parents', 'Countdown to the fair', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Young Serif', 'Mulish:wght@400;600;700;800'],
  palette: { teal: '#12807C', brick: '#C4512D', paper: '#FFFDF6', mustard: '#F4B73B', ink: '#0C3B40' },
  look: { foot: 'scene', cover: 'split', cards: 'list', count: 'line', info: 'chips', side: 'right' },
  live: true, acts: { leave: [200, 520, 2.4], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'School book fair', sayKick: 'Open a book, find', prompt: 'Tap to pull the book', label: 'Invitation: school book fair',
    steps: [[950, 'open'], [1450, 'up'], [2050, 'sky']], nameAt: 2250, leaveAt: 6000 },
  music: { mood: 'cheerful' },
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
export default config;
