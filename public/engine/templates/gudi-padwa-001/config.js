import { design } from '../../kit.js';
// Gudi Padwa: the guest dresses the gudi (Paithani, neem, saakhar gathi, an upturned kalash) and it goes up over the lane at sunrise (own.js).
// Art: scripts/art/d_gudi_padwa.py and puja_pieces.py. Gudi Padwa 2027: Wednesday 7 April 2027, Shaka 1949 (Drik Panchang, Astromedha).
export const config = design({
  id: 'gudi-padwa-001', name: 'Gudi at Sunrise', occasion: 'festivals', for: ['gudi-padwa'], titleSuffix: 'Gudi Padwa invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you for Gudi Padwa)', date: 'Gudi Padwa date', time: 'Gudi puja time' },
  card: { opens: 'Dress the gudi and raise it', style: 'Traditional', palette: 'royal',
    summary: 'A Gudi Padwa invitation: guests dress the gudi with silk, neem, gathi and kalash, and it rises over the lane at sunrise. Then a shuttle weaves your Paithani border.',
    features: ['Dress-the-gudi opening', 'Paithani border woven on a loom', 'Timings in Marathi numerals', 'Hung-curd countdown', 'Family photos on the wada wall', 'Rickshaw directions with Google Maps', 'Notes as Puneri signboards', 'Guest RSVP on a gudi', 'Dhol and tasha to play'] },
  fonts: ['Rozha One', 'Anek Devanagari:wght@400;600;700'],
  palette: { silk: '#C2186B', peacock: '#0C7A78', zari: '#F4C443', dusk: '#5B2A7A', blush: '#FFF3F4' },
  look: { foot: 'scene', cover: 'split', cards: 'panel', count: 'big', info: 'list', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 460, 400], ar: 1 } },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-29T13:10:00Z',
  opening: { kickerHi: 'गुढीपाडव्याच्या हार्दिक शुभेच्छा', kickerLang: 'mr', kicker: 'Dress the gudi', sayKick: 'Happy Gudi Padwa from', prompt: 'Touch what goes on first', label: 'Invitation: Gudi Padwa at home' },
  blessingLang: 'mr',
  titles: { countdown: 'Until we raise the gudi', events: 'Padwa morning', venue: 'Our wada', info: 'A few small things', rsvp: 'Shall we expect you?' },
  demo: {
    cover: { partnerA: 'The Kelkar Family', subtitle: 'invites you to raise the gudi with us', heading: 'Gudi Padwa 2027', message: 'New year, new silk, and shrikhand from curd we hung last night. Come early and hold the bamboo.', date: '2027-04-07', time: '07:00', city: 'Pune, Maharashtra' },
    invite: { blessing: 'नववर्षाच्या शुभेच्छा', greeting: 'Dear friends and neighbours', hosts: 'Mrunal & Shreerang Kelkar (demo)', request: 'invite you to welcome the Marathi new year with', message: 'The gudi wears Aaji’s Paithani this year, the pink one from her own wedding. She will tell you about it if you ask. She will tell you even if you do not.' },
    events: [['Gudi puja', '07:00', '07:45', 'We raise the gudi at the gallery window and share neem with jaggery.', 'Nauvari, Paithani or kurta'], ['Shobha yatra', '08:30', '10:30', 'Walk with us behind the lezim and dhol-tasha to Laxmi Road.'], ['Padwa lunch', '12:30', '14:30', 'Shrikhand puri, batata bhaji, kakdi koshimbir and a short nap if you need it.']],
    venue: ['Kelkar Wada (demo)', 'Sadashiv Peth, Pune, Maharashtra', 'First floor, above the book shop (demo)'],
    info: [['etiquette', 'Shoes', 'Please leave them at the foot of the stairs.'], ['food', 'Food', 'Vegetarian. The shrikhand has kesar and velchi.'], ['transport', 'Getting here', 'Roads close for the yatra by eight. Come by rickshaw or on foot.'], ['clock', 'In the evening', 'We take the gudi down before sunset. You are welcome for that too.']],
    rsvp: 'Tell us how many puris to roll.', deadline: '2027-04-04', closing: ['Happy Gudi Padwa', 'May your gudi stand tall all year.', 'The Kelkars and Aaji']
  }
});
Object.assign(config.demo, {
  gallery: { show: true, title: 'On our wall', items: [{ photo: 'asset:elders', caption: 'Aaji and Aajoba, with Ishaan' }, { photo: 'asset:family', caption: 'Padwa morning, the year of the new camera' }, { photo: 'asset:mother', caption: 'New clothes and a blessing' }] }
});
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  elders: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of grandparents blessing a child' },
  family: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  mother: { src: `${LIB}family-mother-blessing.webp`, alt: 'A sample photograph of a mother blessing her daughter' }
};
export default config;
