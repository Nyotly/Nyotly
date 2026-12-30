// The look this design had until 2026-12-30T10:01:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Office Inauguration: a glass office tower at blue hour. The guest takes the lift up the front of it and every floor it passes switches on (own.js). Below is a day in the office.
// Artwork: original NYOTLY drawings, in own.js. Demo date: Thursday 28 January 2027.
export const config = design({
  id: 'office-inauguration-001', name: 'First Lights On', occasion: 'housewarming', for: ['office-inauguration'], titleSuffix: 'Office Inauguration invitation',
  words: { name: 'Company name', sub: 'Line below the name', date: 'Inauguration date', time: 'Ribbon cutting time' },
  card: { opens: 'Take the lift up', style: 'Modern', palette: 'dark',
    summary: 'An office inauguration invitation: a dark glass tower at dusk. Your guest takes the lift up and every floor it passes switches on, with people already at work.',
    features: ['A lift that lights the floors', 'Windows with people in them', 'Letter behind sliding doors', 'Days on the lift display', 'Door signs to book for every hour', 'Photos from under a scanner', 'A metro on its line', 'Notes on a glass board', 'A visitor pass with the guest’s name', 'A switch panel for the last one out'] },
  fonts: ['Sora:wght@400;600;700', 'IBM Plex Sans:wght@400;600;700'], palette: ['#1B2438', '#2356E6', '#F4F6FA', '#FFD58A'],
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T03:40:00Z',
  opening: { kicker: 'A new address for our work', sayKick: 'Inauguration of the new office of', prompt: 'Take the lift up', label: 'Invitation: Office Inauguration' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Doors open in', events: 'Order of the evening', venue: 'Finding us', info: 'Before you arrive', rsvp: 'May we expect you?' },
  demo: {
    cover: { partnerA: 'Tarkash Analytics', subtitle: 'Our new address in Hyderabad', heading: 'Office Inauguration', message: 'Nine years, two borrowed rooms and one very small meeting table. We have finally moved, and we would like to show you around.', date: '2027-01-28', time: '16:30', city: 'Hyderabad, Telangana' },
    invite: { blessing: '', greeting: 'Dear clients, partners and friends', hosts: 'Sravani Koneru & Imran Qureshi, Founders', request: 'request the pleasure of your company at the inauguration of our new office', message: 'The ribbon will be cut by Lakshmi Prasad, our first employee. Light refreshments follow the tour.' },
    events: [['Welcome & lamp lighting', '16:30', '16:50', 'Our families and founding team light the lamp in the lobby.', 'Business casual'], ['Ribbon cutting', '16:50', '17:00', 'A short thank you, then the doors open.'], ['Walk through the office', '17:00', '18:00', 'Small groups, twenty minutes each, with the people who work there.'], ['High tea on the terrace', '18:00', '19:30', 'Osmania biscuits, Irani chai and time to talk.']],
    venue: ['Seventh Floor, Neelgiri Court', 'Financial District, Hyderabad, Telangana', 'Tower with the blue lobby, Gate 2'],
    info: [['essentials', 'Visitor pass', 'Bring a photo ID. Your pass waits at the lobby desk.'], ['parking', 'Parking', 'Basement 2 is reserved for guests.'], ['transport', 'By metro', 'A shuttle runs from Raidurg station every 15 minutes.'], ['accessible', 'Access', 'Step-free entry and lifts to every floor.']],
    rsvp: 'Please reply so that we can print your visitor pass.', deadline: '2027-01-22', closing: ['See you on the seventh floor', 'Thank you for the trust that brought us here.', 'The Tarkash team']
  }
});
config.demo.gallery = { show: true, title: 'Found on the photocopier', items: [{ photo: 'asset:imran', caption: 'Imran, who found the building' }, { photo: 'asset:sravani', caption: 'Sravani, who found the money' }] };
config.assets = {
  imran: { src: '/assets/nyotly-birthday/04-adults/man-navy-suit-a.webp', alt: 'A sample photograph of a man in a suit' },
  sravani: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' }
};
export default config;
