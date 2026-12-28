// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// 60th birthday: an old banyan at dusk with sixty lanterns, one for each year. The guest holds the screen and they light up from
// the trunk outwards; the garlanded swing waits for the grandchildren. General for any family; the Shashtipoorthi / Shashtiabdapoorthi
// puja is offered as an option in "Good to know". Art: scripts/art/d_60th_birthday.py. Demo date: Sunday 5 December 2027.
export const config = design({
  id: '60th-birthday-001', name: 'Sixty Lanterns', occasion: 'birthday', for: ['60th-birthday'], titleSuffix: '60th birthday invitation',
  words: { name: 'Birthday person’s name', sub: 'Line below the name (e.g. sixty years young)', date: 'Celebration date', time: 'Celebration time' },
  card: { opens: 'Hold to light sixty lanterns', style: 'Playful', palette: 'festive',
    summary: 'A 60th birthday invitation under a banyan tree: guests hold to light sixty lanterns, one for every year, beside the grandchildren’s swing.',
    features: ['Sixty-lantern opening', 'Original banyan tree artwork', 'Family lunch and evening plan', 'Countdown to the day', 'Venue with Google Maps', 'Guest RSVP', 'Background music'] },
  fonts: ['Laila:wght@500;600;700', 'Hind:wght@400;500;600;700'],
  palette: { light: '#FFF1D0', banyan: '#17553A', amber: '#F39A1E', coral: '#B5312F', bark: '#6E4A2E' },
  look: { foot: 'wide', cover: 'frame', cards: 'path', count: 'round', info: 'chips' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 640, 2.6], rsvp: { cam: [200, 560, 380], ar: 1 } },
  opening: { act: 'hold', holdMs: 2400, kicker: 'One lantern for every year', sayKick: 'Come and celebrate', prompt: 'Hold to light the tree', label: 'Invitation: a 60th birthday celebration',
    steps: [[100, 'sway']], nameAt: 700, bits: { n: 16, cls: 'bybits' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'The lanterns go up in', events: 'The day together', venue: 'Under the banyan', family: 'With love from', rsvp: 'Will you sit with us?' },
  demo: {
    cover: { partnerA: 'Srinivas Raghavan', subtitle: 'sixty years young', heading: 'Three generations invite you', message: 'Teacher, gardener, champion of carrom. Appa turns sixty and the whole family is coming home.', date: '2027-12-05', time: '11:00', city: 'Mysuru, Karnataka' },
    invite: { blessing: '', greeting: 'Dear family and friends', hosts: 'Lakshmi, Deepa, Karthik & the grandchildren (demo)', request: 'invite you to celebrate Appa’s sixtieth birthday', message: 'Come for lunch, stay until the lanterns are lit. His old students are especially welcome.' },
    events: [['Coffee and stories', '11:00', '12:30', 'Filter coffee, and sixty photographs hung on the tree.'], ['Lunch on banana leaves', '12:30', '14:30', 'A full Mysuru vegetarian meal with two kinds of payasa.', 'Bright cottons or silks'], ['Carrom and swing time', '15:00', '17:30', 'Beat Appa if you can. The swing belongs to the children.'], ['Lanterns and cake', '18:00', '19:30', 'We light sixty lanterns together and sing.']],
    venue: ['Banyan Farm (demo)', 'Off the Bannur Road, Mysuru, Karnataka', 'Turn left at the big well (demo)'],
    info: [['info', 'Shashtipoorthi', 'A small family homa is at 8 am. Join us if you wish.'], ['accessible', 'For our elders', 'Chairs with arms, a ramp and a room to rest.'], ['gift', 'A plant, not a present', 'Bring a cutting from your garden for his.'], ['transport', 'Bus from the city', 'Leaves the railway station at 10:15 and returns at 8 pm.']],
    rsvp: 'Tell us how many leaves to lay for lunch.', deadline: '2027-11-25', closing: ['There is room in the shade', 'You are part of these sixty years. Come and sit with us.', 'The Raghavan family']
  }
});
export default config;
