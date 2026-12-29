// The look this design had until 2026-12-29T22:17:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Rongali (Bohag) Bihu. The guest taps the dhol; the pepa answers and a gamosa, white with red woven phul, is let down with the
// host's name on it. Japi, kopou phool (foxtail orchid) and tea slopes set the place.
// Art: scripts/art/d_bihu.py. Bohag Bihu 2027: Goru Bihu Wednesday 14 April, Manuh Bihu (1 Bohag, Assamese new year) Thursday 15 April 2027
// (Office Holidays Assam 2027; central list: 15 April).
export const config = design({
  id: 'bihu-001', name: 'Gamosa and Dhol', occasion: 'festivals', for: ['bihu'], titleSuffix: 'Rongali Bihu invitation',
  words: { name: 'Family, group or host name', sub: 'Line below (e.g. invites you for Rongali Bihu)', date: 'Bihu date', time: 'Start time' },
  card: { opens: 'Tap the dhol to begin', style: 'Traditional', palette: 'light',
    summary: 'A Rongali Bihu invitation: guests tap the dhol, the pepa answers, and a white gamosa with red woven flowers comes down with your family’s name.',
    features: ['Dhol and pepa opening', 'Hand-drawn gamosa weave, japi and kopou phool', 'Husori, jolpan and evening Bihu timings', 'Countdown to Manuh Bihu', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Bree Serif', 'Hind Siliguri:wght@400;600;700', 'Noto Serif Bengali:wght@600'],
  palette: { cotton: '#FFFDF8', red: '#B5121B', tea: '#2F6B3A', kopou: '#E58FC0', bamboo: '#C99A4C' },
  look: { foot: 'wide', cover: 'frame', cards: 'list', count: 'strip', info: 'grid' }, coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 530, 2.6], rsvp: { cam: [200, 590, 370], ar: 1.1 } },
  opening: { act: 'tap', kickerHi: 'ৰঙালী বিহুৰ শুভেচ্ছা', kickerLang: 'as', kicker: 'Bohag has come', sayKick: 'Rongali Bihu with', prompt: 'Tap the dhol', label: 'Invitation: Rongali Bihu',
    steps: [[900, 'gamosa'], [1500, 'dance']], nameAt: 2000, leaveAt: 5600, bits: { n: 18, cls: 'bhPhul' } },
  music: { mood: 'festive' },
  blessingLang: 'as',
  titles: { countdown: 'Until the first of Bohag', events: 'Our Manuh Bihu', venue: 'Our courtyard', info: 'Good to know', rsvp: 'Will you dance with us?' },
  demo: {
    cover: { partnerA: 'The Hazarika Family', subtitle: 'invites you home for Rongali Bihu', heading: 'Rongali Bihu 2027', message: 'Come and take a gamosa from Aita, eat too much pitha, and stay for the husori.', date: '2027-04-15', time: '10:00', city: 'Jorhat, Assam' },
    invite: { blessing: 'ৰঙালী বিহুৰ শুভেচ্ছা', greeting: 'Dear friends and family', hosts: 'Junmoni & Dipankar Hazarika (demo)', request: 'invite you to spend Manuh Bihu with', message: 'The cows had their turmeric bath on Goru Bihu. Now it is our turn for new clothes, blessings and a noisy courtyard.' },
    events: [['Blessings & jolpan', '10:00', '12:30', 'Aita gives each of you a bihuwan. Then doi, chira, gur, til pitha and laru.', 'Mekhela sador, dhoti or cotton'], ['Husori', '16:00', '17:30', 'The village team sings and dances in our courtyard with dhol, taal and pepa.'], ['Bihu evening', '18:00', '21:00', 'An open circle under the lights, then khar, rice and masor tenga.']],
    venue: ['Hazarika house (demo)', 'Cinnamara, Jorhat, Assam', 'Past the tea garden gate (demo)'],
    info: [['food', 'Food', 'Fish and vegetarian. Tell us which you eat.'], ['kids', 'Children', 'A small dhol is kept for them. Truly.'], ['transport', 'From town', 'Our van leaves the station at half past nine.'], ['weather', 'Rain', 'If it rains, we dance on the verandah.']],
    rsvp: 'Tell us how many are coming, so there is a gamosa for everyone.', deadline: '2027-04-10', closing: ['See you in Bohag', 'May your fields, your work and your home do well this year.', 'The Hazarikas']
  }
});
export default config;
