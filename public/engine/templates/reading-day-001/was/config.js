// The look this design had until 2026-12-30T06:08:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Reading Day: a window seat between bookshelves. Pull the red bookmark ribbon down; letters in Malayalam, Hindi and English rise
// from the open book and the bare tree outside fills with leaves that are pages. Art: scripts/art/d_reading_day.py.
// Demo date: Saturday 19 June 2027, National Reading Day in India (19 June every year), in memory of P. N. Panicker, who built
// Kerala's library movement and died on 19 June 1995. National Reading Month runs from 19 June to 18 July.
export const config = design({
  id: 'reading-day-001', name: 'The Page Tree', occasion: 'education', for: ['reading-day'], titleSuffix: 'Reading Day invitation',
  words: { name: 'Event or school name', sub: 'School name or class', date: 'Reading Day date', time: 'Start time' },
  card: { opens: 'Pull the bookmark ribbon', style: 'Modern', palette: 'light',
    summary: 'A Reading Day invitation: guests pull a red bookmark ribbon, letters fly out of the book, and a bare tree fills with leaves made of pages.',
    features: ['Bookmark ribbon opening', 'Letters in Malayalam, Hindi and English', 'Original page tree artwork', 'Reading sessions with timings', 'Book swap notes', 'School location with Google Maps', 'RSVP for families'] },
  fonts: ['Young Serif', 'Atkinson Hyperlegible:wght@400;700', 'Noto Serif Malayalam:wght@600', 'Tiro Devanagari Hindi'],
  palette: { forest: '#17402F', leaf: '#5FB07A', page: '#FFFFFF', ribbon: '#D8452F', sky: '#9ED8F0' },
  look: { foot: 'scene', cover: 'split', cards: 'list', count: 'line', info: 'grid', head: 'left' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 130, dir: 1 }, kicker: 'A tree is waiting for its leaves', sayKick: 'Find a quiet corner at', prompt: 'Pull the red ribbon down', label: 'Invitation: Reading Day',
    steps: [[80, 'fly'], [700, 'leaf']], nameAt: 2000 },
  music: { mood: 'elegant' },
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
export default config;
