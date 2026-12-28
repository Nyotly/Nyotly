// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Walima: evening in an Awadhi courtyard. The guest pulls the rolled dastarkhwan down the floor; dishes and plates are laid as it
// opens, then the dough-sealed lid of the deg lifts. "Dawat-e-Walima" is written in Urdu. No figures. Art: scripts/art/d_walima.py.
// Demo date: Sunday 5 December 2027, the evening after a nikah on Saturday 4 December (Rajab 1449; clear of Ramzan and Muharram).
export const config = design({
  id: 'walima-001', name: 'Dastarkhwan', occasion: 'wedding', wedding: true, price: 999, for: ['walima'], titleSuffix: 'Walima invitation',
  card: { opens: 'Unroll the dastarkhwan', style: 'Traditional', palette: 'royal',
    summary: 'A Walima invitation: guests pull a rolled dastarkhwan open, the dishes are laid one by one, and the seal of the biryani deg is lifted under the lanterns.',
    features: ['Unrolling dastarkhwan opening', 'Original courtyard and feast artwork', 'Dawat-e-Walima in Urdu', 'Reception and dinner timings', 'Both families named', 'Countdown to dinner', 'Venue with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Forum', 'Figtree:wght@400;500;600;700', 'Noto Nastaliq Urdu:wght@400;600'],
  palette: { aubergine: '#2B1230', plum: '#5D2A61', pistachio: '#D5E2B4', brass: '#E3B55E', rose: '#D3607A' },
  look: { foot: 'scene', cover: 'poster', cards: 'panel', count: 'strip', info: 'chips' }, blessingLang: 'ur',
  live: true, acts: { leave: [200, 470, 2.4], rsvp: { cam: [200, 520, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 210, dir: 1 }, kickerHi: 'دعوتِ ولیمہ', kickerLang: 'ur', kicker: 'The feast is being laid', sayKick: 'At the walima of', prompt: 'Pull down to lay the cloth', label: 'Invitation: a walima',
    steps: [[250, 'lift'], [900, 'steam']], nameAt: 1300, leaveAt: 4900 },
  music: { mood: 'elegant' },
  titles: { countdown: 'The deg opens in', events: 'The evening', family: 'The two families', venue: 'The haveli', info: 'Before you sit down', rsvp: 'How many plates?', closing: 'Your place is laid' },
  demo: {
    cover: { partnerA: 'Areeba', partnerB: 'Danish', heading: 'The walima of', message: 'The nikah was on Saturday. Now come and eat with us.', date: '2027-12-05', time: '19:30', city: 'Lucknow, Uttar Pradesh' },
    invite: { blessing: 'دعوتِ ولیمہ', greeting: 'Assalamu alaikum', hosts: 'Rubina & Khalid Mirza (demo)', request: 'request the pleasure of your company at the walima of their son and daughter-in-law', message: 'Bring your family and a good appetite. We will sit together at the dastarkhwan, the old way, with tables for anyone who prefers a chair.', connector: '&' },
    events: [['Welcome & sherbet', '19:30', '20:15', 'Meet the couple in the courtyard. Rose sherbet and Kashmiri chai are poured.', 'Festive, warm layers'], ['The dastarkhwan', '20:15', '22:00', 'Dum biryani, galouti kabab, korma and sheermal. A full vegetarian spread is laid too.'], ['Kheer & paan', '22:00', '22:45', 'Something sweet, and a dua for the couple before you go.']],
    family: { brideTitle: 'Daughter of', brideFamily: 'Shabana & Waseem Khan, Kanpur', groomTitle: 'Son of', groomFamily: 'Rubina & Khalid Mirza, Lucknow', message: '' },
    venue: ['Mirza Haveli (demo)', 'Kaiserbagh, Lucknow, Uttar Pradesh', 'Lane beside the old clock shop (demo)'],
    info: [['food', 'Food', 'All meat is halal. Vegetarian dishes are cooked separately.'], ['accessible', 'Seating', 'Floor seating and tables. Family and ladies’ areas are marked.'], ['weather', 'December evening', 'The courtyard is cool. Please bring a shawl.'], ['parking', 'Parking', 'At the school ground, two minutes away.']],
    rsvp: 'The cooks begin on Friday, so please reply by Wednesday.', deadline: '2027-12-01', closing: ['Your place is laid', 'Come hungry and stay for the chai. Your duas are our best gift.', 'The Mirza family']
  }
});
export default config;
