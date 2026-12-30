// The look this design had until 2026-12-30T00:06:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Ganpati Visarjan: dusk at a city beach. The guest pushes Bappa's raft of lamps out to sea; gulal goes up and the sun goes down.
// Bappa is always whole, upright and above the water. Art: scripts/art/d_ganpati_visarjan.py.
// Anant Chaturdashi 2027: Tuesday 14 September (Drik Panchang, Hindutone). Sunset in Mumbai that day is about 6.40 pm.
export const config = design({
  id: 'ganpati-visarjan-001', name: 'Pudhchya Varshi', occasion: 'puja', for: ['ganpati-visarjan'], titleSuffix: 'Ganpati Visarjan invitation',
  words: { name: 'Family or mandal name', sub: 'Line below (e.g. invites you to the farewell)', date: 'Visarjan date', time: 'Last aarti time' },
  card: { opens: 'Send the raft out to sea', style: 'Modern', palette: 'festive',
    summary: 'The sun is low over the sea. Guests push Bappa’s raft of lamps out from the shore, gulal fills the sky, and the visarjan invitation opens.',
    features: ['Send-the-raft opening', 'Original sea, city and raft of lamps', 'Procession timings', 'Countdown to the last aarti', 'Venue with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Laila:wght@500;600;700', 'Nunito Sans:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { coral: '#E8705E', dusk: '#5A3A78', teal: '#0B5B66', sand: '#FFF1EA', gulal: '#D8286E' },
  look: { foot: 'scene', cover: 'split', cards: 'list', count: 'line', info: 'notes', head: 'left', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 460, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 210, dir: -1 }, kickerHi: 'पुढच्या वर्षी लवकर या', kicker: 'Until next year', sayKick: 'One last aarti with', prompt: 'Push the raft out to sea', label: 'Invitation: Ganpati Visarjan',
    steps: [[100, 'u0'], [350, 'u1'], [600, 'u2'], [850, 'u3']], nameAt: 1400, bits: { n: 26, cls: 'gvDust' } },
  music: { mood: 'devotional' },
  titles: { countdown: 'Until we walk to the sea', events: 'How the evening goes', venue: 'Where we meet', info: 'For the walk', rsvp: 'Will you walk with us?' },
  demo: {
    cover: { partnerA: 'The Mhatre Family', subtitle: 'invites you to walk Bappa to the sea', heading: 'Ganpati Visarjan', message: 'Ten days went too fast. Come for the last aarti, then walk with us to the shore.', date: '2027-09-14', time: '16:00', city: 'Girgaon, Mumbai' },
    invite: { blessing: '॥ गणपती बाप्पा मोरया ॥', greeting: 'Dear friends of our house', hosts: 'Kavita & Nitin Mhatre (demo)', request: 'ask you to come and say goodbye to Bappa', message: 'We do the uttar puja at home, tie a little dahi-poha for his journey, and leave with the drums at five.' },
    events: [['Uttar puja & last aarti', '16:00', '16:45', 'At home. Bappa’s favourite modak for everyone.', 'Easy to wash'], ['The walk', '17:00', '18:15', 'Down our lane with lezim and dhol, slowly, the way he likes it.'], ['Visarjan', '18:15', '19:00', 'Aarti on the sand, and then the water, near sunset.'], ['Pithla-bhakri at home', '20:00', '21:30', 'Come back with us. The house is too quiet that night.']],
    venue: ['Mhatre house (demo)', 'Khadilkar Road, Girgaon, Mumbai', 'Third lane from the station (demo)'],
    info: [['essentials', 'Travel light', 'Slippers that can get wet, and no bags.'], ['kids', 'Children', 'Hold their hands. Please write your number on a wrist band.'], ['info', 'Kind to the sea', 'Our murti is shaadu clay. Flowers go to the nirmalya bin.'], ['transport', 'Getting here', 'Roads close by three. Take the train to Charni Road.']],
    rsvp: 'Tell us if you will join at home or on the way.', deadline: '2027-09-12', closing: ['Pudhchya varshi lavkar ya!', 'Come back early next year, Bappa. And you, come this year.', 'The Mhatres']
  }
});
// two of the stops are not at the house
config.demo.events.items[1].venue = 'From our door to the shore'; config.demo.events.items[2].venue = 'Girgaon Chowpatty';
export default config;
