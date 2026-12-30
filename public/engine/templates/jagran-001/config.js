import { design } from '../../kit.js';
// Jagran: a wind shakes the akhand jyot. While the guest holds, two hands shelter the flame, the moon crosses over the Trikuta hills
// and the stars give way to dawn (own.js). No image of the Devi is drawn. Art: scripts/art/d_jagran.py, puja_pieces.py and havan_jagran_pieces.py.
// A jagran is held on a night the family chooses. Demo: Saturday 16 October 2027, the weekend of Sharad Purnima (purnima tithi 14 to 15 October 2027;
// Drik Panchang, PanchangBodh), so a nearly full moon really is up all night. For Navratri: 30 September to 8 October 2027.
export const config = design({
  id: 'jagran-001', name: 'Jaagti Raat', occasion: 'puja', for: ['jagran'], titleSuffix: 'Mata ka Jagran invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you to a Mata ka Jagran)', date: 'Jagran date', time: 'Jyot time' },
  card: { opens: 'Shelter the jyot till dawn', style: 'Modern', palette: 'royal',
    summary: 'A Mata ka Jagran invitation: a wind shakes the akhand jyot. Your guest holds a finger down, two hands close round the flame, and while they keep it safe the night turns to dawn.',
    features: ['A flame the guest shelters', 'The hours of the night to pass', 'Letter in a gate of bulbs', 'Days in a tin lantern', 'Programme on jagran cassettes', 'Photos found by torchlight', 'A party that climbs with a flag', 'Bulbs on chains', 'Guest’s name on a farmaish slip', 'A mandli that plays together'] },
  fonts: ['Eczar:wght@500;600;700', 'Anek Latin:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { midnight: '#141044', indigo: '#2A2E80', jyot: '#FFC24A', dawn: '#D9738A', sunrise: '#FFE3A0' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T01:36:00Z',
  opening: { kickerHi: 'जय माता दी', kicker: 'There is a wind tonight', sayKick: 'Stay awake with', prompt: 'Hold to shelter the flame', label: 'Invitation: Mata ka Jagran' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Nights to go', events: 'From dusk to dawn', venue: 'Where the jyot burns', info: 'For a long night', rsvp: 'Will you stay awake with us?', closing: 'See you at sunrise' },
  demo: {
    cover: { partnerA: 'The Bhalla Family', subtitle: 'invites you to a Mata ka Jagran', heading: 'Jai Mata Di', message: 'The jyot is lit at nine and we sing until the sky turns pink.', date: '2027-10-16', time: '21:00', city: 'Ludhiana, Punjab' },
    invite: { blessing: 'जय माता दी', greeting: 'Dear family and friends', hosts: 'Neelam & Rajinder Bhalla (demo)', request: 'invite you to spend one night in Mata Rani’s name', message: 'Come for an hour or for the whole night. There is always hot chai, and always a place to sit near the jyot.' },
    events: [['Jyot prachand', '21:00', '21:45', 'Ganesh vandana first, then the akhand jyot is lit.', 'Warm clothes'], ['Mata ki bhetein', '22:00', '23:55', 'The jagran mandli sings. Clap, join in, ask for your favourite.'], ['Tara Rani ki katha', '03:00', '04:00', 'The old story, told in the quietest hour.', '', '2027-10-17'], ['Aarti at first light', '05:45', '06:45', 'The last aarti, then halwa, puri and chana for all.', '', '2027-10-17']],
    venue: ['Shamiana, Leisure Valley side (demo)', 'Sarabha Nagar, Ludhiana, Punjab', 'Look for the red gate with bulbs (demo)'],
    info: [['weather', 'Dress warm', 'October nights are cool after two.'], ['food', 'Food', 'Vegetarian langar until midnight, no onion or garlic. Chai all night.'], ['stay', 'A place to rest', 'Mattresses and blankets in the side room.'], ['parking', 'Parking', 'On the school ground, with a guard all night.']],
    rsvp: 'Tell us how many of you are coming, and if you will stay till morning.', deadline: '2027-10-12', closing: ['See you at sunrise', 'Bring your voice. Mata Rani will do the rest.', 'The Bhallas']
  }
});
config.demo.gallery = { show: true, title: 'The last jagran', items: [{ photo: 'asset:photo', caption: 'Three in the morning' }, { photo: 'asset:mother', caption: 'Asleep by eleven' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  mother: { src: `${LIB}family-mother-hug.webp`, alt: 'A sample photograph of a mother and child' }
};
export default config;
