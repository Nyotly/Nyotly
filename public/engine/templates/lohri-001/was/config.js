// The look this design had until 2026-12-29T12:24:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Lohri: on the last cold night before Sankranti (Maghi) a bonfire is lit and rewri, peanuts and popcorn are offered to it;
// families go round it and sing "Sunder mundriye, ho!", the song of Dulla Bhatti. The guest throws the three offerings and each
// one makes the fire taller; then bhangra and giddha begin. Stage and page are phulkari: long darning stitches on red khaddar.
// Art: scripts/art/d_lohri.py. Lohri is the evening before Makar Sankranti. In 2027 Sankranti is 15 January, so Lohri is
// Thursday 14 January 2027 (Drik Panchang, Prokerala). Many homes in Punjab and many printed calendars keep the usual 13 January: the host edits the date.
export const config = design({
  id: 'lohri-001', name: 'Sunder Mundriye', occasion: 'festivals', for: ['lohri'], titleSuffix: 'Lohri invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you to their first Lohri)', date: 'Lohri date', time: 'Fire is lit at' },
  card: { opens: 'Feed the Lohri fire', style: 'Traditional', palette: 'festive',
    summary: 'A Lohri invitation: guests throw rewri, peanuts and popcorn into the bonfire, it leaps higher each time, and the bhangra begins around it.',
    features: ['Three offerings into the fire', 'Original phulkari and bonfire art', 'Bonfire, gidda and dinner timings', 'Countdown to the fire', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Langar', 'Mukta Mahee:wght@400;500;600;700'],
  palette: { khaddar: '#7A1230', silk: '#FFC63A', orange: '#FF7A1F', pink: '#F0488A', night: '#1C2A56' },
  look: { foot: 'scene', cover: 'frame', cards: 'panel', count: 'tiles', info: 'grid', head: 'center' },
  live: true, acts: { leave: [200, 470, 2.4], rsvp: { cam: [200, 490, 400], ar: 1 } },
  opening: { act: 'each', kickerHi: 'ਲੋਹੜੀ ਦੀਆਂ ਲੱਖ ਲੱਖ ਵਧਾਈਆਂ', kickerLang: 'pa', kicker: 'Happy Lohri', sayKick: 'Come round the fire with', prompt: 'Throw all three into the fire', label: 'Invitation: Lohri bonfire',
    steps: [[60, 'dance'], [250, 'blaze']], eachWait: 900, nameAt: 1200, leaveAt: 4800, bits: { n: 34, cls: 'loBits' } },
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
export default config;
