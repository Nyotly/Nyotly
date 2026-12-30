import { design } from '../../kit.js';
// Brunch: a pink toaster on the counter and one slice waiting. The guest pushes the lever down, the coil glows, and there is a ding (own.js). Artwork: lit pieces made by scripts/art/lit/brunch.py.
// Demo date: Sunday 18 April 2027 (free choice, after Ram Navami on 15 April). Many vegetarians in India do not eat eggs, so the menu says clearly what is eggless and has its own pan.
export const config = design({
  id: 'brunch-party-001', name: 'Sunny Side', occasion: 'parties', for: ['brunch-party'], titleSuffix: 'Brunch invitation', single: true,
  words: { name: 'Brunch name or host', sub: 'Line below the name', date: 'Brunch date', time: 'Doors open at' },
  card: { opens: 'Push the toast down', style: 'Playful', palette: 'pastel',
    summary: 'A brunch invitation: a pink toaster and one slice waiting. Your guest pushes the lever down, the coil glows, and with a ding the toast jumps up and so does the name.',
    features: ['A toaster lever to push', 'Pancakes to stack too high', 'Letter in a checked napkin', 'Days on a wind-up timer', 'A plate for every course', 'Photos in a cup of coffee', 'An orange that rolls to the door', 'Jam jars for your notes', 'A place laid with the guest’s name', 'A coffee press to push'] },
  fonts: ['Bagel Fat One', 'DM Sans:wght@400;500;600;700'],
  palette: { pink: '#FFC7D1', yolk: '#FFB81C', white: '#FFFFFF', red: '#B4232F', ink: '#44202B' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'It is late. Wake up.', sayKick: 'Good morning from', prompt: 'Push the lever down', label: 'Invitation: a brunch party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'At the bottom of the cup', items: [{ photo: 'asset:naina', caption: 'Naina, before coffee' }, { photo: 'asset:karan', caption: 'Karan, after four pancakes' }] };
config.assets = {
  naina: { src: '/assets/nyotly-birthday/04-adults/woman-pink-offshoulder-b.webp', alt: 'A sample photograph of a woman smiling' },
  karan: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man in a denim shirt' }
};
export default config;
