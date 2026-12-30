// The look this design had until 2026-12-30T06:47:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Weekend get-together: a rainy window in the Konkan. The guest holds to pour the chai; the fog on the glass clears and friends come up the
// lane under their umbrellas. Art: scripts/art/d_get_together.py. No fixed date in the year. Demo: Saturday, 17 July 2027 (monsoon).
export const config = design({
  id: 'get-together-001', name: 'Rain, Chai, Come Over', occasion: 'parties', for: ['get-together'], titleSuffix: 'Get-together invitation',
  words: { name: 'Name of the get-together', sub: 'Line below (e.g. at Mrunal and Sahil\'s place)', date: 'Date', time: 'Come any time after' },
  card: { opens: 'Hold to pour the chai', style: 'Playful', palette: 'light',
    summary: 'A weekend get-together invitation: guests hold to pour chai by a rainy window, the fog clears, and friends walk up the lane under bright umbrellas.',
    features: ['Pour-the-chai opening', 'Original monsoon artwork', 'Easy plan for the evening', 'Notes on food, rain and children', 'Countdown to the evening', 'Map and directions', 'Guest RSVP', 'Light, happy music'] },
  fonts: ['Caveat Brush', 'Figtree:wght@400;500;600;700'],
  palette: { forest: '#14463A', leaf: '#3F8F62', ginger: '#E07A2B', mist: '#E8F1E7', chilli: '#B5492C' },
  look: { foot: 'scene', cover: 'poster', cards: 'plain', count: 'round', info: 'grid' },
  live: true, acts: { leave: [200, 560, 2.4], rsvp: { cam: [200, 560, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 2100, kicker: 'It is raining outside', sayKick: 'The kettle is on', prompt: 'Hold to pour the chai', label: 'Invitation: weekend get-together',
    steps: [[60, 'rest'], [350, 'clear'], [800, 'friends']], nameAt: 1700, leaveAt: 5300 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Water goes on the stove in', events: 'No plan, but roughly', venue: 'Up the wet lane', info: 'Small things', rsvp: 'How many cups?' },
  demo: {
    cover: { partnerA: 'Rain, Chai & All of Us', subtitle: 'at Mrunal and Sahil\'s place', heading: 'A weekend get-together', message: 'No reason at all. It has been raining for a week and we have made too much batter.', date: '2027-07-17', time: '16:30', city: 'Chiplun, Maharashtra' },
    invite: { greeting: 'Dear friends', hosts: 'Mrunal & Sahil Sawant (demo)', request: 'would like you on the verandah for', message: 'Bring an umbrella, a story and an appetite. Leave the office laptop where it is.' },
    events: [['Chai and kanda bhaji', '16:30', '18:00', 'Ginger chai by the kettle. Onion, potato and green chilli bhaji till the batter ends.'], ['Cards, carrom, chatter', '18:00', '20:00', 'On the verandah if the wind is kind, in the hall if it is not.', 'Clothes that can get wet'], ['Something hot for dinner', '20:00', '22:00', 'Pithla bhakri, dal khichdi, and roasted corn for whoever is still here.']],
    venue: ['Sawant house, green gate (demo)', 'Chiplun, Ratnagiri, Maharashtra', 'Second lane after the old banyan'],
    info: [['parking', 'Cars', 'Leave them at the temple ground. The lane is all mud.'], ['weather', 'If it pours', 'We have towels and slippers. On a red alert, stay home. We will pick a new date.'], ['kids', 'Children', 'Paper boats with a grown-up beside them. Send spare clothes.'], ['diet', 'Food', 'All vegetarian. Tell us if you skip onion.']],
    rsvp: 'Just a number is enough, so we buy the right amount of milk.', deadline: '2027-07-15', closing: ['Wipe your feet, come in', 'The door is open from half past four.', 'Mrunal & Sahil']
  }
});
export default config;
