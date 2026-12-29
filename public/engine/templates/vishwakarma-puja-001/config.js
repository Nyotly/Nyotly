import { design } from '../../kit.js';
// Vishwakarma Puja: a small engineering works dressed for the puja. The guest sets the missing gear in its place; a real gear
// train (24, 16 and 12 teeth, turning at the right speeds) starts and Bengal's puja-day kites climb over the roof (own.js).
// Art: scripts/art/d_vishwakarma_puja.py and puja_pieces.py. Vishwakarma Puja 2027 (Kanya Sankranti): Friday 17 September (prokerala.com, two pages).
export const config = design({
  id: 'vishwakarma-puja-001', name: 'Workshop Kites', occasion: 'puja', for: ['vishwakarma-puja'], titleSuffix: 'Vishwakarma Puja invitation',
  words: { name: 'Workshop, factory or host name', sub: 'Line below (e.g. invites you for Vishwakarma Puja)', date: 'Puja date', time: 'Puja time' },
  card: { opens: 'Set the last gear in place', style: 'Playful', palette: 'festive',
    summary: 'A Vishwakarma Puja invitation: one gear is missing from the machine. Your guest sets it in, the teeth meet, and the whole workshop starts to turn.',
    features: ['Gears that truly mesh', 'Whistle that sends up the kites', 'Letter as a blueprint', 'Counting wheels for the days', 'Programme on a conveyor', 'Photos let down by a crane', 'Tools on their board', 'Press that stamps the guest’s name', 'A last nut to tighten'] },
  fonts: ['Big Shoulders Display:wght@600;700;800', 'Barlow:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { steel: '#1D4C6C', sky: '#8FD0EA', orange: '#F08A14', copper: '#B4501A', paper: '#EDF4F8' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: '॥ ॐ विश्वकर्मणे नमः ॥', kicker: 'One gear is missing', sayKick: 'Vishwakarma Puja at', prompt: 'Set the gear in its place', label: 'Invitation: Vishwakarma Puja at the workshop' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the lamps are lit', events: 'Order of the day', venue: 'Find the workshop', info: 'On the shop floor', rsvp: 'Shall we count you in?' },
  demo: {
    cover: { partnerA: 'Dutta Engineering Works', subtitle: 'invites you for Vishwakarma Puja', heading: 'Forty years at the lathe', message: 'On this one day the machines rest. We clean them, garland them and thank the hands that run them. Come and eat with us.', date: '2027-09-17', time: '10:00', city: 'Howrah, West Bengal' },
    invite: { blessing: '॥ ॐ विश्वकर्मणे नमः ॥', greeting: 'Dear customers, suppliers & neighbours', hosts: 'Tapan Dutta, Farida Khatun and the shop floor team (demo)', request: 'invite you to the puja at our workshop', message: 'My father started here in 1987 with one lathe and a borrowed vice. That lathe still gets the first garland.' },
    events: [['Machine cleaning & garlands', '08:00', '09:30', 'For the team and their children. Cotton waste, brass polish and marigolds are ready.'], ['Puja & pushpanjali', '10:00', '11:30', 'Every tool in the shop gets a tilak, from the big press to the smallest file.'], ['Lunch for everyone', '12:30', '14:30', 'Khichuri, mixed labra, papad, tomato chutney and hot jilipi.'], ['Kites on the roof', '15:00', '17:30', 'Bring your latai. The stairs are beside the store room.']],
    venue: ['Dutta Engineering Works (demo)', 'Belilious Road, Howrah, West Bengal', 'Blue gate opposite the tea stall (demo)'],
    info: [['info', 'No work today', 'All machines stay off. Please do not start one for a photo.'], ['parking', 'Parking', 'In the loading yard. No lorries that day.'], ['gift', 'Children', 'Closed shoes on the shop floor, please.'], ['food', 'Food', 'Vegetarian lunch, cooked in our own yard.']],
    rsvp: 'Tell us how many are coming, so the cook can plan.', deadline: '2027-09-14', closing: ['Come, the kites are ready', 'May your tools stay sharp and your hands stay safe all year.', 'Everyone at Dutta Engineering']
  }
});
config.demo.gallery = { show: true, title: 'On the shop floor, last year', items: [{ photo: 'asset:photo', caption: 'After the pushpanjali' }, { photo: 'asset:kids', caption: 'The youngest on the roof' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' }
};
export default config;
