import { design } from '../../kit.js';
// Rongali (Bohag) Bihu: the guest slides three bamboo poles out of a village gate and the husori is already in the courtyard (own.js).
// Art: scripts/art/d_bihu.py and puja_pieces.py. Bohag Bihu 2027: Goru Bihu Wednesday 14 April, Manuh Bihu (1 Bohag, Assamese new year) Thursday 15 April 2027
// (Office Holidays Assam 2027; central list: 15 April).
export const config = design({
  id: 'bihu-001', name: 'Gamosa and Dhol', occasion: 'festivals', for: ['bihu'], titleSuffix: 'Rongali Bihu invitation',
  words: { name: 'Family, group or host name', sub: 'Line below (e.g. invites you for Rongali Bihu)', date: 'Bihu date', time: 'Start time' },
  card: { opens: 'Slide the bamboo gate open', style: 'Traditional', palette: 'light',
    summary: 'A Rongali Bihu invitation: guests slide three bamboo poles out of the gate, and the dhol, the dancers and your family’s name are waiting in the courtyard.',
    features: ['Bamboo gate opening', 'Husori that dances at a touch', 'Invitation woven into a gamosa', 'Japi countdown to spin', 'Mats that unroll for each event', 'Photos on bamboo swings', 'Painted map that travels', 'Notes on a plate of pitha', 'A gamosa with the guest’s name', 'Dhol, taal and pepa to play'] },
  fonts: ['Bree Serif', 'Hind Siliguri:wght@400;600;700', 'Noto Serif Bengali:wght@600'],
  palette: { cotton: '#FFFDF8', red: '#B5121B', tea: '#2F6B3A', kopou: '#E58FC0', bamboo: '#C99A4C' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-29T22:17:00Z',
  opening: { kickerHi: 'ৰঙালী বিহুৰ শুভেচ্ছা', kickerLang: 'as', kicker: 'The gate is only bamboo', sayKick: 'Rongali Bihu with', prompt: 'Slide a pole out', label: 'Invitation: Rongali Bihu' },
  blessingLang: 'as',
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'On the swing, last Bohag', items: [{ photo: 'asset:kids', caption: 'Higher, she said' }, { photo: 'asset:family', caption: 'All of us, for once' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' },
  family: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' }
};
export default config;
