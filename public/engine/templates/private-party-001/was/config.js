// The look this design had until 2026-12-30T04:21:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Private party: a padded oxblood door with a brass slot. The guest slides the slot open, the doorman takes a look, raises his
// eyebrows and opens the door on a small listening room. Art: scripts/art/d_private_party.py. Demo date: Saturday 3 April 2027 (free choice, after Ramzan).
export const config = design({
  id: 'private-party-001', name: 'On the List', occasion: 'parties', for: ['private-party'], titleSuffix: 'Private party invitation', single: true,
  words: { name: 'Party name or host', sub: 'Line below the name', date: 'Party date', time: 'Doors open at' },
  card: { opens: 'Slide the brass door slot', style: 'Luxury', palette: 'dark',
    summary: 'A private party invitation: guests slide a brass slot, the doorman looks out, and the padded door opens on a red listening room.',
    features: ['Door-slot opening', 'Original vinyl and lounge artwork', 'Order of the night', 'Countdown to the door', 'Entrance and map', 'RSVP by name', 'Background music'] },
  fonts: ['Bodoni Moda:ital,opsz,wght@1,6..96,600;1,6..96,700', 'Instrument Sans:wght@400;500;600;700'],
  palette: { black: '#17060A', oxblood: '#7A1526', ember: '#F0503A', peach: '#FFB27A', brass: '#D9A45B' },
  look: { foot: 'wide', cover: 'full', cards: 'list', count: 'big', info: 'list', head: 'left', side: 'left' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [260, 420, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 150, dir: 1 }, kicker: 'Guests by name only', sayKick: 'You are on the list for', prompt: 'Slide the slot open', label: 'Invitation: a private party',
    steps: [[150, 'look'], [1150, 'open'], [1700, 'play']], nameAt: 2000, leaveAt: 5400 },
  music: { mood: 'elegant' },
  titles: { countdown: 'The door opens in', events: 'Order of the night', venue: 'Which door to knock on', info: 'House rules', rsvp: 'Shall we add your name?' },
  demo: {
    cover: { partnerA: 'Side B', subtitle: 'a private listening party for thirty', heading: 'You are on the list', message: 'Old records, new cocktails and only people we really like. Please keep this link to yourself.', date: '2027-04-03', time: '20:30', city: 'Lower Parel, Mumbai' },
    invite: { greeting: 'Dear friend', hosts: 'Zoya & Kabir Merchant (demo)', request: 'have kept a chair for you at', message: 'Kabir has finally sorted his father’s record collection. We would like to hear it properly, loud and with company.' },
    events: [['Doors', '20:30', '21:15', 'Give your name, leave your bag and choose a chair.', 'Black, with one red thing'], ['First side', '21:15', '22:30', 'Four records, played from start to end. Small plates come to you.'], ['Your side', '22:30', '00:30', 'Guests pick the music. The carpet is rolled up for dancing.']],
    venue: ['The Back Room (demo)', 'Old Mill Lane, Lower Parel, Mumbai', 'Red door behind the bakery, ring once (demo)'],
    info: [['etiquette', 'Please do not forward', 'The room holds thirty. If you would like to bring someone, ask us first.'], ['camera', 'Phones away', 'No photos or posts until the last record, please.'], ['food', 'Food and drinks', 'Vegetarian small plates all evening. Good drinks without alcohol too; cocktails are for guests of legal age.'], ['transport', 'Going home', 'Please do not drink and drive. We will call you a cab, and cars can stay overnight.']],
    rsvp: 'The door has a list, so please reply with your full name.', deadline: '2027-03-29', closing: ['Knock once', 'We will be listening for you. Bring one record or one song you love.', 'Zoya & Kabir']
  }
});
export default config;
