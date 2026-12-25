// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Game night: our own invented board on green felt (no real game). One tap rolls two dice to a double six, and the red pawn hops exactly twelve
// squares to the star. On the page a pawn follows the programme's track. Art: scripts/art/d_game_night.py. Demo date: Saturday 7 August 2027.
export const config = design({
  id: 'game-night-001', name: 'Double Six', occasion: 'parties', for: ['game-night'], titleSuffix: 'Game night invitation', single: true,
  words: { name: 'Game night name or host', sub: 'Line below the name', date: 'Game date', time: 'Start time' },
  card: { opens: 'Tap to roll the dice', style: 'Playful', palette: 'dark',
    summary: 'A game night invitation: guests roll two dice, both land on six, and a red pawn hops twelve squares along an original board to the star.',
    features: ['Rolling dice opening', 'Original board, cards and pawns', 'Pawn that follows the programme', 'House rules section', 'Countdown to first roll', 'Google Maps venue', 'Guest RSVP'] },
  fonts: ['Bungee', 'Lexend:wght@400;500;600;700'],
  palette: { felt: '#0F5B4A', red: '#E8402F', yellow: '#FFC52E', blue: '#2F6FE0', card: '#FFF6E2' },
  look: { foot: 'scene', cover: 'split', cards: 'path', count: 'big', info: 'grid', side: 'left' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Your turn', sayKick: 'Take a seat at', prompt: 'Tap to roll the dice', label: 'Invitation: a game night',
    steps: [[20, 'roll'], [1050, 'walk'], [3250, 'star']], nameAt: 1500, leaveAt: 6000 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'First roll in', events: 'Move by move', venue: 'The board is here', info: 'House rules', rsvp: 'Are you playing?' },
  demo: {
    cover: { partnerA: 'Double Six', subtitle: 'a loud and friendly game night', heading: 'Debjani and Arko deal you in', message: 'Dice, cards, one very long carrom match and people who swear they are not competitive.', date: '2027-08-07', time: '18:30', city: 'Ballygunge, Kolkata' },
    invite: { greeting: 'Dear player', hosts: 'Debjani & Arko Sen (demo)', request: 'have saved you a chair at the table for', message: 'You do not need to know any rules. We explain everything twice and forgive the first mistake.' },
    events: [['Warm-up round', '18:30', '19:30', 'Quick card games while people arrive, never for money. Tea and jhalmuri on the side table.'], ['The big table', '19:30', '21:00', 'Two teams, one board and a sand timer that nobody trusts.'], ['Kathi roll break', '21:00', '21:45', 'Egg, chicken and paneer rolls, fish fry and mishti doi.'], ['Carrom final', '21:45', '23:00', 'Winner takes the trophy, loser washes the cups.']],
    venue: ['The Sen flat, second floor (demo)', 'Ballygunge Place, Kolkata, West Bengal', 'Ring the bell marked 2B (demo)'],
    info: [['etiquette', 'Phones down', 'One basket for all phones, except for urgent calls.'], ['info', 'New here?', 'Beginners always roll first and may ask for help.'], ['gift', 'Bring a game', 'Any game you love that takes less than an hour.'], ['kids', 'Children', 'Very welcome. Their rolls come out early, at eight.']],
    rsvp: 'Tell us how many players, so the teams come out even.', deadline: '2027-08-04', closing: ['Your move', 'Come hungry, play fair and leave the arguments at the table.', 'Debjani & Arko']
  }
});
export default config;
