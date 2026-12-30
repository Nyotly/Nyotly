// The look this design had until 2026-12-30T03:40:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Office relocation: the whole office (cartons, the desk lamp, the plant) sits on one trolley. The guest pulls it along the street from
// the old grey building to the new one while a pin runs along the city map; the windows light and the doors open.
// Art: scripts/art/d_office_relocation.py. Demo date: Monday 5 April 2027.
export const config = design({
  id: 'office-relocation-001', name: 'On the Move', occasion: 'housewarming', for: ['office-relocation'], titleSuffix: 'Office relocation invitation',
  words: { name: 'Company or team name', sub: 'Line below (e.g. from the old place to the new)', date: 'First day or welcome date', time: 'Welcome time' },
  card: { opens: 'Pull the trolley across town', style: 'Playful', palette: 'light',
    summary: 'An office move invitation: guests pull a loaded trolley from the old building to the new one, the map pin arrives and the new windows light up.',
    features: ['Pull-the-trolley opening', 'Original street and map artwork', 'Old to new address made clear', 'Welcome day timings', 'Countdown to the move', 'Venue with Google Maps', 'Guest RSVP'] },
  fonts: ['Barlow Condensed:wght@500;600;700', 'Barlow:wght@400;500;600;700'],
  palette: { orange: '#F2641C', slate: '#2C3138', concrete: '#BFC3C9', paper: '#F7F4EF', plant: '#3F8A62' },
  look: { foot: 'scene', cover: 'poster', cards: 'path', count: 'tiles', info: 'grid', head: 'badge' },
  live: true, acts: { leave: [200, 520, 2.4], rsvp: { cam: [200, 520, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 230, dir: 1 }, kicker: 'We are moving', sayKick: 'New address for', prompt: 'Pull the trolley to the right', label: 'Invitation: our office is moving',
    steps: [[100, 'light'], [450, 'doors']], nameAt: 1200, leaveAt: 4400, bits: { n: 20, cls: 'mvbits' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Doors open in', events: 'Welcome day', venue: 'Our new address', info: 'What changes', rsvp: 'Will you drop in?' },
  demo: {
    cover: { partnerA: 'Rao, Mistry & Pinto', subtitle: 'From Fort to Vikhroli', heading: 'We are moving', message: 'After sixteen years in Fort, we have packed the files, the lamp and the plant. Come and see where they landed.', date: '2027-04-05', time: '11:00', city: 'Vikhroli, Mumbai' },
    invite: { greeting: 'Dear clients, neighbours & friends', hosts: 'The team at Rao, Mistry & Pinto (demo)', request: 'invite you to our first day at the new office', message: 'Same people, same phone numbers, more daylight. There will be coffee, and one of us will show you to a proper chair.' },
    events: [['Ribbon and coffee', '11:00', '12:00', 'Our longest-serving colleague cuts the ribbon. Filter coffee follows.'], ['Office tour', '12:00', '13:00', 'Meeting rooms, the library and the balcony where the plant now lives.'], ['Lunch with the team', '13:00', '15:00', 'Parsi, Mangalorean and vegetarian dishes from our own families’ recipes.']],
    venue: ['Rao, Mistry & Pinto, new office (demo)', 'Fourth floor, LBS Marg, Vikhroli West, Mumbai', 'Orange building beside the bus depot (demo)'],
    info: [['info', 'From 5 April', 'Please send all post and couriers to the new address.'], ['contact', 'Phones and email', 'Nothing changes. Our numbers and emails stay the same.'], ['transport', 'By train', 'Vikhroli station is ten minutes away on foot.'], ['parking', 'Parking', 'Visitor bays are in the basement, next to the lift.']],
    rsvp: 'Tell us if you can come and we will keep a plate for you.', deadline: '2027-03-30', closing: ['See you at the new door', 'Thank you for every visit to the old one.', 'Rao, Mistry & Pinto']
  }
});
export default config;
