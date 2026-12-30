// The look this design had until 2026-12-30T03:40:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Office Inauguration: a glass office tower at blue hour. The guest pushes the scissors up through a cobalt satin ribbon; the ribbon
// falls, the lobby opens and the floors light one after another. A small brass lamp stands at the side for the lamp lighting.
// Art: scripts/art/d_office_inauguration.py. Demo date: Thursday 28 January 2027.
export const config = design({
  id: 'office-inauguration-001', name: 'First Lights On', occasion: 'housewarming', for: ['office-inauguration'], titleSuffix: 'Office Inauguration invitation',
  words: { name: 'Company name', sub: 'Line below the name', date: 'Inauguration date', time: 'Ribbon cutting time' },
  card: { opens: 'Cut the cobalt satin ribbon', summary: 'Push the scissors through a satin ribbon and an office tower lights up floor by floor. Below: the ribbon cutting, the tour, visitor pass details, map and RSVP.', style: 'Modern', palette: 'dark' },
  fonts: ['Sora:wght@400;600;700', 'IBM Plex Sans:wght@400;600;700'], palette: ['#1B2438', '#2356E6', '#F4F6FA', '#FFD58A'],
  look: { foot: 'scene', cover: 'split', cards: 'list', count: 'strip', info: 'grid', head: 'left' },
  live: true, acts: { leave: [200, 600, 2.4], rsvp: { cam: [200, 560, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 130, dir: -1 }, kicker: 'A new address for our work', sayKick: 'Inauguration of the new office of', prompt: 'Push the scissors up to cut', label: 'Invitation: Office Inauguration',
    steps: [[60, 'cut'], [500, 'lit']], nameAt: 1700, leaveAt: 5000 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Doors open in', events: 'Order of the evening', venue: 'Finding us', info: 'Before you arrive', rsvp: 'May we expect you?' },
  demo: {
    cover: { partnerA: 'Tarkash Analytics', subtitle: 'Our new address in Hyderabad', heading: 'Office Inauguration', message: 'Nine years, two borrowed rooms and one very small meeting table. We have finally moved, and we would like to show you around.', date: '2027-01-28', time: '16:30', city: 'Hyderabad, Telangana' },
    invite: { blessing: '', greeting: 'Dear clients, partners and friends', hosts: 'Sravani Koneru & Imran Qureshi, Founders (demo)', request: 'request the pleasure of your company at the inauguration of our new office', message: 'The ribbon will be cut by Lakshmi Prasad, our first employee. Light refreshments follow the tour.' },
    events: [['Welcome & lamp lighting', '16:30', '16:50', 'Our families and founding team light the lamp in the lobby.', 'Business casual'], ['Ribbon cutting', '16:50', '17:00', 'A short thank you, then the doors open.'], ['Walk through the office', '17:00', '18:00', 'Small groups, twenty minutes each, with the people who work there.'], ['High tea on the terrace', '18:00', '19:30', 'Osmania biscuits, Irani chai and time to talk.']],
    venue: ['Seventh Floor, Neelgiri Court (demo)', 'Financial District, Hyderabad, Telangana', 'Tower with the blue lobby, Gate 2 (demo)'],
    info: [['essentials', 'Visitor pass', 'Bring a photo ID. Your pass waits at the lobby desk.'], ['parking', 'Parking', 'Basement 2 is reserved for guests.'], ['transport', 'By metro', 'A shuttle runs from Raidurg station every 15 minutes.'], ['accessible', 'Access', 'Step-free entry and lifts to every floor.']],
    rsvp: 'Please reply so that we can print your visitor pass.', deadline: '2027-01-22', closing: ['See you on the seventh floor', 'Thank you for the trust that brought us here.', 'The Tarkash team']
  }
});
export default config;
