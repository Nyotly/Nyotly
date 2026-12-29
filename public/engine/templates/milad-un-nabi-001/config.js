import { design } from '../../kit.js';
// Milad-un-Nabi: a mohalla lane at night. The guest draws a finger along the lane and its green and white lights come on where it passes,
// up to the Green Dome and a white minaret of Madinah. No people and no picture of the Prophet, on purpose.
// No background music either: many families prefer only naat on this day.
// Art: scripts/art/d_milad_un_nabi.py and puja_pieces.py. 12 Rabi al-Awwal 2027 in India: expected Sunday 15 August 2027 (Government of India list), by moon sighting.
export const config = design({
  id: 'milad-un-nabi-001', name: 'Noor ki Gali', occasion: 'puja', for: ['milad-un-nabi'], titleSuffix: 'Milad-un-Nabi invitation',
  words: { name: 'Family, mosque or committee name', sub: 'Line below (e.g. invites you to a Milad gathering)', date: 'Milad date', time: 'Gathering from' },
  card: { opens: 'Draw light along the lane', style: 'Traditional', palette: 'festive',
    summary: 'A Milad-un-Nabi invitation: the lane is dark until your guest’s finger passes; then its green and white lights come on, up to the Green Dome of Madinah.',
    features: ['Lights that follow the finger', 'Roses over the lane', 'Border that draws itself', 'Days counted in bulbs', 'Gates of light for the programme', 'Photos inside a rose', 'A signpost for the way', 'Rose water for every note', 'Ration box with the guest’s name', 'Quiet: no music and no sounds'] },
  fonts: ['Aref Ruqaa:wght@400;700', 'Hind:wght@400;600;700', 'Noto Nastaliq Urdu:wght@500'],
  palette: { forest: '#14593A', white: '#F5FAF6', rose: '#A92C55', light: '#2F9463', night: '#07301F' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'جشنِ عید میلاد النبی ﷺ', kickerLang: 'ur', kicker: 'The lane is waiting for light', sayKick: 'Milad Mubarak from', prompt: 'Draw along the lane', label: 'Invitation: Milad-un-Nabi gathering' },
  music: { enabled: false },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until we gather', events: 'Naat, durood & niaz', venue: 'The lane', info: 'Please note', rsvp: 'Will you join us?' },
  demo: {
    cover: { partnerA: 'Noor Manzil Mohalla', subtitle: 'invites you to a Milad gathering', heading: 'Eid Milad-un-Nabi Mubarak', message: 'An evening of naat under the lights, then a morning of durood, sharing and food.', date: '2027-08-15', time: '10:30', city: 'Bhopal, Madhya Pradesh' },
    invite: { blessing: 'صلی اللہ علیہ وسلم', greeting: 'Assalamu alaikum', hosts: 'Rukhsana & Naeem Ansari, for the lane committee (demo)', request: 'invite you to remember the Prophet, peace be upon him, with us', message: 'All neighbours are welcome, of every faith. The date follows the moon. If it changes we will send a message.' },
    events: [['Lights & naat', '20:30', '22:30', 'The lane is lit after Isha. Children recite first, then the elders.', '', '2027-08-14'], ['Seerat talk & durood', '10:30', '12:00', 'A short talk on his kindness to neighbours, then durood and dua together.', 'Modest dress'], ['Ration & book drive', '12:00', '13:15', 'We pack dry rations and school books for forty families.'], ['Niaz', '13:45', '15:30', 'Everyone eats together after Zuhr: veg and chicken pulao, and zarda.']],
    venue: ['Noor Manzil courtyard (demo)', 'Near Taj-ul-Masajid, Bhopal, Madhya Pradesh', 'Enter by the green gate (demo)'],
    info: [['etiquette', 'Seating', 'Shoes stay at the gate. There is separate space for women and for families.'], ['gift', 'Bring to share', 'Rice, dal, or a school book in good condition.'], ['info', 'Independence Day', 'Flag hoisting is at the lane gate at half past eight.'], ['accessible', 'Easy access', 'Chairs and a ramp are at the front row.']],
    rsvp: 'Tell us how many will eat, so that nothing is wasted.', deadline: '2027-08-11', closing: ['Milad Mubarak', 'May his kindness guide our homes. We will keep the lights on for you.', 'Noor Manzil Mohalla']
  }
});
config.demo.gallery = { show: true, title: 'The lane, last year', items: [{ photo: 'asset:elder', caption: 'After Isha, before the naat' }, { photo: 'asset:kids', caption: 'They hung the last string' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  elder: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' }
};
export default config;
