import { design } from '../../kit.js';
// Corporate party: an open laptop with a very long list. The guest shuts the lid; the office starts to dance (own.js). Company and people are invented.
// Artwork: lit lamp, mugs, chairs, radio and people from scripts/art/lit. No fixed day; sample date Friday, 10 December 2027.
export const config = design({
  id: 'corporate-party-001', name: 'Lights Off, Ball Down', occasion: 'corporate', for: ['corporate-party'], titleSuffix: 'Office party invitation',
  words: { name: 'Party or company name', sub: 'Line below (e.g. company or team)', date: 'Party date', time: 'Starts at' },
  card: { opens: 'Shut the laptop', style: 'Playful', palette: 'festive',
    summary: 'An office party invitation: an open laptop with a very long list of things to do. Your guest shuts the lid, and the whole office starts to dance.',
    features: ['A laptop to shut', 'Filing drawers with the wrong things inside', 'Your words out of the old printer', 'Days on a punched time card', 'Chaat, a chair relay and a radio on the copier', 'Photos on the copier glass', 'A cab to the rooftop', 'Coffee mugs for your notes', 'The guest’s own row in the spreadsheet', 'A to-do list to throw in the bin'] },
  fonts: ['Bricolage Grotesque:wght@600;800', 'Hanken Grotesk:wght@400;600;700'],
  palette: { cobalt: '#2453E6', night: '#0B1450', orange: '#FF7A1A', paper: '#F3F6FF', white: '#FFFFFF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'It can wait', sayKick: 'Log off and come to', prompt: 'Pull the lid down', label: 'Invitation: office party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'On the copier', items: [{ photo: 'asset:dev', caption: 'Dev from sales, before the music' }, { photo: 'asset:maya', caption: 'Maya, who fixed the printer. Twice' }] };
config.assets = {
  dev: { src: '/assets/nyotly-birthday/04-adults/man-navy-suit-a.webp', alt: 'A sample photograph of a man in a navy suit' },
  maya: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman in a lilac dress' }
};
export default config;
