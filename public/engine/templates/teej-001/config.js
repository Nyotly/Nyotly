import { design } from '../../kit.js';
// Hariyali Teej: a rolled and tied leheriya cloth in the making. The guest unties it with one finger and the waves of colour open over the
// screen (own.js); behind it, a rainy garden below a hill fort near Jaipur, a swing and a peacock. Leheriya, ghewar, green bangles and mehndi are the day's own things.
// Art: scripts/art/d_teej.py and puja_pieces.py. Hariyali Teej 2027 (Shravan Shukla Tritiya): Wednesday 4 August 2027 (Drik Panchang, Prokerala). A few almanacs print 5 August.
export const config = design({
  id: 'teej-001', name: 'Sawan Swing', occasion: 'festivals', for: ['teej'], titleSuffix: 'Hariyali Teej invitation',
  words: { name: 'Family, group or host name', sub: 'Line below (e.g. invites you for Hariyali Teej)', date: 'Teej date', time: 'Start time' },
  card: { opens: 'Untie the leheriya', style: 'Floral', palette: 'festive',
    summary: 'A Hariyali Teej invitation: guests draw a finger along a rolled, tied cloth. The threads fly off and the waves of leheriya open over the whole screen.',
    features: ['Leheriya that guests untie', 'Swing and dancing peacock', 'Invitation on an odhni', 'Green bangles that count the weeks', 'Two days hung on swings', 'Photos in rolling bangles', 'Umbrella on the lane', 'Ghewar with a note in every piece', 'Lac bangle with the guest’s name', 'Rain at a touch'] },
  fonts: ['Laila:wght@500;600;700', 'Martel Sans:wght@400;600;700'],
  palette: { sawan: '#EEF6DF', leaf: '#1B6239', leheriya: '#F2C233', gulabi: '#B52860', rain: '#7FB693' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'आया सावन, आई तीज', kicker: 'The leheriya is still tied', sayKick: 'Happy Teej from', prompt: 'Run a finger along the roll', label: 'Invitation: Hariyali Teej' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the swing goes up', events: 'Two days of Teej', venue: 'Under this tree', info: 'Little notes', rsvp: 'Will you come and swing?' },
  demo: {
    cover: { partnerA: 'The Rathore Family', subtitle: 'invites you for Hariyali Teej', heading: 'Hariyali Teej 2027', message: 'The neem tree is strong, the ghewar is ordered and it will probably rain. Wear green and come anyway.', date: '2027-08-04', time: '16:00', city: 'Jaipur, Rajasthan' },
    invite: { blessing: 'हरियाली तीज की शुभकामनाएँ', greeting: 'Dear sisters, daughters and friends', hosts: 'Madhulika Rathore & Chandrika Bua (demo)', request: 'invite you to celebrate Teej with', message: 'Our daughters are coming home for Sawan and the house is loud again. Bring yours. There is a turn on the swing for every age.' },
    events: [['Sinjara & mehndi', '17:00', '20:00', 'The evening before Teej. Two mehndi artists, green bangles in every size.', 'Leheriya if you have one', '2027-08-03'], ['Teej puja', '16:00', '16:45', 'We worship Teej Mata and listen to the katha together.', 'Green'], ['Jhoola & ghewar', '17:00', '19:30', 'Swings, Sawan songs with a dholak, and ghewar with rabdi.']],
    venue: ['Rathore garden (demo)', 'Bani Park, Jaipur, Rajasthan', 'The house with the big neem tree (demo)'],
    info: [['weather', 'If it pours', 'We move to the verandah. The swing waits.'], ['food', 'Fasting?', 'Tell us. We will keep your thali for after the puja.'], ['essentials', 'Footwear', 'The grass is wet. Leave the heels at home.'], ['kids', 'Children', 'A small swing hangs lower for them.']],
    rsvp: 'Tell us how many, and the bangle sizes if you know them.', deadline: '2027-07-31', closing: ['Happy Hariyali Teej', 'May your home stay green and your songs stay loud.', 'The Rathores']
  }
});
config.demo.gallery = { show: true, title: 'Last Sawan', items: [{ photo: 'asset:mother', caption: 'Bua’s blessing first, then the swing' }, { photo: 'asset:hug', caption: 'She came home for Sinjara' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  mother: { src: `${LIB}family-mother-blessing.webp`, alt: 'A sample photograph of a woman blessing a girl' },
  hug: { src: `${LIB}family-mother-hug.webp`, alt: 'A sample photograph of a mother and daughter hugging' }
};
export default config;
