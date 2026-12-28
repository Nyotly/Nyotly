import { design } from '../../kit.js';
// Out of Office: pull the tie loose, let the tide take the desk, and end the day by pulling down the sun.
export const config = design({
  id: 'retirement-party-001', name: 'Out of Office', occasion: 'birthday', for: ['retirement-party'], titleSuffix: 'Retirement Party invitation',
  words: { name: 'Name of the person retiring', sub: 'Line below (e.g. retires after 36 years)', date: 'Party date', time: 'Starts at' },
  card: { opens: 'Pull the tie loose', style: 'Modern', palette: 'light',
    summary: 'A retirement told at the seaside: pull the tie loose, watch the tide carry the desk away, cross out the old meetings, and pull the sun down yourself.',
    features: ['A tie that lifts the office blind', 'A tide that takes the desk away', 'An out of office reply as the invitation', 'A staff badge that swings and turns', 'An agenda with every meeting crossed out', 'Days written in the sand', 'A slide projector for photographs', 'Surfboards for directions', 'Notes inside beach huts', 'A time clock for the reply', 'A sunset guests can pull down'] },
  fonts: ['Shrikhand', 'Figtree:wght@400;500;600;700;800'],
  palette: { slate: '#43525F', sea: '#1F7F78', mist: '#CDEBDD', sand: '#F6E6C6', coral: '#E8705A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'It is six o’clock', sayKick: 'No more meetings for', prompt: 'Pull the tie down', label: 'Invitation: retirement party' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'The long weekend starts in', events: 'The only agenda left', venue: 'Where we are meeting', info: 'Before you come', rsvp: 'Shall we save you a chair?' },
  demo: {
    cover: { partnerA: 'Mohan Shenoy', subtitle: 'retires after thirty-six years', heading: 'Retirement party', message: 'The alarm clock has been given away. Come and celebrate the man who never once missed the 8:10 bus.', date: '2027-12-04', time: '17:30', city: 'Mangaluru, Karnataka' },
    invite: { greeting: 'Dear colleagues, neighbours and family', hosts: 'Sudha, Nikhil & Pallavi Shenoy (demo)', request: 'invite you to an evening in honour of', message: 'Papa joined the port office in 1991 as a junior clerk and signs out on 30 November as its superintendent. He wants to learn swimming, grow jasmine and read the whole newspaper, in that order.' },
    events: [['Coffee and goli baje', '17:30', '18:30', 'Hot from the kitchen, with coconut chutney. Come straight from work if you like.'], ['Thirty-six years in twelve photos', '18:30', '19:30', 'Nikhil shows the pictures. Anyone may add a story, and Papa may object.'], ['Dinner by the lawn', '19:30', '22:00', 'Neer dosa, chicken ghee roast, a full vegetarian spread and ice cream.', 'Anything but a tie']],
    venue: ['Seabreeze Lawns (demo)', 'Panambur Beach Road, Mangaluru, Karnataka', 'Second gate after the fishing jetty road (demo)'],
    info: [['gift', 'Gifts', 'Please, no wall clocks. A plant or a book is perfect.'], ['camera', 'Old photos', 'Send us any office picture you have by 25 November.'], ['accessible', 'Easy access', 'Ramp at the entrance and chairs with backs for seniors.'], ['parking', 'Parking', 'Space for sixty cars inside the second gate.']],
    rsvp: 'Tell us how many of you are coming, so there is a chair and a hot dosa for each.', deadline: '2027-11-27', closing: ['See you at sundown', 'Thank you for walking beside him all these years. Now come and sit down with him.', 'Sudha, Nikhil and Pallavi']
  }
});
Object.assign(config.demo, {
  star: { show: true, title: 'Return your badge', photo: 'asset:mohan', line: 'Never once missed the 8:10 bus', text: '', facts: [{ k: 'Joined', v: '1991, junior clerk' }, { k: 'Cups of office tea', v: 'About twenty thousand' }, { k: 'First plan', v: 'Learn to swim' }] },
  gallery: { show: true, title: 'Next slide, please', items: [{ photo: 'asset:elders', caption: 'He said one photo. We took ninety' }, { photo: 'asset:cake', caption: 'Accounts brought the cake' }, { photo: 'asset:bless', caption: 'The new management' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  mohan: { src: `${LIB}04-adults/man-navy-waistcoat-d.webp`, alt: 'A sample portrait' },
  elders: { src: `${LIB}32-family-moments/family-three-generations.webp`, alt: 'Three generations together' },
  cake: { src: `${LIB}23-birthday-moments/moment-family-cake.webp`, alt: 'A family with a cake' },
  bless: { src: `${LIB}32-family-moments/family-grandparents-blessing.webp`, alt: 'Grandparents with a child' }
};
export default config;
