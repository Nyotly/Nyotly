// The look this design had until 2026-12-25T21:35:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Eid al-Fitr: Chaand Raat on an old-city terrace in Lucknow. The guest lifts the thin new moon out of the clouds; the
// lanterns and windows light up and the sheer khurma is ready. The crescent is drawn as it is really seen after sunset, lit from the lower right.
// Art: scripts/art/d_eid_al_fitr.py. Eid al-Fitr 2027 in India: expected Wednesday 10 March 2027 (Government of India list, Drik Panchang), by moon sighting.
export const config = design({
  id: 'eid-al-fitr-001', name: 'Chaand Raat', occasion: 'puja', for: ['eid-al-fitr'], titleSuffix: 'Eid al-Fitr invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you for Eid)', date: 'Eid date', time: 'Open house from' },
  card: { opens: 'Lift the Eid moon', style: 'Traditional', palette: 'dark',
    summary: 'An Eid al-Fitr invitation: guests lift the new moon out of the clouds, lanterns light over the old city, and your family’s name appears in the night sky.',
    features: ['Moon-sighting opening', 'Old-city terrace and sheer khurma artwork', 'Eid namaz and lunch timings', 'Countdown to Eid', 'Venue with Google Maps', 'Guest RSVP', 'Background music'] },
  fonts: ['Reem Kufi:wght@500;600;700', 'Figtree:wght@400;600;700', 'Noto Nastaliq Urdu:wght@500'],
  palette: { emerald: '#0A3F36', silver: '#E3EEE9', lamp: '#F3C566', leaf: '#5FA08D', night: '#03201D' },
  look: { foot: 'wide', cover: 'full', cards: 'tag', count: 'line', info: 'list', side: 'right' },
  live: true, acts: { leave: [200, 290, 2.6], rsvp: { cam: [200, 560, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 210, dir: -1 }, kickerHi: 'چاند رات', kickerLang: 'ur', kicker: 'Look for the Eid moon', sayKick: 'Eid Mubarak from', prompt: 'Pull up to lift the moon', label: 'Invitation: Eid al-Fitr at home',
    steps: [[150, 'lamps'], [800, 'win']], nameAt: 1500, bits: { n: 16, cls: 'efStars' } },
  decor: { cover: ['cover', 'wide'].map(n => ({ cls: `k-art ef-${n}`, src: `/engine/templates/eid-al-fitr-001/assets/${n === 'cover' ? 'stage' : n}.svg` })) },
  music: { mood: 'elegant' },
  titles: { countdown: 'Eid is almost here', events: 'Our Eid day', venue: 'Our home', info: 'Before you come', rsvp: 'Will you eat with us?' },
  demo: {
    cover: { partnerA: 'The Siddiqui Family', subtitle: 'invites you to our Eid open house', heading: 'Eid Mubarak', message: 'A month of fasting ends with a full table. Come for sheer khurma, stay for lunch.', date: '2027-03-10', time: '11:00', city: 'Lucknow, Uttar Pradesh' },
    invite: { blessing: 'عید مبارک', greeting: 'Assalamu alaikum', hosts: 'Shabana & Tariq Siddiqui (demo)', request: 'invite you and your family to share Eid with us', message: 'The day depends on the moon. If Eid is a day earlier or later, everything here moves with it and we will message you that night.' },
    events: [['Eid namaz', '07:30', '09:00', 'Meet at our house. We walk to the Eidgah together, with wudu done and fitra given.', 'Your best clothes'], ['Sheer khurma & Eidi', '11:00', '13:00', 'Warm bowls all morning, and Eidi for every child.'], ['Eid lunch', '13:30', '16:00', 'Yakhni pulao, shami kebab, and paneer and dal for our vegetarian friends.']],
    venue: ['Siddiqui house (demo)', 'Kaiserbagh, Lucknow, Uttar Pradesh', 'Behind the old library (demo)'],
    info: [['clock', 'Moon sighting', 'We confirm the day on the evening of 9 March.'], ['food', 'Food', 'All meat is halal. Vegetarian dishes have their own table.'], ['etiquette', 'Prayer space', 'The upstairs room is kept free for namaz.'], ['parking', 'Parking', 'Use the school ground. It is a two-minute walk.']],
    rsvp: 'Tell us how many bowls to fill.', deadline: '2027-03-07', closing: ['Eid Mubarak', 'May your fasts and prayers be accepted. Our door is open from eleven.', 'The Siddiquis']
  }
});
export default config;
