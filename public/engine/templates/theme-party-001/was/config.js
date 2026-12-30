// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Theme party: a hand-painted 1970s Hindi film poster with an invented star. One tap tears it down the middle; behind it are rays, a film camera
// and platform boots. No real film, actor or song. Art: scripts/art/d_theme_party.py. Demo date: Saturday 3 April 2027 (free choice).
export const config = design({
  id: 'theme-party-001', name: 'Superhit', occasion: 'parties', for: ['theme-party'], titleSuffix: 'Theme party invitation', single: true,
  words: { name: 'Party name or host', sub: 'The theme in one line', date: 'Party date', time: 'Start time' },
  card: { opens: 'Tap the film poster', style: 'Playful', palette: 'festive',
    summary: 'A retro film party invitation: guests tap a hand-painted seventies poster, it tears in two, and a film camera appears in spinning rays.',
    features: ['Tearing poster opening', 'Original seventies poster artwork', 'What to wear for the theme', 'Evening in three reels', 'Countdown to first show', 'Google Maps venue', 'Guest RSVP'] },
  fonts: ['Chango', 'Familjen Grotesk:wght@400;500;600;700'],
  palette: { orange: '#FF7A1A', mango: '#FFB52E', purple: '#4B148F', lime: '#C6F032', pink: '#FF4F8B' },
  look: { foot: 'scene', cover: 'split', cards: 'panel', count: 'tiles', info: 'notes', head: 'badge', side: 'right' },
  live: true, acts: { leave: [200, 480, 2.4], rsvp: { cam: [200, 480, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Now showing', sayKick: 'First day, first show', prompt: 'Tap to tear the poster', label: 'Invitation: a seventies film party',
    steps: [[60, 'tear'], [420, 'roll'], [900, 'pop']], nameAt: 1300, leaveAt: 4800 },
  music: { mood: 'festive' },
  titles: { countdown: 'First show in', events: 'Three reels', venue: 'The picture house', info: 'How to dress', rsvp: 'House full?' },
  demo: {
    cover: { partnerA: 'Superhit Saturday', subtitle: 'a seventies Hindi film party', heading: 'Tanvi and Harsh present', message: 'Big collars, bigger glasses, and a dance floor that forgives everything. Come as somebody from 1975.', date: '2027-04-03', time: '19:30', city: 'Jaipur, Rajasthan' },
    invite: { greeting: 'Ladies, gentlemen and villains', hosts: 'Tanvi & Harsh Mathur (demo)', request: 'have cast you in', message: 'There is no script. There is a costume trunk by the door for anyone who comes straight from work.' },
    events: [['Reel one: entry scene', '19:30', '20:30', 'Walk in slowly. There is a wind machine and somebody with a camera.', 'Bell-bottoms, polka dots, large sunglasses'], ['Reel two: dinner', '20:30', '21:45', 'Mirchi vada, pyaaz kachori, laal maas, gatte ki sabzi and cold kulfi.'], ['Reel three: song and dance', '21:45', '23:45', 'Only songs from 1970 to 1979, in the hall with the doors shut after ten. Best costume wins a very shiny trophy.']],
    venue: ['Mathur haveli courtyard (demo)', 'C-Scheme, Jaipur, Rajasthan', 'Look for the hand-painted board (demo)'],
    info: [['dress', 'The hero', 'Wide collar, scarf at the neck, sideburns if you can.'], ['dress', 'The heroine', 'Polka dots, winged eyeliner, hair as tall as it will go.'], ['dress', 'The villain', 'White suit, gold chain and one suspicious briefcase.'], ['info', 'No costume?', 'Come anyway. The trunk by the door has moustaches.']],
    rsvp: 'Tell us how many are coming, and who they are playing.', deadline: '2027-03-29', closing: ['The end? Not before the last song', 'Come in character and leave with sore feet.', 'Tanvi & Harsh']
  }
});
export default config;
