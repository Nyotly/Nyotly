// The look this design had until 2026-12-29T23:44:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Hartalika Teej: one touch lowers the phulera (the canopy of five kinds of flowers) over a shivling shaped from river sand, then the
// four lamps of the night watch are lit one by one. Art: scripts/art/d_hartalika_teej.py.
// Hartalika Teej 2027: Friday 3 September (Bhadrapada Shukla Tritiya; Drik Panchang, hindutone.com), the day before Ganesh Chaturthi.
export const config = design({
  id: 'hartalika-teej-001', name: 'Phulera', occasion: 'festivals', for: ['hartalika-teej'], titleSuffix: 'Hartalika Teej invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you to the Teej puja)', date: 'Hartalika Teej date', time: 'Puja time' },
  card: { opens: 'Lower the flower canopy', style: 'Traditional', palette: 'dark',
    summary: 'One touch lowers a canopy of five flowers over a shivling made of sand. Four lamps light for the night vigil and the invitation opens.',
    features: ['Phulera opening', 'Original sand shivling and flower canopy', 'Puja, katha and jagran timings', 'Countdown to the puja', 'Venue with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Laila:wght@500;600;700', 'Hind:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { night: '#0B3227', leaf: '#1B6049', bangle: '#D62A45', tuberose: '#F4F0DC', lamp: '#F0C24B' },
  look: { foot: 'wide', cover: 'full', cards: 'path', count: 'line', info: 'chips' }, coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 520, 2.6], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'tap', kickerHi: 'ॐ उमामहेश्वराभ्यां नमः', kicker: 'A night of flowers', sayKick: 'Hartalika Teej with', prompt: 'Touch to lower the phulera', label: 'Invitation: Hartalika Teej puja and jagran',
    steps: [[50, 'down'], [1500, 'l0'], [1800, 'l1'], [2100, 'l2'], [2400, 'l3'], [2500, 'lit']], nameAt: 1900, leaveAt: 5600, bits: { n: 18, cls: 'tj-petals' } },
  music: { mood: 'devotional' },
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
export default config;
