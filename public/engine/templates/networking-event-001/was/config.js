// The look this design had until 2026-12-28T09:00:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Networking evening: a blank badge and a felt pen. The guest writes on it with a finger, whatever comes out, and that is hello number one (own.js). Nothing written is kept or sent. The six
// people are our own. Artwork: lit pieces made by scripts/art/lit/milan.py. Demo date: Thursday 10 June 2027.
export const config = design({
  id: 'networking-event-001', name: 'Six Threads', occasion: 'corporate', for: ['networking-event'], titleSuffix: 'Networking Event invitation',
  words: { name: 'Event name', sub: 'Line below (e.g. host or who it is for)', date: 'Event date', time: 'Doors open at' },
  card: { opens: 'Write hello on the badge', style: 'Modern', palette: 'light',
    summary: 'A networking evening invitation: a blank badge and a felt pen. Your guest writes on it with a finger, whatever comes out, and that is hello number one of six.',
    features: ['A badge to write on', 'Six people who are their trades', 'A visiting card that turns over', 'Days on a card index', 'Coffee, the table bell and dinner', 'Photos in speech bubbles', 'The ferry across', 'Plugs that connect for your notes', 'A badge with the guest’s own name', 'Two people to introduce'] },
  fonts: ['Bricolage Grotesque:opsz,wght@12..96,600;12..96,700', 'DM Sans:wght@400;600;700'],
  palette: { white: '#FFFFFF', ink: '#171A21', coral: '#FF5F4C', blush: '#FFE8E3', fog: '#EEF0F3' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T05:46:00Z',
  opening: { kicker: 'Write something on it', sayKick: 'Come and collect', prompt: 'Write hello', label: 'Invitation: networking evening' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'First hello in', events: 'How the evening runs', venue: 'Find the room', info: 'Good to know', rsvp: 'Put me on the list', closing: 'Your badge is waiting' },
  demo: {
    cover: { partnerA: 'Six New Hellos', subtitle: 'An evening for small business owners', heading: 'Networking evening', message: 'Come alone and leave with six people you can call. Short chats, long tables, good filter coffee.', date: '2027-06-10', time: '18:00', city: 'Kochi, Kerala' },
    invite: { greeting: 'Hello', hosts: 'Backwater Business Circle (demo)', request: 'invites you to', message: 'We seat you with people from other trades: a printer, a baker, a software team, a boat builder. Nobody has to give a speech.' },
    events: [['Badges and coffee', '18:00', '18:30', 'Write your name and one thing you can help with.'], ['Six short tables', '18:30', '19:45', 'Ten minutes at each table, with a bell in between.'], ['Open floor and dinner', '19:45', '21:30', 'Find the people you wanted more time with.']],
    venue: ['The Rope Works (demo)', 'Fort Kochi, Kochi, Kerala', 'Blue gate beside the ferry road (demo)'],
    info: [['essentials', 'Bring', 'Business cards, or a QR code on your phone.'], ['food', 'Food', 'Kerala snacks and dinner. Tell us what you do not eat.'], ['dress', 'Dress', 'Come as you go to work.'], ['parking', 'Parking', 'Park at the ferry ground, two minutes on foot.']],
    rsvp: 'Tell us your name and your trade, so that we can seat you well.', deadline: '2027-06-05', closing: ['Your badge is waiting', 'It is blank for now. Bring your name.', 'Annamma, Faisal and the Circle team']
  }
});
config.demo.gallery = { show: true, title: 'Your hosts', items: [{ photo: 'asset:annamma', caption: 'Annamma, who knows everybody' }, { photo: 'asset:faisal', caption: 'Faisal, who remembers their names' }] };
config.assets = {
  annamma: { src: '/assets/nyotly-birthday/04-adults/woman-gold-saree-laughing-a.webp', alt: 'A sample photograph of a woman laughing' },
  faisal: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man in a cream shirt' }
};
export default config;
