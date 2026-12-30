// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Brunch: a pink kitchen window with venetian blinds. The guest pulls the cord; the slats turn one after another and the sun over the
// city is a fried egg. Art: scripts/art/d_brunch_party.py. Demo date: Sunday 18 April 2027 (free choice, after Ram Navami on 15 April).
// Many vegetarians in India do not eat eggs, so the menu says so clearly: besan chilla and avocado toast come from a separate pan.
export const config = design({
  id: 'brunch-party-001', name: 'Sunny Side', occasion: 'parties', for: ['brunch-party'], titleSuffix: 'Brunch invitation', single: true,
  words: { name: 'Brunch name or host', sub: 'Line below the name', date: 'Brunch date', time: 'Doors open at' },
  card: { opens: 'Open the kitchen blinds', style: 'Playful', palette: 'pastel',
    summary: 'A brunch invitation: guests pull the cord, pink blinds turn open, and the sun outside the kitchen window is a big sunny-side egg.',
    features: ['Pull-the-blinds opening', 'Original egg-sun and brunch artwork', 'The menu, course by course', 'Countdown inside the yolk', 'Home address with map', 'Eggless and vegan notes', 'Guest RSVP'] },
  fonts: ['Bagel Fat One', 'DM Sans:wght@400;500;600;700'],
  palette: { pink: '#FFC7D1', yolk: '#FFB81C', white: '#FFFFFF', red: '#B4232F', ink: '#44202B' },
  look: { foot: 'wide', cover: 'frame', cards: 'list', count: 'big', info: 'grid' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 420, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 170, dir: 1 }, kicker: 'It is late. Wake up.', sayKick: 'Good morning from', prompt: 'Pull the blind cord', label: 'Invitation: a brunch party',
    steps: [[60, 'open'], [400, 'sun'], [900, 'pop']], nameAt: 1500, leaveAt: 5000 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'The pan gets hot in', events: 'The menu', venue: 'Which kitchen', info: 'How do you like it?', rsvp: 'Shall we set a plate?' },
  demo: {
    cover: { partnerA: 'Sunny Side Sunday', subtitle: 'a very late breakfast', heading: 'No alarms, please', message: 'Coffee from eleven. Pyjama tops are allowed.', date: '2027-04-18', time: '11:00', city: 'Bandra West, Mumbai' },
    invite: { greeting: 'Dear late risers', hosts: 'Naina D’Mello & Karan Shetty (demo)', request: 'are putting the big pan on for', message: 'We have a new table, twelve odd plates and far too many oranges. Come when you wake up and leave when you are full.' },
    events: [['Juice and coffee', '11:00', '11:45', 'Oranges squeezed by hand, a pot of strong coffee, masala chai.', 'Soft clothes'], ['Hot from the pan', '11:45', '13:15', 'Besan chilla, avocado toast and pancakes. Eggs any way you like, from their own pan.'], ['Something sweet', '13:15', '14:30', 'French toast, eggless banana cake and strawberries with cream.']],
    venue: ['Flat 5, Sea Lane House (demo)', 'Bandra West, Mumbai, Maharashtra', 'Fifth floor. The lift is slow (demo)'],
    info: [['diet', 'No eggs?', 'Half the menu is vegetarian and eggless, and has its own pan.'], ['food', 'Vegan', 'Tell us and we will keep oat milk.'], ['kids', 'Small people', 'Pancakes come first for them.'], ['parking', 'Parking', 'Hard on Sundays. Take an auto.']],
    rsvp: 'Tell us how many are coming, and how you like your eggs, if at all.', deadline: '2027-04-15', closing: ['Sleep in, then come', 'We will keep the coffee hot.', 'Naina & Karan']
  }
});
export default config;
