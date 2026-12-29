import { design } from '../../kit.js';
// Baisakhi: ripe wheat stands in front of everything; the guest runs a sickle through it and the mela is behind (own.js).
// Art: scripts/art/d_baisakhi.py and puja_pieces.py. Baisakhi 2027: Wednesday 14 April (Drik Panchang, Prokerala). Khalsa founded at Vaisakhi 1699, Anandpur Sahib.
export const config = design({
  id: 'baisakhi-001', name: 'Sone di Fasal', occasion: 'festivals', for: ['baisakhi'], titleSuffix: 'Baisakhi invitation',
  words: { name: 'Family, village or club name', sub: 'Line below (e.g. invites you to the harvest mela)', date: 'Baisakhi date', time: 'Start time' },
  card: { opens: 'Cut the golden wheat', style: 'Traditional', palette: 'festive',
    summary: 'A Baisakhi invitation: guests run a sickle through a field of ripe wheat, and your harvest mela, dhol and all, is standing behind it.',
    features: ['Harvest opening', 'Wheat that bows from the finger', 'Phulkari stitched round the invitation', 'Days painted on a trolley', 'The day’s plan on hand fans', 'Photos in a mela wheel', 'A drive in to the venue', 'Notes over a glass of lassi', 'Bhangra to finish'] },
  fonts: ['Rozha One', 'Mukta Mahee:wght@400;600;700', 'Baloo Paaji 2:wght@600;700'],
  palette: { wheat: '#FFF0C2', turquoise: '#0B5F68', mustard: '#F2B019', phulkari: '#A3163F', ink: '#2B2118' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'ਵਿਸਾਖੀ', kickerLang: 'pa', kicker: 'The wheat is ready', sayKick: 'Celebrate Baisakhi with', prompt: 'Sweep the sickle across', label: 'Invitation: Baisakhi harvest mela' },
  blessingLang: 'pa', order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'Last year at the mela', items: [{ photo: 'asset:family', caption: 'All of us, before lunch' }, { photo: 'asset:friends', caption: 'Home from Ludhiana for the day' }, { photo: 'asset:kids', caption: 'After the tractor ride' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  family: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  friends: { src: `${LIB}family-mother-hug.webp`, alt: 'A sample photograph of a mother and her daughter' },
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' }
};
export default config;
