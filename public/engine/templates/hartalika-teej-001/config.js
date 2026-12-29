import { design } from '../../kit.js';
// Hartalika Teej: the guest shapes the shivling from falling river sand; the phulera (the canopy of five kinds of flowers) comes down and
// the four lamps of the night watch are lit (own.js). Art: scripts/art/d_hartalika_teej.py and puja_pieces.py.
// Hartalika Teej 2027: Friday 3 September (Bhadrapada Shukla Tritiya; Drik Panchang, hindutone.com), the day before Ganesh Chaturthi.
export const config = design({
  id: 'hartalika-teej-001', name: 'Phulera', occasion: 'festivals', for: ['hartalika-teej'], titleSuffix: 'Hartalika Teej invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you to the Teej puja)', date: 'Hartalika Teej date', time: 'Puja time' },
  card: { opens: 'Shape the shivling from river sand', style: 'Traditional', palette: 'dark',
    summary: 'A Hartalika Teej invitation: river sand falls from your guest’s hand and becomes the shivling. Then the canopy of five flowers comes down and the lamps are lit.',
    features: ['Sand that takes shape under a finger', 'Phulera of five flowers', 'Letter under four lamps', 'Days in a ring of flowers', 'A sky that moves from dusk to dawn', 'Photos behind flower strings', 'Lamps along the river', 'Notes in glass bangles', 'A wave brings the guest’s name', 'Four watches to stay awake'] },
  fonts: ['Laila:wght@500;600;700', 'Hind:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { night: '#0B3227', leaf: '#1B6049', bangle: '#D62A45', tuberose: '#F4F0DC', lamp: '#F0C24B' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-29T23:44:00Z',
  opening: { kickerHi: 'ॐ उमामहेश्वराभ्यां नमः', kicker: 'A night of flowers', sayKick: 'Hartalika Teej with', prompt: 'Let the river sand fall', label: 'Invitation: Hartalika Teej puja and jagran' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The puja begins in', events: 'Evening to first light', venue: 'Where we gather', info: 'For the vrat and the vigil', rsvp: 'Will you keep the night with us?' },
  demo: {
    cover: { partnerA: 'The Tripathi Family', subtitle: 'invites you to the Hartalika Teej puja', heading: 'Har Har Mahadev', message: 'We shape the shivling from river sand, hang the phulera and sing until morning.', date: '2027-09-03', time: '18:30', city: 'Lucknow, Uttar Pradesh' },
    invite: { blessing: 'ॐ नमः शिवाय', greeting: 'Dear sisters, aunts and friends', hosts: 'Shobha & Girish Tripathi (demo)', request: 'invite you to keep Hartalika Teej with us', message: 'New brides, daughters home for the festival and all who are fasting are welcome. The puja, the katha and the songs are for everyone.' },
    events: [['Mehndi & shringar', '16:00', '18:00', 'Two mehndi artists, glass bangles in every size, and green tea for those who are not fasting.', 'Green or red'], ['Puja & vrat katha', '18:30', '20:30', 'We worship Shiva and Parvati under the phulera and listen to the katha together.'], ['Jagran', '21:00', '04:30', 'Kajri, bhajans and dholak through the night. A lamp is lit for each watch.'], ['Visarjan & paran', '05:45', '07:30', 'The last aarti, then the fast is opened with fruit, halwa and chai.', '', '2027-09-04']],
    venue: ['Tripathi home (demo)', 'Indira Nagar, Lucknow, Uttar Pradesh', 'The house with the neem tree (demo)'],
    info: [['gift', 'Suhaag basket', 'Bring bangles or sindoor to offer, if you wish.'], ['medical', 'If you are fasting', 'Rest whenever you like. There is a quiet room with fans.'], ['food', 'Food', 'Vegetarian dinner for family who are not fasting. No onion or garlic.'], ['stay', 'Staying the night', 'Mattresses and pillows are ready in the hall.']],
    rsvp: 'Tell us how many are coming and who will stay for the jagran.', deadline: '2027-08-30', closing: ['Har Har Mahadev', 'May Shiva and Parvati bless your home. Come early for the mehndi.', 'The Tripathis']
  }
});
config.demo.gallery = { show: true, title: 'The night, last year', items: [{ photo: 'asset:mother', caption: 'Mehndi, before the puja' }, { photo: 'asset:elder', caption: 'The first aarti of the day' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  mother: { src: `${LIB}family-mother-hug.webp`, alt: 'A sample photograph of a mother and child' },
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' }
};
export default config;
