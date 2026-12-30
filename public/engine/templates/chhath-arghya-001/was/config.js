// The look this design had until 2026-12-30T00:56:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Chhath arghya, evening and morning: the guest pulls the sun down into the river. Night comes, leaf lamps float out,
// and the sun rises again for usha arghya while two vratis stand in the water with their soops.
// Art: scripts/art/d_chhath_arghya.py. Chhath 2027: sandhya arghya Thu 4 Nov, usha arghya Fri 5 Nov (Drik Panchang, Prokerala).
// New Delhi: sunset about 5:34 pm on 4 Nov, sunrise about 6:36 am on 5 Nov.
export const config = design({
  id: 'chhath-arghya-001', name: 'Dhalta aur Ugta Suraj', occasion: 'festivals', for: ['chhath-arghya'], titleSuffix: 'Chhath arghya invitation',
  words: { name: 'Samiti or family name', sub: 'Line below (e.g. invites you for both arghyas)', date: 'Sandhya arghya date', time: 'Time to gather' },
  card: { opens: 'Pull the sun into the river', style: 'Modern', palette: 'festive',
    summary: 'A Chhath arghya invitation: guests pull the evening sun down into the river, lamps float through the night, and the morning sun rises for usha arghya.',
    features: ['Sunset to sunrise opening', 'Original river and vrati art', 'Both arghya timings', 'Countdown to the first arghya', 'Ghat location with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Laila:wght@600;700', 'Anek Devanagari:wght@400;500;600;700'],
  palette: { dawn: '#FFF0E2', plum: '#7A2457', sun: '#FF9A3C', violet: '#33165A', sindoor: '#E2471B' },
  look: { foot: 'wide', cover: 'full', cards: 'path', count: 'line', info: 'notes', side: 'right' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 360, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 210, dir: 1 }, kickerHi: 'सूर्य को अर्घ्य', kicker: 'Evening and morning', sayKick: 'Give arghya with', prompt: 'Pull the sun down', label: 'Invitation: Chhath arghya',
    steps: [[0, 'night'], [1700, 'dawn']], nameAt: 3100, leaveAt: 6400, bits: { n: 14, cls: 'ar-spark' } },
  music: { mood: 'devotional' },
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
export default config;
