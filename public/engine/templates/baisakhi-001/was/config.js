// The look this design had until 2026-12-29T22:17:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Baisakhi: a wall of ripe wheat fills the screen. One tap sends a gust through it: the wheat parts, sparrows fly up and the
// village mela appears, with the dhol, tied sheaves, a sickle and lassi on a phulkari cloth. The gurdwara stands far across the fields.
// Art: scripts/art/d_baisakhi.py. Baisakhi 2027: Wednesday 14 April (Drik Panchang, Prokerala). Khalsa founded at Vaisakhi 1699, Anandpur Sahib.
export const config = design({
  id: 'baisakhi-001', name: 'Sone di Fasal', occasion: 'festivals', for: ['baisakhi'], titleSuffix: 'Baisakhi invitation',
  words: { name: 'Family, village or club name', sub: 'Line below (e.g. invites you to the harvest mela)', date: 'Baisakhi date', time: 'Start time' },
  card: { opens: 'A gust parts the golden wheat', style: 'Traditional', palette: 'festive',
    summary: 'A Baisakhi invitation: guests tap a field of ripe wheat, the wind parts it, sparrows fly up, the dhol starts and your harvest mela appears.',
    features: ['Parting wheat field opening', 'Original dhol, sheaves and phulkari art', 'Ardas, bhangra and lunch timings', 'Countdown to Baisakhi', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Rozha One', 'Mukta Mahee:wght@400;600;700', 'Baloo Paaji 2:wght@600;700'],
  palette: { wheat: '#FFF0C2', turquoise: '#0B5F68', mustard: '#F2B019', phulkari: '#A3163F', ink: '#2B2118' },
  look: { foot: 'scene', cover: 'split', cards: 'ticket', count: 'tiles', info: 'list', head: 'left', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'tap', kickerHi: 'ਵਿਸਾਖੀ', kickerLang: 'pa', kicker: 'The wheat is ready', sayKick: 'Celebrate Baisakhi with', prompt: 'Tap to part the wheat', label: 'Invitation: Baisakhi harvest mela',
    steps: [[60, 'gust'], [900, 'beat']], nameAt: 1700, leaveAt: 5000, bits: { n: 26, cls: 'bk-chaff' } },
  music: { mood: 'festive' },
  titles: { countdown: 'Baisakhi is in', events: 'The day on the farm', venue: 'Come to the village', info: 'Before you come', rsvp: 'Shall we expect you?' },
  demo: {
    cover: { partnerA: 'The Dhaliwal Family', subtitle: 'invites you to our Baisakhi mela', heading: 'Baisakhi on the farm', message: 'The wheat has turned gold. Come and spend the day with us: dhol, bhangra, gidda and lunch under the trees.', date: '2027-04-14', time: '10:30', city: 'Kila Raipur, Punjab' },
    invite: { blessing: 'ਵਿਸਾਖੀ ਦੀਆਂ ਲੱਖ ਲੱਖ ਵਧਾਈਆਂ', greeting: 'Sat Sri Akal ji', hosts: 'Gurmeet Kaur & Jagtar Singh Dhaliwal (demo)', request: 'invite you and your family to celebrate Baisakhi with', message: 'We begin with ardas, in thanks for the harvest and in memory of the day the Khalsa was founded at Anandpur Sahib in 1699.' },
    events: [['Ardas at the gurdwara', '08:00', '09:30', 'Kirtan and ardas at the village gurdwara, for those who can come early.', 'Head covered'], ['Bhangra & gidda', '10:30', '13:00', 'Two dhols, the village bhangra team and an open circle for everyone.', 'Bright Punjabi wear'], ['Harvest lunch', '13:00', '15:00', 'Kadhi chawal, chole, fresh rotis from the tandoor, lassi and jalebi.']],
    venue: ['Dhaliwal Farm (demo)', 'Kila Raipur, Ludhiana, Punjab', 'After the village sports ground (demo)'],
    info: [['weather', 'Sun', 'April is warm by noon. Bring a cap, a dupatta or a turban.'], ['dress', 'Shoes', 'Flat shoes are best. The path runs beside the field.'], ['kids', 'Children', 'Tractor rides and a tug of war at half past eleven.'], ['parking', 'Parking', 'Park at the tubewell. A trolley will bring you in.']],
    rsvp: 'Tell us how many of you are coming, so there is enough lassi.', deadline: '2027-04-10', closing: ['Baisakhi diyan lakh lakh vadhaiyan', 'May your home be as full as our fields. See you on the farm.', 'The Dhaliwals']
  }
});
config.demo.events.items[0].venue = 'Village gurdwara (demo)';
export default config;
