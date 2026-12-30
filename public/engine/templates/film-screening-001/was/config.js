// The look this design had until 2026-12-30T06:47:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Film screening: a single-screen art deco cinema on a wet monsoon street. The guest tears the ticket; the doors open, the sign and
// the canopy bulbs come on and searchlights cross the sky. The page opens inside, on the lit screen above the seats.
// Art: scripts/art/d_film_screening.py. Demo date: Saturday 17 July 2027.
export const config = design({
  id: 'film-screening-001', name: 'Single Screen', occasion: 'entertainment', for: ['film-screening'], titleSuffix: 'Film screening invitation',
  words: { name: 'Film or festival name', sub: 'Line below (e.g. four short films)', date: 'Date of the screening', time: 'First show' },
  card: { opens: 'Tear the ticket, doors open', style: 'Luxury', palette: 'light',
    summary: 'A film screening invitation: guests tear a paper ticket, the doors of an old deco cinema open, the sign lights up and the title fills the sky.',
    features: ['Tear-the-ticket opening', 'Original art deco cinema', 'Ticket-style show timings', 'Countdown to the first reel', 'Cinema with Google Maps', 'Seat booking (RSVP)', 'Cheerful music'] },
  fonts: ['Limelight', 'Josefin Sans:wght@400;500;600;700'],
  palette: { teal: '#0A3C44', coral: '#E8604C', screen: '#FFF3E2', bulb: '#F5B84B', ink: '#1D2430' },
  look: { foot: 'wide', cover: 'frame', cards: 'ticket', count: 'round', info: 'chips' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 520, 2.6], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 190, dir: 1 }, kicker: 'House full, except your seat', sayKick: 'Coming to the big screen', prompt: 'Pull right to tear the ticket', label: 'Invitation to a film screening',
    steps: [[150, 'torn'], [500, 'open'], [900, 'lit']], nameAt: 1900, leaveAt: 5500, bits: { n: 12, cls: 'fmbits' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'First reel in', events: 'The shows', venue: 'The cinema', info: 'At the counter', rsvp: 'Shall we keep your seat?', closing: 'See you in the dark' },
  demo: {
    cover: { partnerA: 'Monsoon Reel', subtitle: 'Four short films in one evening', heading: 'Rainlight Film Club (demo) presents', message: 'New films from four first-time directors, shown the old way, on one big screen.', date: '2027-07-17', time: '18:30', city: 'Kolkata, West Bengal' },
    invite: { blessing: '', greeting: 'Dear film lover', hosts: 'Rainlight Film Club (demo)', request: 'invites you to', message: 'Leave the phone in your pocket, shake off your umbrella and sit with two hundred strangers who came for the same story.' },
    events: [['Doors and chai', '18:00', '18:30', 'Pick your seat, then tea and singara in the lobby.'], ['First half: two films', '18:30', '19:35', 'The Last Tram Home and Umbrella Number Nine.'], ['Interval', '19:35', '19:55', 'Fish fry, popcorn and arguments about the ending.'], ['Second half: two films', '19:55', '21:15', 'Then the four directors take your questions on stage.']],
    venue: ['Nilima Talkies (demo)', 'Bhowanipore, Kolkata, West Bengal', 'Five minutes from the metro (demo)'],
    info: [['info', 'Languages', 'Bengali and Hindi, with English subtitles.'], ['kids', 'Age', 'Suitable for ages twelve and above.'], ['weather', 'Rain', 'Umbrella stand and dry mats at the door.'], ['parking', 'Getting here', 'Metro is easiest. Street parking is limited.']],
    rsvp: 'Tell us how many seats to hold. Entry is free with this invitation.', deadline: '2027-07-14', closing: ['See you in the dark', 'Stay for the last credit. Someone’s mother is waiting to clap.', 'Rainlight Film Club']
  }
});
export default config;
