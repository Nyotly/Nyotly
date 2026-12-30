// The look this design had until 2026-12-30T09:44:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Corporate Party: the office after six. The guest pulls an ID lanyard as if it were a light cord; the tube light goes up, a
// mirror ball comes down, the filing drawers turn into speakers and the spreadsheet becomes an equaliser.
// Art: scripts/art/d_corporate_party.py. No fixed date in the year; the demo uses Friday, 10 December 2027.
export const config = design({
  id: 'corporate-party-001', name: 'Lights Off, Ball Down', occasion: 'corporate', for: ['corporate-party'], titleSuffix: 'Office party invitation',
  words: { name: 'Party or company name', sub: 'Line below (e.g. company or team)', date: 'Party date', time: 'Starts at' },
  card: { opens: 'Pull the lanyard, party starts', style: 'Playful', palette: 'festive',
    summary: 'An office party invitation: pull the ID lanyard, the tube light goes up, a mirror ball comes down and the desk turns into a dance floor.',
    features: ['Pull-the-lanyard opening', 'Original office disco artwork', 'Party plan with timings', 'Countdown to log-off', 'Dress, food and ride-home notes', 'Venue with Google Maps', 'Guest RSVP', 'Party music'] },
  fonts: ['Bricolage Grotesque:wght@600;800', 'Hanken Grotesk:wght@400;600;700'],
  palette: { cobalt: '#2453E6', night: '#0B1450', orange: '#FF7A1A', paper: '#F3F6FF', white: '#FFFFFF' },
  look: { foot: 'scene', cover: 'split', cards: 'tag', count: 'big', info: 'chips', head: 'left' },
  live: true, acts: { leave: [200, 420, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 130, dir: 1 }, kicker: 'Still at your desk?', sayKick: 'Log off and come to', prompt: 'Pull the lanyard down', label: 'Invitation: office party',
    steps: [[350, 'ball'], [900, 'disco']], nameAt: 1500, leaveAt: 5000, bits: { n: 24, cls: 'cp-conf' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Until we log off', events: 'Plan for the evening', venue: 'Where the ball hangs', info: 'Before you dance', rsvp: 'Are you in?', closing: 'Leave the laptop' },
  demo: {
    cover: { partnerA: 'The After Six Party', subtitle: 'everyone at Pepperline Studios', heading: 'Status: out of office', message: 'Desks to the side, music up. Ten floors, one dance floor and no agenda at all.', date: '2027-12-10', time: '18:30', city: 'Gurugram, Haryana' },
    invite: { greeting: 'Hello team', hosts: 'The Culture Club, Pepperline Studios', request: 'invites you to', message: 'We closed a long year. On Friday we switch off the screens at six and switch on something shinier.' },
    events: [['Chaat and mocktails', '18:30', '19:30', 'Live chaat counter, orange fizz and badges with your worst email sign-off.', 'Something that shines'], ['Desk Olympics', '19:30', '20:15', 'Chair relay, paper plane finals and speed stapling. Teams are drawn from a hat.'], ['Mirror ball on', '20:15', '22:30', 'Retro Bollywood, Punjabi and disco. Send your song request with your reply.']],
    venue: ['Level 10 Terrace Hall, Pepperline House', 'Golf Course Road, Gurugram, Haryana', 'Take lift C'],
    info: [['transport', 'Ride home', 'Company cabs leave at 10:00 and 10:45 PM and drop you at your door.'], ['food', 'Dinner', 'Open from 8:00 PM. Vegetarian and Jain food marked.'], ['essentials', 'Entry', 'Bring your lanyard, just to get in.'], ['etiquette', 'Photos', 'Ask first before you take or post one.']],
    rsvp: 'Say yes and add one song that gets you on the floor.', deadline: '2027-12-06', closing: ['Leave the laptop', 'Bring your dancing shoes and your lanyard. The rest is ready.', 'The Culture Club']
  }
});
export default config;
