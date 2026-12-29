// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Gudi Padwa: the gudi goes up. From the carved gallery of an old Pune wada the guest pulls the gudi into the sunrise: bamboo, a
// Paithani with peacock border, neem and mango leaves, saakhar gathi, an upturned kalash. Then the rangoli and the neighbours' gudis appear.
// Art: scripts/art/d_gudi_padwa.py. Gudi Padwa 2027: Wednesday 7 April 2027, Shaka 1949 (Drik Panchang, Astromedha).
export const config = design({
  id: 'gudi-padwa-001', name: 'Gudi at Sunrise', occasion: 'festivals', for: ['gudi-padwa'], titleSuffix: 'Gudi Padwa invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you for Gudi Padwa)', date: 'Gudi Padwa date', time: 'Gudi puja time' },
  card: { opens: 'Pull up to raise the gudi', style: 'Traditional', palette: 'royal',
    summary: 'A Gudi Padwa invitation: guests raise a gudi of Paithani silk, neem and saakhar gathi into the sunrise, and your family’s name appears above it.',
    features: ['Raise-the-gudi opening', 'Original Paithani, kalash and wada artwork', 'Gudi puja, shobha yatra and lunch timings', 'Countdown to Padwa morning', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Rozha One', 'Anek Devanagari:wght@400;600;700'],
  palette: { silk: '#C2186B', peacock: '#0C7A78', zari: '#F4C443', dusk: '#5B2A7A', blush: '#FFF3F4' },
  look: { foot: 'scene', cover: 'split', cards: 'panel', count: 'big', info: 'list', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 460, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 220, dir: -1 }, kickerHi: 'गुढीपाडव्याच्या हार्दिक शुभेच्छा', kickerLang: 'mr', kicker: 'It is almost sunrise', sayKick: 'Happy Gudi Padwa from', prompt: 'Pull up to raise the gudi', label: 'Invitation: Gudi Padwa at home',
    steps: [[100, 'rang'], [700, 'mini']], nameAt: 1400, leaveAt: 5000, bits: { n: 20, cls: 'gpPak' } },
  music: { mood: 'festive' },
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
export default config;
