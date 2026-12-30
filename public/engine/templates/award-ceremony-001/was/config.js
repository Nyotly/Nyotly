// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Award ceremony: a violet velvet cover hangs over the plinth in a silver hall. One touch draws it up on its cord, lines of light
// meet and build a crystal trophy, and the name of the honours appears above it. Made for civic, professional and community awards.
// Art: scripts/art/d_award_ceremony.py (the trophy is our own shape). No fixed date; the demo uses Saturday, 21 August 2027.
export const config = design({
  id: 'award-ceremony-001', name: 'The Unveiling', occasion: 'corporate', for: ['award-ceremony'], titleSuffix: 'Award ceremony invitation',
  words: { name: 'Name of the award or ceremony', sub: 'Line below (e.g. who is honoured)', date: 'Ceremony date', time: 'Ceremony starts at' },
  card: { opens: 'Lift the velvet cover', style: 'Luxury', palette: 'royal',
    summary: 'An award ceremony invitation: a touch lifts the violet velvet, lines of light meet above the plinth and become a crystal trophy.',
    features: ['Velvet unveiling opening', 'Original crystal trophy artwork', 'Order of the ceremony', 'Countdown to the evening', 'Seating and protocol notes', 'Venue with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Marcellus', 'Figtree:wght@400;500;600;700'],
  palette: { silver: '#EFEDF6', violet: '#5B2A9D', velvet: '#35105F', steel: '#8C86A3', white: '#FFFFFF' },
  look: { foot: 'scene', cover: 'split', cards: 'panel', count: 'line', info: 'list' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 480, 390], ar: 1 } },
  opening: { act: 'tap', kicker: 'Something is waiting to be unveiled', sayKick: 'You are invited to', prompt: 'Tap to lift the velvet', label: 'Invitation: award ceremony',
    steps: [[60, 'lift'], [750, 'lines'], [1750, 'form'], [2000, 'shine']], nameAt: 2300, leaveAt: 5600 },
  music: { mood: 'elegant' },
  titles: { countdown: 'The cover lifts in', events: 'Order of the ceremony', venue: 'The hall', info: 'For our guests', rsvp: 'Will you be with us?', closing: 'With gratitude' },
  demo: {
    cover: { partnerA: 'The Rajat Honours', subtitle: 'for people who quietly serve our city', heading: 'Third year of the awards', message: 'Seven citizens will be honoured this evening: a nurse, a bus driver, a lake warden and four others you may already know.', date: '2027-08-21', time: '17:00', city: 'Mysuru, Karnataka' },
    invite: { greeting: 'Respected guests and friends', hosts: 'The Trustees, Kaveri Citizens Trust (demo)', request: 'request the pleasure of your company at', message: 'The names were suggested by residents and chosen by a jury of five. Each honour is a hand-cut crystal, a citation and a room full of thanks.' },
    events: [['Welcome & lamp lighting', '17:00', '17:20', 'Guests are seated to the sound of the veena.', 'Formal or traditional'], ['The seven honours', '17:20', '18:40', 'A short film, a citation and the award for each honouree.'], ['A few words', '18:40', '19:00', 'Our chief guest and last year’s honourees speak.'], ['High tea', '19:00', '20:00', 'Meet the honourees over filter coffee and Mysore pak.']],
    venue: ['Sampige Hall (demo)', 'Jayalakshmipuram, Mysuru, Karnataka', 'Opposite the lending library (demo)'],
    info: [['clock', 'Seating', 'Please take your seats by 4:50 PM. Doors close during citations.'], ['etiquette', 'Phones', 'Kindly keep phones silent. Our photographer will share every picture.'], ['accessible', 'Easy access', 'Ramp, front-row wheelchair places and a sign language interpreter.'], ['parking', 'Parking', 'In the school ground next door, free for guests.']],
    rsvp: 'Please reply so that we can keep a seat in your name.', deadline: '2027-08-14', closing: ['With gratitude', 'An award means more when the hall is full. Thank you for coming to clap.', 'Kaveri Citizens Trust']
  }
});
export default config;
