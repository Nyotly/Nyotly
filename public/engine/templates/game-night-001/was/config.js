// The look this design had until 2026-12-30T12:39:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Game night: our own invented board on green felt (no real game). One tap rolls two dice to a double six, and the red pawn hops exactly twelve
// squares to the star. On the page a pawn follows the programme's track. Art: scripts/art/d_game_night.py. Demo date: Saturday 7 August 2027.
export const config = design({
  id: 'game-night-001', name: 'Double Six', occasion: 'parties', for: ['game-night'], titleSuffix: 'Game night invitation', single: true,
  words: { name: 'Game night name or host', sub: 'Line below the name', date: 'Game date', time: 'Start time' },
  card: { opens: 'Throw two dice for a double six', style: 'Playful', palette: 'dark',
    summary: 'A game night invitation: guests throw two dice across the felt and land a double six. Inside, a red pawn hops along a winding board of numbered squares, all the way to the last one.',
    features: ['Dice guests throw by hand', 'A board that winds down the page', 'A pawn that moves as you read', 'Squares with rules to discover', 'House rules section', 'Google Maps venue', 'Guest RSVP'] },
  fonts: ['Bungee', 'Lexend:wght@400;500;600;700'],
  palette: { felt: '#0F5B4A', red: '#E8402F', yellow: '#FFC52E', blue: '#2F6FE0', card: '#FFF6E2' },
  look: { foot: 'scene', cover: 'split', cards: 'own', count: 'own', info: 'own', side: 'left' }, own: true, since: '2026-12-25T22:16:00Z',
  live: true,
  opening: { kicker: 'Your turn', sayKick: 'Take a seat at', prompt: 'Pick up the dice and throw', label: 'Invitation: a game night' },
  music: { mood: 'cheerful' },
  titles: { countdown: 'First roll in', events: 'Move by move', venue: 'The board is here', info: 'House rules', rsvp: 'Are you playing?' },
  demo: {
    cover: { partnerA: 'Double Six', subtitle: 'a loud and friendly game night', heading: 'Debjani and Arko deal you in', message: 'Dice, cards, one very long carrom match and people who swear they are not competitive.', date: '2027-08-07', time: '18:30', city: 'Ballygunge, Kolkata' },
    invite: { greeting: 'Dear player', hosts: 'Debjani & Arko Sen', request: 'have saved you a chair at the table for', message: 'You do not need to know any rules. We explain everything twice and forgive the first mistake.' },
    events: [['Warm-up round', '18:30', '19:30', 'Quick card games while people arrive, never for money. Tea and jhalmuri on the side table.'], ['The big table', '19:30', '21:00', 'Two teams, one board and a sand timer that nobody trusts.'], ['Kathi roll break', '21:00', '21:45', 'Egg, chicken and paneer rolls, fish fry and mishti doi.'], ['Carrom final', '21:45', '23:00', 'Winner takes the trophy, loser washes the cups.']],
    venue: ['The Sen flat, second floor', 'Ballygunge Place, Kolkata, West Bengal', 'Ring the bell marked 2B'],
    info: [['etiquette', 'Phones down', 'One basket for all phones, except for urgent calls.'], ['info', 'New here?', 'Beginners always roll first and may ask for help.'], ['gift', 'Bring a game', 'Any game you love that takes less than an hour.'], ['kids', 'Children', 'Very welcome. Their rolls come out early, at eight.']],
    rsvp: 'Tell us how many players, so the teams come out even.', deadline: '2027-08-04', closing: ['Your move', 'Come hungry, play fair and leave the arguments at the table.', 'Debjani & Arko']
  }
});
export default config;
