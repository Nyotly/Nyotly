// The look this design had until 2026-12-30T10:01:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Valaikappu, the Tamil bangle ceremony: the neem twig bangle goes on first, then set after set of red and green glass bangles
// leaves the brass thattu and slides on to the stand; they ring together and the mother-to-be's name appears.
// Art: scripts/art/d_valaikappu.py. No fixed calendar day: the demo uses Friday 19 February 2027 (month of Maasi, waxing
// moon, Poosam star; a plain demo day, not checked as a muhurtham), with the bangles before Friday's Rahu kalam at 10:30. Families choose their own muhurtham.
export const config = design({
  id: 'valaikappu-001', name: 'Valaiyosai', occasion: 'baby-shower', for: ['valaikappu'], titleSuffix: 'Valaikappu invitation',
  words: { name: 'Mother-to-be', sub: 'Line below (e.g. seventh month valaikappu)', date: 'Valaikappu date', time: 'Muhurtham time' },
  card: { opens: 'Shake the bangles down', style: 'Traditional', palette: 'festive',
    summary: 'A Tamil Valaikappu invitation: the baby can hear now. Your guest shakes one raised arm, glass bangles slide down it one by one, and the sound fills the room.',
    features: ['Bangles that slide and ring', 'More to slip on, up to the elbow', 'Letter on a silk border', 'Days inside a spinning bangle', 'Rose water for every hour', 'Photos in lidded bangle boxes', 'A bangle seller who finds the house', 'Six kinds of rice to taste', 'A box with the guest’s name on it', 'A hand laid where the baby kicks'] },
  fonts: ['Arima:wght@500;600;700', 'Catamaran:wght@400;600;700'],
  palette: { mango: '#FFE79E', arakku: '#A3122B', green: '#0F6B41', brass: '#C98B22', ink: '#3B0D14' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T02:51:00Z',
  opening: { kickerHi: 'வளைகாப்பு', kickerLang: 'ta', kicker: 'The baby is listening', sayKick: 'Come and bless', prompt: 'Shake the bangles down', label: 'Invitation: Valaikappu' },
  blessingLang: 'ta',
  music: { mood: 'festive', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The bangles ring in', events: 'The morning', venue: 'Come to my parents’ home', info: 'Before you come', rsvp: 'Shall we keep bangles for you?' },
  demo: {
    cover: { partnerA: 'Kayalvizhi', subtitle: 'Seventh month valaikappu', heading: 'Bangles, songs and blessings', message: 'Our baby can hear us now. Come and fill the room with the sound of glass bangles.', date: '2027-02-19', time: '09:00', city: 'Madurai, Tamil Nadu' },
    invite: { blessing: 'வாழ்க வளமுடன்', greeting: 'Dear family and friends', hosts: 'Valliammai & Shanmugam', request: 'invite you to the valaikappu of their daughter Kayalvizhi, wife of Senthil', message: 'Please come with your blessings, your favourite lullaby and a little time to sit with her.' },
    events: [['Lamp and neem bangle', '09:00', '09:20', 'The elders light the lamp and the neem twig bangle goes on first.', 'Silk sarees and veshti'], ['Bangles and nalangu', '09:20', '10:20', 'Sandal, kungumam and rose water, then red and green glass bangles from each of you, with songs.'], ['Variety rice lunch', '12:15', '14:00', 'Sakkarai pongal, puliyodarai, lemon, coconut, tomato and curd rice, served on banana leaves.']],
    venue: ['Shanmugam home', 'K. K. Nagar, Madurai, Tamil Nadu', 'Second street behind the park'],
    info: [['gift', 'Bangles for you too', 'Glass bangles in every size are kept near the door.'], ['dress', 'What to wear', 'Bright silk or cotton, something you can sit on the floor in.'], ['kids', 'Children', 'Very welcome. There is a cool room for babies.'], ['parking', 'Parking', 'Leave cars beside the park, two minutes away.']],
    rsvp: 'Add your bangle size in the message, such as 2.4 or 2.6.', deadline: '2027-02-14', closing: ['Come and make them ring', 'Your blessings will be the first music our little one knows.', 'Kayalvizhi & Senthil']
  }
});
config.demo.gallery = { show: true, title: 'From my mother’s album', items: [{ photo: 'asset:mother', caption: 'Amma and me' }, { photo: 'asset:flowers', caption: 'My first silk pavadai' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  mother: { src: `${LIB}family-mother-hug.webp`, alt: 'A sample photograph of a mother and child' },
  flowers: { src: `${LIB}family-flowers-girl.webp`, alt: 'A sample photograph of a child with flowers' }
};
export default config;
