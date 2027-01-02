// The look this design had until 2026-12-30T10:06:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Society annual function: an apartment block at night with its lights off. The guest switches on five balconies, each with its own
// little life (plants, a lantern, a cycle, washing, a guitar); then the whole block and the courtyard stage light up.
// Art: scripts/art/d_society_annual_function.py. No fixed date; the demo uses Saturday, 18 December 2027.
export const config = design({
  id: 'society-annual-function-001', name: 'Lights in Every Flat', occasion: 'parties', for: ['society-annual-function'], titleSuffix: 'Society annual function invitation',
  words: { name: 'Name of the function or society', sub: 'Line below (e.g. your society’s name)', date: 'Function date', time: 'Function starts at' },
  card: { opens: 'Light up five balconies', style: 'Playful', palette: 'festive',
    summary: 'A housing society invitation: guests switch on five balconies, each with its own little life, then the whole block and the courtyard stage light up.',
    features: ['Light-the-balconies opening', 'Original apartment block artwork', 'Stage programme as tickets', 'Countdown to the evening', 'Notes for residents', 'Venue with Google Maps', 'Resident RSVP', 'Festive music'] },
  fonts: ['Bagel Fat One', 'Hind:wght@400;500;600;700'],
  palette: { night: '#123A86', sky: '#EAF2FF', bulb: '#FFC21F', coral: '#E4603A', white: '#FFFFFF' },
  look: { foot: 'scene', cover: 'poster', cards: 'ticket', count: 'round', info: 'chips' },
  live: true, acts: { leave: [200, 600, 2.4], rsvp: { cam: [200, 600, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'Is everybody home?', sayKick: 'The whole building invites you to', prompt: 'Switch on five balconies', label: 'Invitation: society annual function',
    steps: [[100, 'all'], [850, 'stage'], [1200, 'party']], nameAt: 1700, leaveAt: 5000, bits: { n: 30, cls: 'sf-conf' } },
  music: { mood: 'festive' },
  titles: { countdown: 'Stage lights in', events: 'Tonight in the courtyard', venue: 'Come downstairs', info: 'For all residents', rsvp: 'How many from your flat?', closing: 'See you downstairs' },
  demo: {
    cover: { partnerA: 'Courtyard Night', subtitle: 'Annual function of Nilgiri Court', heading: 'A, B and C wing, all floors', message: 'One stage, ninety-six flats and a great deal of hidden talent. Take the lift down and bring your own cushion.', date: '2027-12-18', time: '18:00', city: 'Thane, Maharashtra' },
    invite: { greeting: 'Dear residents and families', hosts: 'The Managing Committee & cultural team', request: 'invite you, your children and your parents to', message: 'Rehearsals have been going on in the clubhouse, the car park and somebody’s kitchen. Come and see what your neighbours have been up to.' },
    events: [['Lamp & welcome', '18:00', '18:20', 'Our oldest and youngest residents light the lamp together.'], ['On our stage', '18:20', '20:00', 'Children’s dances, the C wing band, a short play and the famous uncles’ quiz.', 'Bright and festive'], ['Thank you round', '20:00', '20:20', 'Prizes for the garden team, and a big hand for our security and housekeeping staff.'], ['Dinner together', '20:20', '22:00', 'Pav bhaji, pulao, jalebi and long tables in the driveway.']],
    venue: ['Nilgiri Court courtyard', 'Ghodbunder Road, Thane, Maharashtra', 'Between B and C wing'],
    info: [['parking', 'Move your car', 'Please empty the courtyard bays by 2 PM. Use basement 2.'], ['kids', 'Performers', 'Report to the clubhouse by 5:15 PM, dressed and fed.'], ['diet', 'Food', 'All vegetarian. A Jain counter is near the lift lobby.'], ['clock', 'Sound off at ten', 'Loudspeakers stop at 10 PM. Babies and exams come first.']],
    rsvp: 'One reply from each flat is enough. It helps us count the dinner plates.', deadline: '2027-12-12', closing: ['See you downstairs', 'We share a gate, a lift and a water tank. One evening a year, we share a stage too.', 'Your committee']
  }
});
export default config;
