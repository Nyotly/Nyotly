// The look this design had until 2026-12-30T09:44:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Movie night: a bedsheet on a clothesline, a projector on a stool, mats in the courtyard. One tap: beam, 3-2-1 leader, title on the sheet.
// The film shown is our own picture (a boat, a lantern, a large moon); no real film, studio or character appears.
// Art: scripts/art/d_movie_night.py. No fixed date in the year. Demo: Saturday, 4 December 2027.
export const config = design({
  id: 'movie-night-001', name: 'Bedsheet Cinema', occasion: 'parties', for: ['movie-night'], titleSuffix: 'Movie night invitation',
  words: { name: 'Name of the movie night', sub: 'Line below (e.g. two films, one bedsheet)', date: 'Show date', time: 'Gates open' },
  card: { opens: 'Tap to start the projector', style: 'Playful', palette: 'dark',
    summary: 'A movie night invitation: guests tap the projector, light reaches a bedsheet in the courtyard, the leader counts 3, 2, 1, and the title appears as popcorn jumps.',
    features: ['Start-the-projector opening', 'Original courtyard cinema artwork', 'Ticket-style show times', 'Notes on seating, food and blankets', 'Countdown to the first show', 'Map and directions', 'Guest RSVP', 'Easy evening music'] },
  fonts: ['Limelight', 'Karla:wght@400;500;600;700;800'],
  palette: { night: '#0B2C33', sheet: '#FFF3DA', amber: '#FFC45A', popcorn: '#D9402F', teal: '#1B5E64' },
  look: { foot: 'wide', cover: 'full', cards: 'ticket', count: 'strip', info: 'list' }, coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 370, 1.3], rsvp: { cam: [200, 460, 400], ar: .95 } },
  opening: { act: 'tap', kicker: 'Quiet, please', sayKick: 'Now showing', prompt: 'Tap to start the projector', label: 'Invitation: movie night',
    steps: [[80, 'lamp'], [350, 'three'], [1150, 'two'], [1950, 'one'], [2700, 'film'], [2900, 'pop']], nameAt: 3000, leaveAt: 6600 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'The lamp comes on in', events: 'Show times', venue: 'Where the screen is', info: 'House rules', rsvp: 'Keep a cushion for you?' },
  demo: {
    cover: { partnerA: 'Bedsheet Cinema', subtitle: 'Two films, one very large bedsheet', heading: 'Movie night', message: 'Mats in front, chairs at the back, popcorn in every hand.', date: '2027-12-04', time: '18:00', city: 'Himayatnagar, Hyderabad' },
    invite: { greeting: 'Dear neighbours and friends', hosts: 'Sameer, Pallavi & little Zoya', request: 'have washed the big bedsheet for', message: 'The projector is borrowed, the speakers are ours and the ending is a secret. Come early for a good mat.' },
    events: [['Popcorn and a seat', '18:00', '18:45', 'Butter, masala or caramel. Irani chai is on the side table.'], ['First show', '18:45', '20:30', 'An animated film for the children. Grown-ups may laugh too.'], ['Interval', '20:30', '21:15', 'Mirchi bajji, veg and chicken rolls, double ka meetha.'], ['Late show', '21:15', '23:30', 'An old black and white comedy, with subtitles, so the sound can go low after ten.', 'Socks and a shawl']],
    venue: ['Sri Nilaya courtyard', 'Street 9, Himayatnagar, Hyderabad', 'Blue gate, past the tailor\'s shop'],
    info: [['weather', 'It gets cold', 'December nights are chilly. Bring a blanket to share.'], ['etiquette', 'Phones', 'On silent, face down. No light during the show.'], ['kids', 'Small viewers', 'A quiet room with mattresses is ready upstairs.'], ['parking', 'Vehicles', 'Two-wheelers inside, cars on the main road please.']],
    rsvp: 'Tell us how many are coming. We are counting cushions and corn.', deadline: '2027-12-01', closing: ['Lights off at 6:45', 'If you know someone who always guesses the ending, bring them anyway.', 'Sameer, Pallavi & Zoya']
  }
});
export default config;
