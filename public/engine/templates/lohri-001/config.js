import { design } from '../../kit.js';
// Lohri: on the last cold night before Sankranti (Maghi) a bonfire is lit and rewri, peanuts and popcorn are offered to it;
// families go round it and sing "Sunder mundriye, ho!", the song of Dulla Bhatti. The guest throws the three offerings and each
// one makes the fire taller; the sparks write the family's name (own.js). The former look stays in was/ for invitations already made.
// Art: scripts/art/d_lohri.py, puja_pieces.py; the sample photographs are from the NYOTLY birthday library. Lohri is the evening before Makar Sankranti. In 2027 Sankranti is 15 January, so Lohri is
// Thursday 14 January 2027 (Drik Panchang, Prokerala). Many homes in Punjab and many printed calendars keep the usual 13 January: the host edits the date.
export const config = design({
  id: 'lohri-001', name: 'Sunder Mundriye', occasion: 'festivals', for: ['lohri'], titleSuffix: 'Lohri invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you to their first Lohri)', date: 'Lohri date', time: 'Fire is lit at' },
  card: { opens: 'Throw rewri, popcorn and peanuts into the fire', style: 'Traditional', palette: 'festive',
    summary: 'A Lohri night by firelight: guests throw rewri, popcorn and peanuts into the bonfire and the sparks write your family’s name. The page has a shining phulkari, razais that unroll and coals that count the days.',
    features: ['A living bonfire to feed', 'The family name written in sparks', 'A phulkari that shines as it moves', 'Ho! The song to answer', 'Razais that unroll on manjis', 'Days left in glowing coals', 'Photographs on swings', 'A tractor through the fog', 'Corn that pops for the notes', 'A log with your guest’s name', 'Venue with Google Maps', 'RSVP with guest count'] },
  fonts: ['Langar', 'Mukta Mahee:wght@400;500;600;700'],
  palette: { khaddar: '#7A1230', silk: '#FFC63A', orange: '#FF7A1F', pink: '#F0488A', night: '#1C2A56' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { kickerHi: 'ਲੋਹੜੀ ਦੀਆਂ ਲੱਖ ਲੱਖ ਵਧਾਈਆਂ', kickerLang: 'pa', kicker: 'Happy Lohri', sayKick: 'Come round the fire with', prompt: 'Throw all three into the fire', label: 'Invitation: Lohri bonfire' },
  music: { mood: 'festive' },
  titles: { countdown: 'We light the fire in', events: 'Round the fire', venue: 'The farm', info: 'For a cold night', rsvp: 'Will you dance with us?' },
  demo: {
    cover: { partnerA: 'The Sandhu Family', subtitle: 'invites you to baby Meher’s first Lohri', heading: 'Sunder mundriye, ho!', message: 'Come with warm shawls and loud voices. We bring the fire, the dhol and the makki di roti.', date: '2027-01-14', time: '18:30', city: 'Ludhiana, Punjab' },
    invite: { blessing: 'ਲੋਹੜੀ ਦੀਆਂ ਵਧਾਈਆਂ', greeting: 'Dear family, friends and neighbours', hosts: 'Harleen & Gurtej Sandhu (demo)', request: 'invite you to a Lohri night at the farm', message: 'Our daughter was born in August, and this is her first Lohri. Please come and bless her by the fire.' },
    events: [['Lighting the fire', '18:30', '19:15', 'Dadi ji lights it. We offer til, rewri, moongphali and popcorn, and go round together.'], ['Songs, gidda & bhangra', '19:15', '21:00', 'Sunder mundriye for the children, then the dhol for everyone.', 'Phulkari, bright suits, warm shoes'], ['Dinner', '21:00', '23:00', 'Sarson da saag, makki di roti, gur and rau di kheer.']],
    venue: ['Sandhu Farm (demo)', 'Pakhowal Road, Ludhiana, Punjab', 'Turn at the tube well with the lights (demo)'],
    info: [['weather', 'Dress warm', 'It drops to about 6 degrees. Shawls are kept by the manjis.'], ['info', 'Near the fire', 'Tie up dupattas, and stay three big steps back. Children throw with a grown-up beside them.'], ['transport', 'Fog', 'Start early. We will send someone to the main road.'], ['stay', 'Stay over', 'Beds and razais are ready if the fog is thick.']],
    rsvp: 'Tell us how many are coming, so we can roast enough moongphali.', deadline: '2027-01-11', closing: ['Lohri diyan vadhaiyan', 'May your home stay warm and your fields stay full.', 'The Sandhus']
  }
});
Object.assign(config.demo, {
  gallery: { show: true, title: 'The reason for this fire', items: [{ photo: 'asset:meher', caption: 'Meher, five months old and already clapping' }, { photo: 'asset:dada', caption: 'Dada ji and Dadi ji, who will light the fire' }, { photo: 'asset:mama', caption: 'Meher’s cousins, on popcorn duty' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  meher: { src: `${LIB}01-babies/baby-girl-rose-clapping-d.webp`, alt: 'A sample photograph of a baby girl clapping' },
  dada: { src: `${LIB}06-seniors/couple-seniors-laughing-b.webp`, alt: 'A sample photograph of grandparents in shawls' },
  mama: { src: `${LIB}32-family-moments/family-siblings-hug.webp`, alt: 'A sample photograph of a brother and sister' }
};
export default config;
