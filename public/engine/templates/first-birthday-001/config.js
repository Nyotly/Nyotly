import { design } from '../../kit.js';
// Safari Toy Parade: shake the rattle, then pull a string and a parade of wooden animals rolls over the nursery floor, out into the grass and home to bed.
export const config = design({
  id: 'first-birthday-001', name: 'Safari Toy Parade', occasion: 'birthday', for: ['first-birthday'], titleSuffix: 'First birthday invitation',
  words: { name: 'Baby’s name', sub: 'Line below (e.g. turns one)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Shake the rattle, wake the animals', style: 'Playful', palette: 'pastel',
    summary: 'A first birthday in a nursery: shake a rattle, pull a string to roll five animals past, find them again in the tall grass, and switch on the night light at the end.',
    features: ['A rattle guests shake', 'A parade of animals to pull', 'Peekaboo with the birthday star', 'Animals that rise from the grass', 'An abacus that counts the days', 'Wooden photo blocks to tumble', 'Footprints to the party', 'A xylophone of notes', 'A lion in a box for the reply', 'A night light at the end'] },
  fonts: ['Grandstander:wght@600;700;800', 'Hind:wght@400;500;600;700'],
  palette: { sky: '#58B4DE', honey: '#F9B934', brick: '#E4683F', leaf: '#5FAE67', ink: '#1E3A4C' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T09:00:00Z', first: '2026-12-25T22:16:00Z',
  live: true,
  opening: { type: 'own', kicker: 'One whole year', sayKick: 'Everyone, this is', prompt: 'Shake the rattle', label: 'Invitation: a first birthday party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Party time in', events: 'The little plan', venue: 'Where we are playing', info: 'For little guests', rsvp: 'Joining the parade?' },
  demo: {
    cover: { partnerA: 'Tara', subtitle: 'turns one', heading: 'Our first safari party', message: 'Twelve months, eight teeth and one very good wave. Come and meet her properly, over cake.', date: '2027-03-14', time: '11:00', city: 'Nashik, Maharashtra' },
    invite: { greeting: 'Dear family and friends', hosts: 'Meenal & Rohit Kulkarni (demo)', request: 'invite you and your children to the first birthday of our daughter', message: 'We have kept it to a short morning, because the birthday girl sleeps at half past one.' },
    events: [['Toys and hellos', '11:00', '12:00', 'A soft mat, blocks and a ball pit for babies. A colouring table for older children.'], ['One cake, one candle', '12:00', '12:20', 'We sing, she stares at the flame, and her grandmother helps to blow.'], ['Lunch together', '12:20', '13:30', 'Masale bhaat, puri bhaji, soft khichdi for babies and mango shrikhand.']],
    venue: ['Kulkarni garden (demo)', 'Gangapur Road, Nashik, Maharashtra', 'Green gate beside the plant nursery (demo)'],
    info: [['kids', 'Baby corner', 'A quiet room for feeding, changing and naps.'], ['food', 'Food', 'All vegetarian. Tell us about any allergy.'], ['dress', 'Wear', 'Something you can sit on the grass in.'], ['gift', 'Gifts', 'A book you loved as a child is plenty.']],
    rsvp: 'Tell us how many grown-ups and how many little ones.', deadline: '2027-03-08', closing: ['See you at the parade', 'Thank you for every visit, call and lullaby in her first year.', 'Tara, Meenal & Rohit']
  }
});
Object.assign(config.demo, {
  star: { show: true, title: 'Peekaboo', photo: 'asset:tara', line: 'Twelve months of opinions', text: '', facts: [{ k: 'Teeth', v: 'Eight' }, { k: 'Best word', v: 'Baba' }, { k: 'Can walk', v: 'Four steps, then sit' }] },
  gallery: { show: true, title: 'Her first year', items: [{ photo: 'asset:new', caption: 'Week two, mostly asleep' }, { photo: 'asset:six', caption: 'Month nine, learning to clap' }, { photo: 'asset:smash', caption: 'Cake practice went well' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  tara: { src: `${LIB}01-babies/baby-girl-pink-tutu-c.webp`, alt: 'A sample portrait' },
  new: { src: `${LIB}01-babies/newborn-bear-wrap-b.webp`, alt: 'A newborn asleep' },
  six: { src: `${LIB}01-babies/baby-girl-clapping-b.webp`, alt: 'A baby clapping' },
  smash: { src: `${LIB}23-birthday-moments/moment-cake-smash.webp`, alt: 'A baby with a cake' }
};
export default config;
