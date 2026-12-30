import { design } from '../../kit.js';
// Business summit: a harbour at first light, a loaded ship with one space left on deck. The guest lowers the last container from the crane into its place (own.js). The ship carries no company's
// name or mark. Host, speakers and venue are invented. Artwork: lit pieces made by scripts/art/lit/summit.py. Demo date: Friday 9 April 2027.
export const config = design({
  id: 'business-summit-001', name: 'Sunrise Ridge', occasion: 'corporate', for: ['business-summit'], titleSuffix: 'Business summit invitation',
  words: { name: 'Event or company name', sub: 'Question or theme of the summit', date: 'Summit date', time: 'Arrival from' },
  card: { opens: 'Lower the last container', style: 'Luxury', palette: 'royal',
    summary: 'A business summit invitation: a harbour at first light and a ship with one space left on deck. Your guest lowers the last container from the crane, it fits, and the sun comes up.',
    features: ['A container to lower on to a ship', 'A brass engine telegraph', 'Letter stamped like a bill of lading', 'Days on a brass counter', 'A stack of containers for the day', 'Photos behind container doors', 'A ship on the river', 'Crates to open for your notes', 'The guest’s name on a container', 'A ship’s bell'] },
  fonts: ['Instrument Serif', 'Instrument Sans:wght@400;600;700'],
  palette: { ink: '#141B33', amber: '#F39A1F', dawn: '#FFE0A8', mist: '#F1F2F5', slate: '#49506A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'One space left on deck', sayKick: 'You are invited to', prompt: 'Lower it into place', label: 'Invitation: business summit' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The summit begins in', events: 'Programme', venue: 'Venue', info: 'Before you arrive', rsvp: 'Please confirm', closing: 'We look forward to the day' },
  demo: {
    cover: { partnerA: 'The Horizon Summit', subtitle: 'What will our exports look like in 2040?', heading: 'By invitation', message: 'Sixty founders, exporters and policy advisers. One question and one full day to work on it.', date: '2027-04-09', time: '09:30', city: 'Ahmedabad, Gujarat' },
    invite: { greeting: 'Dear guest', hosts: 'Sagarkantha Trade Forum (demo)', request: 'requests the pleasure of your company at its annual summit', message: 'The morning is open to all invited guests. The afternoon round tables have twenty seats each, and we will write to you about yours.' },
    events: [['Arrival & breakfast', '09:30', '10:15', 'Hosts will meet you at the porch and take you in.'], ['Opening session', '10:30', '12:30', 'Nirali Vaghasiya chairs a panel of four exporters.'], ['Round tables', '14:00', '16:00', 'Ports, skills and finance. By invitation only.'], ['Summary & high tea', '16:15', '17:30', 'Each table shares three points on the terrace.']],
    venue: ['Riverside Pavilion (demo)', 'Sabarmati Riverfront, Ahmedabad, Gujarat', 'Gate 2, river side (demo)'],
    info: [['parking', 'Cars & drivers', 'Drop at the porch. Driver seating is at Gate 3.'], ['etiquette', 'Seating', 'Name cards are placed. Please be seated by 10:25.'], ['food', 'Lunch', 'Vegetarian. Jain and Navratri fasting dishes on request.'], ['contact', 'Protocol desk', 'For staff passes, write in the reply form.']],
    rsvp: 'Please reply for yourself and any staff who will come with you.', deadline: '2027-03-30', closing: ['We look forward to the day', 'A short note with your table and seat will reach you a week before the summit.', 'The organising committee']
  }
});
config.demo.gallery = { show: true, title: 'Behind the doors', items: [{ photo: 'asset:nirali', caption: 'Nirali Vaghasiya, who chairs the panel' }, { photo: 'asset:jignesh', caption: 'Jignesh, who will ask about ports' }] };
config.assets = {
  nirali: { src: '/assets/nyotly-birthday/04-adults/woman-gold-saree-laughing-a.webp', alt: 'A sample photograph of a woman in a saree' },
  jignesh: { src: '/assets/nyotly-birthday/04-adults/man-navy-suit-a.webp', alt: 'A sample photograph of a man in a suit' }
};
export default config;
