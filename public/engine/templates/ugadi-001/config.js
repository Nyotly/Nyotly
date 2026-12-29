import { design } from '../../kit.js';
// Ugadi: the guest strings mango leaves across a turmeric doorway and it opens on the new year; the six tastes go into one bowl on the page (own.js).
// Art: scripts/art/d_ugadi.py and puja_pieces.py. Ugadi 2027: Wednesday 7 April 2027, Shaka 1949, Plavanga nama samvatsara (Drik Panchang, Prokerala).
export const config = design({
  id: 'ugadi-001', name: 'Six Tastes', occasion: 'festivals', for: ['ugadi'], titleSuffix: 'Ugadi invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you for Ugadi)', date: 'Ugadi date', time: 'Puja time' },
  card: { opens: 'Hang the mango leaves', style: 'Traditional', palette: 'festive',
    summary: 'An Ugadi invitation: guests string mango leaves across the door and it opens on a koel in the mango tree. Then six tastes go into one bowl of pachadi.',
    features: ['Mango-leaf toran opening', 'A koel that answers', 'Panchangam that opens', 'Six tastes to mix into pachadi', 'Mango that ripens until the day', 'Morning plan in a tiffin carrier', 'Photos framed by wood blocks', 'Venue with Google Maps', 'Guest RSVP on the threshold'] },
  fonts: ['Ramaraja', 'Mandali', 'Noto Serif Telugu:wght@500;600'],
  palette: { mango: '#F3F7DA', leaf: '#2F6B1F', floor: '#8C3522', turmeric: '#F2C53A', jaggery: '#7A3E10' },
  look: { foot: 'scene', cover: 'card', cards: 'plain', count: 'tiles', info: 'grid' },
  live: true, acts: { leave: [200, 460, 2.4], rsvp: { cam: [200, 480, 400], ar: 1 } },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'ఉగాది శుభాకాంక్షలు', kickerLang: 'te', kicker: 'Hang the mango leaves', sayKick: 'Happy Ugadi from', prompt: 'Run a finger across the door', label: 'Invitation: Ugadi at home' },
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
// one line per taste: name · taste · meaning. With six such lines the page draws the bowl; any other text shows as plain words.
config.demo.custom = { show: true, items: [{ title: 'Six tastes, one year', text: 'Neem flower · bitter · for the hard days\nJaggery · sweet · for joy\nRaw mango · tangy · for surprises\nTamarind · sour · for patience\nSalt · salty · for interest in life\nChilli · hot · for moments of anger\nEvery home explains them a little differently. All of them put the six in one bowl.' }] };
config.demo.gallery = { show: true, title: 'Ugadi, last year', items: [{ photo: 'asset:mother', caption: 'The first spoonful, and the first blessing' }, { photo: 'asset:kids', caption: 'They liked the jaggery best' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  mother: { src: `${LIB}family-mother-blessing.webp`, alt: 'A sample photograph of a mother blessing her daughter' },
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' }
};
export default config;
