import { design } from '../../kit.js';
// Fancy dress: a tiger, an astronaut and a butterfly cut into heads, middles and legs, all mixed up. The guest swipes until one is whole (own.js). School and people are invented.
// Artwork: original characters, lit pieces made by scripts/art/lit/bhes.py; the children are drawn, never photographed. Demo date: Saturday 17 July 2027 (a school's own date).
export const config = design({
  id: 'fancy-dress-001', name: 'The Costume Trunk', occasion: 'education', for: ['fancy-dress'], titleSuffix: 'Fancy dress invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. fancy dress competition)', date: 'Event date', time: 'Start time' },
  card: { opens: 'Swipe until they match', style: 'Playful', palette: 'festive',
    summary: 'A fancy dress invitation: a tiger, an astronaut and a butterfly are all mixed up. Your guest swipes heads, middles and legs until one friend is whole, and the others run in.',
    features: ['Mixed-up costumes to swipe', 'Three friends who take a bow', 'An invitation on a hanger', 'Days on a prize ribbon', 'Somebody in every cardboard box', 'Paper-doll photo frames', 'A tiger that walks the way', 'Costume rules with real bits and pieces', 'A sash with the guest’s name', 'A curtain that opens again'] },
  fonts: ['Bowlby One', 'Nunito:wght@400;600;700;800'],
  palette: { pink: '#FF5FA2', violet: '#5A2FB0', yellow: '#FFC72E', aqua: '#25B7B7', red: '#E93A56' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T06:47:00Z',
  opening: { kicker: 'Somebody mixed them up', sayKick: 'Dress up and come to', prompt: 'Swipe until they match', label: 'Invitation: school fancy dress day' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Time left to stitch', events: 'Who is on when', venue: 'Find the stage', info: 'Costume rules', rsvp: 'Who will you bring?' },
  demo: {
    cover: { partnerA: 'Little Mango School', subtitle: 'Fancy dress competition', heading: 'Nursery to Class 3', message: 'This year’s theme: “When I grow up, or if I were an animal.” Every child gets a turn and a ribbon.', date: '2027-07-17', time: '10:00', city: 'Nagpur, Maharashtra' },
    invite: { greeting: 'Dear parents', hosts: 'The class teachers of Little Mango School (demo)', request: 'invite you to our fancy dress morning at', message: 'Your child walks on, says one or two lines, and takes a bow. If they forget the lines, a wave is just as good.' },
    events: [['Nursery and KG', '10:00', '10:45', 'Animals, birds, fruit and one or two rain clouds.'], ['Classes 1 to 3', '10:55', '11:55', 'Doctors, farmers, astronauts, tigers and people we admire.'], ['Costume parade', '12:00', '12:30', 'All the children walk round the hall together. Then ribbons, idli and mango ice cream.']],
    venue: ['Little Mango School hall (demo)', 'Dharampeth, Nagpur, Maharashtra', 'Yellow building opposite the post office (demo)'],
    info: [['dress', 'Home-made is best', 'Paper, old dupattas and cardboard. Please do not buy or rent.'], ['weather', 'Keep it light', 'Children wear it for two hours. No heavy masks.'], ['info', 'Stay safe', 'No sharp props, no toy guns, no long trailing cloth.'], ['kids', 'Can’t change alone?', 'One parent may help backstage from 9:15 AM.']],
    rsvp: 'Tell us how many are coming, and your child’s costume in the message.', deadline: '2027-07-12', closing: ['The trunk is open', 'Dig out the old dupattas and start cutting cardboard. We cannot wait to see who walks in.', 'Your friends at Little Mango School']
  }
});
config.demo.gallery = { show: true, title: 'Behind the curtain', items: [{ photo: 'asset:pooja', caption: 'Pooja miss, safety pins and calm' }, { photo: 'asset:sameer', caption: 'Sameer sir, music and spare whiskers' }] };
config.assets = {
  pooja: { src: '/assets/nyotly-birthday/04-adults/woman-pink-offshoulder-b.webp', alt: 'A sample photograph of a woman smiling' },
  sameer: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
