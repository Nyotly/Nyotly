// The look this design had until 2026-12-29T13:10:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Ugadi: shadruchulu, the six tastes. On a red-oxide floor with muggu the guest drops neem flowers, jaggery, raw mango, tamarind,
// salt and green chilli into a bell-metal bowl, and they turn into Ugadi pachadi (bevu-bella in Karnataka).
// Art: scripts/art/d_ugadi.py. Ugadi 2027: Wednesday 7 April 2027, Shaka 1949, Plavanga nama samvatsara (Drik Panchang, Prokerala).
export const config = design({
  id: 'ugadi-001', name: 'Six Tastes', occasion: 'festivals', for: ['ugadi'], titleSuffix: 'Ugadi invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you for Ugadi)', date: 'Ugadi date', time: 'Puja time' },
  card: { opens: 'Add six tastes to the bowl', style: 'Traditional', palette: 'festive',
    summary: 'An Ugadi invitation: guests add neem, jaggery, mango, tamarind, salt and chilli to a bowl. It becomes pachadi, and your family’s name appears.',
    features: ['Make-the-pachadi opening', 'Original muggu, mango toran and six-taste artwork', 'What each taste stands for', 'Puja, panchangam and lunch timings', 'Countdown to Ugadi', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Ramaraja', 'Mandali', 'Noto Serif Telugu:wght@500;600'],
  palette: { mango: '#F3F7DA', leaf: '#2F6B1F', floor: '#8C3522', turmeric: '#F2C53A', jaggery: '#7A3E10' },
  look: { foot: 'scene', cover: 'card', cards: 'plain', count: 'tiles', info: 'grid' },
  live: true, acts: { leave: [200, 460, 2.4], rsvp: { cam: [200, 480, 400], ar: 1 } },
  opening: { act: 'each', kickerHi: 'ఉగాది శుభాకాంక్షలు', kickerLang: 'te', kicker: 'The new year begins with a spoonful', sayKick: 'Happy Ugadi from', prompt: 'Drop in all six tastes', label: 'Invitation: Ugadi at home',
    steps: [[150, 'mix'], [700, 'bloom']], nameAt: 1700, leaveAt: 5400, bits: { n: 18, cls: 'ugPuvvu' } },
  music: { mood: 'festive' },
  blessingLang: 'te',
  order: ['cover', 'invite', 'custom', 'countdown', 'events', 'venue', 'family', 'gallery', 'info', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The new year starts in', events: 'Ugadi morning', venue: 'Where to come', info: 'Good to know', rsvp: 'Will you taste it with us?' },
  demo: {
    cover: { partnerA: 'The Kandukuri Family', subtitle: 'invites you to begin the year with us', heading: 'Ugadi 2027', message: 'Come for a spoon of pachadi, the new panchangam and a long lunch on banana leaves.', date: '2027-04-07', time: '08:30', city: 'Vijayawada, Andhra Pradesh' },
    invite: { blessing: 'శ్రీ ప్లవంగ నామ సంవత్సర ఉగాది శుభాకాంక్షలు', greeting: 'Dear family and friends', hosts: 'Lalitha & Ramesh Kandukuri (demo)', request: 'invite you to celebrate Ugadi with', message: 'Our mango tree has given early this year. The leaves are for the door, the first mangoes are for the pachadi, and the rest are for you.' },
    events: [['Puja & pachadi', '08:30', '09:30', 'Everyone gets a spoonful before anything else.', 'Something new'], ['Panchanga sravanam', '10:30', '11:30', 'Our purohit reads what the new year holds, sign by sign.'], ['Ugadi lunch', '12:30', '14:30', 'Pulihora, mango pappu, garelu and hot bobbatlu with ghee.']],
    venue: ['Kandukuri house (demo)', 'Moghalrajpuram, Vijayawada, Andhra Pradesh', 'Blue gate opposite the park (demo)'],
    info: [['food', 'Food', 'All vegetarian. Tell us about allergies.'], ['kids', 'Children', 'Chalk and colours are ready for a muggu contest.'], ['etiquette', 'Shoes', 'Please leave them on the verandah.'], ['parking', 'Parking', 'On the park side of the road.']],
    rsvp: 'Tell us how many, so we can roll enough bobbatlu.', deadline: '2027-04-04', closing: ['Happy Ugadi', 'May the sweet and the bitter both do you good this year.', 'The Kandukuris']
  }
});
// one line per taste (theme.css gives line 1 to 6 its colour)
config.demo.custom = { show: true, items: [{ title: 'Six tastes, one year', text: 'Neem flower · bitter · for the hard days\nJaggery · sweet · for joy\nRaw mango · tangy · for surprises\nTamarind · sour · for patience\nSalt · salty · for interest in life\nChilli · hot · for moments of anger\nEvery home explains them a little differently. All of them put the six in one bowl.' }] };
export default config;
