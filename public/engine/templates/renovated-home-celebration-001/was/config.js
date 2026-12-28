// The look this design had until 2026-12-28T23:22:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Renovated home: the guest pulls down three drops of tired old wallpaper and finds the wall already painted; the dust sheet comes
// off the armchair, the ladder and tins leave, the new lamp lights. A party for a home everybody already knew.
// Art: scripts/art/d_renovated_home_celebration.py. Demo date: Sunday 7 February 2027 (free choice; no fixed observance, no puja claimed).
export const config = design({
  id: 'renovated-home-celebration-001', name: 'Under the Old Paper', occasion: 'housewarming', for: ['renovated-home-celebration'], titleSuffix: 'Renovated home invitation',
  words: { name: 'Family or house name', sub: 'Line below the name', date: 'Date', time: 'Start time' },
  card: { opens: 'Roll the new paint on', style: 'Playful', palette: 'festive',
    summary: 'A renovated home invitation: guests roll new paint across the old room, or back again to compare. The page is the house cut open, room by room, and the last wall takes handprints.',
    features: ['Before and after opening with a paint roller', 'A painted room for every part', 'Lamps guests can switch', 'A wall for handprints', 'Programme for the day', 'Countdown to the reveal', 'Venue with Google Maps', 'RSVP with guest count'] },
  fonts: ['Chango', 'Albert Sans:wght@400;600;700', 'Noto Serif Bengali:wght@500'],
  palette: { butter: '#FFE7B0', coral: '#F2684A', tangerine: '#FF8A3D', aubergine: '#4F1740', sky: '#3FA7C9' },
  look: { foot: 'scene', cover: 'poster', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:35:15Z', live: true,
  opening: { sayKick: 'Come and see the new', prompt: 'Roll the new paint across', label: 'Invitation to celebrate a renovated home' },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Paint dries in', events: 'The day', venue: 'Same old address', info: 'House notes', rsvp: 'Coming to see it?' },
  demo: {
    cover: { partnerA: 'Dutta Bari', subtitle: 'Same address, brand new kitchen', heading: 'Our home is new again', message: 'Five months, two leaks and eleven shades of yellow later, the house is ready for you.', date: '2027-02-07', time: '11:30', city: 'Kolkata, West Bengal' },
    invite: { blessing: 'স্বাগতম', greeting: 'Dear family, friends and patient neighbours', hosts: 'Sharmila, Partha and Tuli Dutta', request: 'invite you to see what became of', message: 'Dida’s almirah has stayed, and so has the mango tree. Almost everything else has a new coat of colour.' },
    events: [['The before and after tour', '11:30', '12:30', 'Tuli is the guide. Old photographs hang in each room.'], ['Lunch', '12:30', '14:30', 'Luchi, chholar dal, fish fry, pulao and nolen gur sandesh.'], ['Leave a handprint', '14:30', '15:30', 'One wall on the terrace is still empty. It is for you.', 'Not your best white shirt']],
    venue: ['Dutta Bari (demo)', 'Lake Gardens, Kolkata, West Bengal', 'The house with the orange gate (demo)'],
    info: [['parking', 'Parking', 'On the main road, please. The lane is narrow.'], ['kids', 'Children', 'Paint and old shirts are ready on the terrace.'], ['food', 'Food', 'A full vegetarian lunch is served too.'], ['gift', 'Gifts', 'No gifts, please. A cutting from your plant is lovely.']],
    rsvp: 'Tell us how many are coming, so we can fry enough luchi.', deadline: '2027-02-03', closing: ['Come home again', 'Thank you for putting up with the drilling. The first cup of tea is owed to you.', 'Sharmila, Partha and Tuli']
  }, blessingLang: 'bn'
});
export default config;
