// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Book launch: an old teal typewriter in an ivory study. The guest types five keys, s-t-o-r-y; every key prints its letter on the
// sheet. Then the sheet runs out and the finished, bound book rises from the roller with its title on the cover.
// Art: scripts/art/d_book_launch.py. The novel and its author are invented. Demo date: Saturday, 19 June 2027, which is
// Vayanadinam, Kerala's reading day (19 June every year, in memory of P. N. Panicker).
export const config = design({
  id: 'book-launch-001', name: 'The Last Key', occasion: 'entertainment', for: ['book-launch'], titleSuffix: 'Book launch invitation',
  words: { name: 'Title of the book', sub: 'Line below (e.g. a novel by …)', date: 'Launch date', time: 'Launch starts at' },
  card: { opens: 'Type s, t, o, r, y', style: 'Modern', palette: 'light',
    summary: 'A book launch invitation: guests press five typewriter keys, each letter prints on the sheet, and the finished book rises from the roller with its title.',
    features: ['Working typewriter opening', 'Original writer’s desk artwork', 'Reading and signing programme', 'Countdown to publication', 'Notes for readers', 'Venue with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Gloock', 'Special Elite', 'Literata:opsz,wght@7..72,400;7..72,600;7..72,700'],
  palette: { ivory: '#FBF6E9', teal: '#125C5F', ink: '#16262B', terracotta: '#C96F4A', gilt: '#E9D9AE' },
  look: { foot: 'scene', cover: 'card', cards: 'path', count: 'strip', info: 'grid', head: 'left' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 500, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'One word is still missing', sayKick: 'Come to the launch of', prompt: 'Press the five big keys', label: 'Invitation: book launch',
    steps: [[80, 'out'], [650, 'book'], [1500, 'dust']], nameAt: 1800, leaveAt: 5200, bits: { n: 18, cls: 'bl-dust' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'Off the press in', events: 'The evening, in chapters', venue: 'The bookshop', info: 'Reader’s notes', rsvp: 'Shall we save you a copy?', closing: 'To be continued' },
  demo: {
    cover: { partnerA: 'Monsoon Arithmetic', subtitle: 'a novel by Revathi Kurup', heading: 'Chapter one begins', message: 'Three sisters, one leaking house and a summer of sums that will not add up. Come and hear the first pages.', date: '2027-06-19', time: '17:30', city: 'Kochi, Kerala' },
    invite: { greeting: 'Dear reader', hosts: 'Kadalasu Press (demo)', request: 'invites you to the launch of', message: 'We chose 19 June with care. It is Vayanadinam, Kerala’s reading day. Revathi has worked on this book for six years and will read from it for the first time.' },
    events: [['Tea and first copies', '17:30', '18:00', 'Pick up a copy, find a chair and open it anywhere.'], ['The launch', '18:00', '18:20', 'The first copy is opened by Revathi’s school librarian, Leelamma teacher.'], ['Reading & conversation', '18:20', '19:15', 'Revathi reads two chapters and talks with the critic Harish Menon. Your questions are welcome.'], ['Signing', '19:15', '20:15', 'Bring your copy. Old, loved books may also come to say hello.']],
    venue: ['The Paper Boat Bookshop (demo)', 'Fort Kochi, Kerala', 'First floor, above the tea room (demo)'],
    info: [['gift', 'Your copy', 'Signed first editions will be at the counter.'], ['kids', 'Young readers', 'Children are welcome. There is a story corner downstairs.'], ['accessible', 'Easy access', 'A lift at the back door. Ask us and we will open it.'], ['weather', 'June rain', 'It will pour. We have an umbrella stand and hot chai.']],
    rsvp: 'The room holds eighty chairs, so please tell us if you are coming.', deadline: '2027-06-14', closing: ['To be continued', 'Thank you for reading. Every book is only half finished until somebody opens it.', 'Revathi & Kadalasu Press']
  }
});
export default config;
