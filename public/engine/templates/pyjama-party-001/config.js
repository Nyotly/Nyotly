import { design } from '../../kit.js';
// Pyjama party: lights out, and somebody is still awake. The guest moves a torch about the dark bedroom until it lands on the cat (own.js). The cat is our own. Artwork: lit pieces made by
// scripts/art/lit/neend.py. Demo date: Friday 14 May 2027 (free choice, summer holidays).
export const config = design({
  id: 'pyjama-party-001', name: 'Pillow Fight', occasion: 'parties', for: ['pyjama-party'], titleSuffix: 'Pyjama party invitation', single: true,
  words: { name: 'Child or party name', sub: 'Line below the name', date: 'Party date', time: 'Start time' },
  card: { opens: 'Find her with the torch', style: 'Playful', palette: 'pastel',
    summary: 'A pyjama party invitation: the lights are out and somebody is still awake. Your guest moves a torch about the dark bedroom until it lands on the cat, and then the pillows fly.',
    features: ['A torch to search the dark with', 'A tower of pillows that never lasts', 'Letter under the quilt', 'Days on a two bell alarm', 'The fort, the pizza and the ghost', 'Photos printed on pillows', 'A sheep that jumps the way there', 'Stars that glow for your notes', 'A sleep mask with the guest’s name', 'A lamp to put out'] },
  fonts: ['Cherry Bomb One', 'Quicksand:wght@500;600;700'],
  palette: { lavender: '#D9CCF8', cream: '#FFF8E7', violet: '#6B4CC2', butter: '#FFD66B', candy: '#FFA9C4', mint: '#A6E0CF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Shh. Who is awake?', sayKick: 'Nobody sleeps at', prompt: 'Move the torch', label: 'Invitation: a pyjama party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Lights out in', events: 'One long night', venue: 'Where the pillows are', info: 'Pack your bag', rsvp: 'Are you staying over?', closing: 'Good night, sort of' },
  demo: {
    cover: { partnerA: 'Anvi’s Sleepover', subtitle: 'pyjamas, popcorn and a pillow fort', heading: 'Holidays have started', message: 'Come in your favourite pyjamas. We have eleven pillows, one tent and a cat who does not know yet.', date: '2027-05-14', time: '18:30', city: 'Kothrud, Pune' },
    invite: { greeting: 'Hello, night owls', hosts: 'Ketaki & Sameer Joglekar, and Anvi (demo)', request: 'would love to have you stay for', message: 'For Anvi’s friends from Class 4. Parents, please come up for chai when you drop them.' },
    events: [['Build the fort', '18:30', '20:00', 'Every pillow and bedsheet in the house, plus two chairs we may need back.', 'Pyjamas from the start'], ['Dinner on the floor', '20:00', '21:00', 'Mini pizzas, sweetcorn, fruit and one very large bowl of popcorn.'], ['Film, stories, lights out', '21:00', '22:30', 'One film, one ghost story that is not scary, then whispering only. Both parents are at home all night.'], ['Pancakes and pick-up', '08:30', '10:00', 'Breakfast for everybody. Collect by ten, and tell us who is coming to the door.', '', '2027-05-15']],
    venue: ['Joglekar home, Flat 402 (demo)', 'Kothrud, Pune, Maharashtra', 'Third lane after the bakery (demo)'],
    info: [['essentials', 'Bring', 'Toothbrush, water bottle and a light blanket.'], ['kids', 'One soft toy', 'It gets its own place in the fort.'], ['medical', 'Tell us', 'Allergies, medicines and anything that helps at bedtime.'], ['contact', 'Homesick?', 'We will call you at any hour. No problem at all.']],
    rsvp: 'Tell us if your child is staying the night or only until dinner.', deadline: '2027-05-10', closing: ['Good night, sort of', 'Breakfast is at half past eight. Nobody will be fully awake.', 'Anvi, Ketaki & Sameer']
  }
});
config.demo.gallery = { show: true, title: 'On the pillows', items: [{ photo: 'asset:ketaki', caption: 'Ketaki, in charge of popcorn' }, { photo: 'asset:sameer', caption: 'Sameer, in charge of the ghost story' }] };
config.assets = {
  ketaki: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
  sameer: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man in a cream shirt' }
};
export default config;
