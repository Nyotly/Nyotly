import { design } from '../../kit.js';
// Sixty Lanterns: hold the screen and an old banyan lights up, one lantern for every year. Then a swing to push, an invitation served on a leaf, the rings of the trunk and a carrom board that works.
export const config = design({
  id: '60th-birthday-001', name: 'Sixty Lanterns', occasion: 'birthday', for: ['60th-birthday'], titleSuffix: '60th birthday invitation',
  words: { name: 'Birthday person’s name', sub: 'Line below the name (e.g. sixty years young)', date: 'Celebration date', time: 'Celebration time' },
  card: { opens: 'Hold to light sixty lanterns', style: 'Playful', palette: 'festive',
    summary: 'A 60th birthday under an old banyan: hold to light sixty lanterns, push the swing, play the birthday champion at carrom and plant a yes in a clay pot.',
    features: ['Sixty lanterns that light as you hold', 'A swing to push under the tree', 'The invitation served on a banana leaf', 'A life told in tree rings', 'The sun crossing the farm through the day', 'A carrom board you can play', 'Photographs opening like leaves', 'A bus that drives you to the farm', 'Notes on a blackboard with a duster', 'A plant that grows when a guest says yes', 'A last lantern to light'] },
  fonts: ['Laila:wght@500;600;700', 'Mukta:wght@400;500;600;700'],
  palette: { light: '#FFF1D0', banyan: '#17553A', amber: '#F39A1E', coral: '#B5312F', bark: '#6E4A2E' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'One lantern for every year', sayKick: 'Come and celebrate', prompt: 'Hold to light the tree', label: 'Invitation: a 60th birthday celebration' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Days to beat the champion', events: 'The day together', venue: 'Under the banyan', family: 'With love from', rsvp: 'Will you grow with us?' },
  demo: {
    cover: { partnerA: 'Srinivas Raghavan', subtitle: 'sixty years young', heading: 'Three generations invite you', message: 'Teacher, gardener, champion of carrom. Appa turns sixty and the whole family is coming home.', date: '2027-12-05', time: '11:00', city: 'Mysuru, Karnataka' },
    invite: { blessing: '', greeting: 'Dear family and friends', hosts: 'Lakshmi, Deepa, Karthik & the grandchildren (demo)', request: 'invite you to celebrate Appa’s sixtieth birthday', message: 'Come for lunch, stay until the lanterns are lit. His old students are especially welcome.' },
    events: [['Coffee and stories', '11:00', '12:30', 'Filter coffee, and sixty photographs hung on the tree.'], ['Lunch on banana leaves', '12:30', '14:30', 'A full Mysuru vegetarian meal with two kinds of payasa.', 'Bright cottons or silks'], ['Carrom and swing time', '15:00', '17:30', 'Beat Appa if you can. The swing belongs to the children.'], ['Lanterns and cake', '18:00', '19:30', 'We light sixty lanterns together and sing.']],
    venue: ['Banyan Farm (demo)', 'Off the Bannur Road, Mysuru, Karnataka', 'Turn left at the big well (demo)'],
    info: [['info', 'Shashtipoorthi', 'A small family homa is at 8 am. Join us if you wish.'], ['accessible', 'For our elders', 'Chairs with arms, a ramp and a room to rest.'], ['gift', 'A plant, not a present', 'Bring a cutting from your garden for his.'], ['transport', 'Bus from the city', 'Leaves the railway station at 10:15 and returns at 8 pm.']],
    rsvp: 'Tell us how many leaves to lay for lunch.', deadline: '2027-11-25', closing: ['There is room in the shade', 'You are part of these sixty years. Come and sit with us.', 'The Raghavan family']
  }
});
Object.assign(config.demo, {
  star: { show: true, title: 'Sixty rings', photo: 'asset:appa', line: 'Appa, with Amma, who keeps the score', text: '', facts: [{ k: 'Taught', v: 'Mathematics, 34 years' }, { k: 'Planted', v: 'Every tree on this road' }, { k: 'Unbeaten at', v: 'Carrom, he says' }] },
  gallery: { show: true, title: 'Grown on this tree', items: [{ photo: 'asset:bless', caption: 'The youngest gets a blessing' }, { photo: 'asset:three', caption: 'Three generations, one cake' }, { photo: 'asset:cam', caption: 'The Sunday visitors' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  appa: { src: `${LIB}06-seniors/couple-sixties-pastel-e.webp`, alt: 'A sample portrait' },
  bless: { src: `${LIB}32-family-moments/family-grandparents-blessing.webp`, alt: 'Grandparents blessing a boy' },
  three: { src: `${LIB}32-family-moments/family-three-generations.webp`, alt: 'Three generations with a cake' },
  cam: { src: `${LIB}32-family-moments/family-photo.webp`, alt: 'A family with a camera' }
};
export default config;
