import { design } from '../../kit.js';
// Chhath arghya, evening and morning: the guest takes the sun down into the river and round below it. Night comes, leaf lamps float out,
// and the sun rises on the other side (own.js) for usha arghya while two vratis stand in the water with their soops.
// Art: scripts/art/d_chhath_arghya.py and puja_pieces.py. Chhath 2027: sandhya arghya Thu 4 Nov, usha arghya Fri 5 Nov (Drik Panchang, Prokerala).
// New Delhi: sunset about 5:34 pm on 4 Nov, sunrise about 6:36 am on 5 Nov.
export const config = design({
  id: 'chhath-arghya-001', name: 'Dhalta aur Ugta Suraj', occasion: 'festivals', for: ['chhath-arghya'], titleSuffix: 'Chhath arghya invitation',
  words: { name: 'Samiti or family name', sub: 'Line below (e.g. invites you for both arghyas)', date: 'Sandhya arghya date', time: 'Time to gather' },
  card: { opens: 'Take the sun round the night', style: 'Modern', palette: 'festive',
    summary: 'A Chhath arghya invitation: your guest takes the evening sun down into the river, round below the water while the lamps float, and up again for usha arghya.',
    features: ['Sunset to sunrise in one pull', 'Dusk or dawn at a touch', 'Letter on a cloth banner', 'Days over their reflection', 'Each hour in its own light', 'Photos as the fog lifts', 'Bulbs that light the way', 'A badge with the guest’s name', 'Prasad tied in a cloth'] },
  fonts: ['Laila:wght@600;700', 'Anek Devanagari:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { dawn: '#FFF0E2', plum: '#7A2457', sun: '#FF9A3C', violet: '#33165A', sindoor: '#E2471B' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'सूर्य को अर्घ्य', kicker: 'Evening and morning', sayKick: 'Give arghya with', prompt: 'Take the sun down, do not let go', label: 'Invitation: Chhath arghya' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The first arghya in', events: 'Two arghyas, one night', venue: 'The ghat', info: 'At the water', rsvp: 'Will you stand with us?' },
  demo: {
    cover: { partnerA: 'Purvaiya Chhath Samiti', subtitle: 'invites you for both arghyas', heading: 'Chhath at the ghat', message: 'We thank the sun as it sets, and again as it rises.', date: '2027-11-04', time: '16:00', city: 'Noida, Uttar Pradesh' },
    invite: { blessing: 'ॐ सूर्याय नमः', greeting: 'Dear neighbours & friends', hosts: 'Rekha Jha, Manoj Ojha & volunteers (demo)', request: 'invite your family to give arghya with the', message: 'The pond is cleaned and the steps are lit. Vrati families have the front rows. Everyone else is welcome behind them.' },
    events: [['Sandhya arghya', '16:00', '18:15', 'We face the setting sun together. Sunset is about 5:34 pm.'], ['Kosi and Chhath geet', '19:30', '22:00', 'Lamps under the sugarcane, and the old songs. Come and sing.'], ['Usha arghya', '05:00', '07:00', 'We wait in the dark for the first light. Sunrise is about 6:36 am.', '', '2027-11-05'], ['Prasad', '07:00', '08:30', 'Thekua, fruit and ginger, shared by the vratis.', '', '2027-11-05']],
    venue: ['Sector pond ghat (demo)', 'Sector 71, Noida, Uttar Pradesh', 'Enter from the park gate (demo)'],
    info: [['etiquette', 'For vratis', 'Please leave the front steps and their soops clear.'], ['weather', 'Morning', 'Bring a shawl. It is cold at five.'], ['kids', 'Safety', 'Children stay behind the rope. Volunteers are at the steps.'], ['parking', 'Parking', 'School ground, two minutes on foot.']],
    rsvp: 'Tell us how many are coming, and if someone in your family keeps the vrat.', deadline: '2027-10-30', closing: ['Jai Chhathi Maiya', 'Carry home a little prasad and a little of the morning.', 'Purvaiya Chhath Samiti']
  }
});
config.demo.gallery = { show: true, title: 'Last year at the ghat', items: [{ photo: 'asset:mother', caption: 'After the morning arghya' }, { photo: 'asset:photo', caption: 'Waiting for the first light' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  mother: { src: `${LIB}family-mother-hug.webp`, alt: 'A sample photograph of a mother and child' },
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' }
};
export default config;
