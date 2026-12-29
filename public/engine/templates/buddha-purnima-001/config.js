import { design } from '../../kit.js';
// Buddha Purnima (Vaishakha full moon): the moon lies broken on the water and becomes whole when the guest's finger rests (own.js);
// a stupa drawn after Sanchi stands behind it. The Buddha is not pictured: the empty seat under the tree is the early sign for him.
// Art: scripts/art/d_buddha_purnima.py and puja_pieces.py. Buddha Purnima 2027: Thursday 20 May (Drik Panchang, Office Holidays).
export const config = design({
  id: 'buddha-purnima-001', name: 'Vaishakha Moon', occasion: 'puja', for: ['buddha-purnima'], titleSuffix: 'Buddha Purnima invitation',
  words: { name: 'Vihara, sangha or family name', sub: 'Line below (e.g. a day of vandana and lamps)', date: 'Buddha Purnima date', time: 'Time of the first vandana' },
  card: { opens: 'Let the water settle', style: 'Modern', palette: 'dark',
    summary: 'A Buddha Purnima invitation: the moon lies broken on the water until your guest’s finger rests; then it settles, whole, with your vihara’s name in it.',
    features: ['Water that settles when you are still', 'Lamps set afloat at a touch', 'Invitation on palm-leaf folios', 'The real moon of every night until the day', 'The day as a slow walk', 'Photos at the water’s edge', 'Night map with one light', 'Bronze bowls that sing', 'A lotus lamp with the guest’s name', 'A wish that widens'] },
  fonts: ['Philosopher:wght@400;700', 'Nunito Sans:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { night: '#16233A', moon: '#E9CF94', lotus: '#F2B7C4', leaf: '#9FB596', mist: '#C4CFDB' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'बुद्धं सरणं गच्छामि', kicker: 'Be still, and the moon will come', sayKick: 'Buddha Purnima at', prompt: 'Rest your finger on the water', label: 'Invitation: Buddha Purnima' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The full moon in', events: 'From dawn to moonrise', venue: 'The vihara', rsvp: 'Will you light a lamp with us?', info: 'Before you come' },
  demo: {
    cover: { partnerA: 'Jetavan Buddha Vihara', subtitle: 'invites you to a day of vandana and lamps', heading: 'Buddha Purnima 2027', message: 'We remember the birth, the awakening and the parinibbana of the Buddha, all on one full moon.', date: '2027-05-20', time: '06:30', city: 'Nagpur, Maharashtra' },
    invite: { blessing: 'नमो बुद्धाय', greeting: 'Namo Buddhay', hosts: 'Bhante Sumedh, Sheela & Milind Wankhede (demo)', request: 'invite you to spend the full moon day at', message: 'Come for the morning vandana, the shared kheer at noon or the lamps at night. Everyone is welcome, of any faith.' },
    events: [['Buddha Vandana', '06:30', '08:00', 'Trisharan and Panchsheel together, then twenty minutes of silent sitting.', 'White or light colours', '2027-05-20'], ['Dhamma talk & kheer', '11:00', '13:30', 'A short talk on metta, loving kindness. After it we share kheer and a simple meal.', '', '2027-05-20'], ['Lamps on the water', '18:45', '20:30', 'We walk round the stupa and float a lamp each as the moon comes up.', '', '2027-05-20']],
    venue: ['Jetavan Buddha Vihara (demo)', 'Kamptee Road, Nagpur, Maharashtra', 'By the lotus pond (demo)'],
    info: [['gift', 'Dana', 'Books and notebooks for the children’s library.'], ['food', 'Food', 'Vegetarian, cooked by volunteers.'], ['weather', 'May heat', 'Shaded seating, cold water and coolers all day.'], ['etiquette', 'In the hall', 'Shoes outside and phones silent, please.']],
    rsvp: 'We make one lotus lamp for every guest, so please tell us how many of you will come.', deadline: '2027-05-14', closing: ['Bhavatu Sabba Mangalam', 'May all beings be well. We will keep a lamp for you.', 'Jetavan Buddha Vihara']
  }
});
config.demo.gallery = { show: true, title: 'By the pond, last Vaishakha', items: [{ photo: 'asset:mother', caption: 'A blessing before the first lamp' }, { photo: 'asset:elder', caption: 'Aaji and Ajoba, after vandana' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  mother: { src: `${LIB}family-mother-blessing.webp`, alt: 'A sample photograph of a mother blessing her daughter' },
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of grandparents giving a blessing' }
};
export default config;
