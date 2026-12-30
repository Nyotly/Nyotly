// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Dussehra (Vijayadashami): the evening of Ravan Dahan. Ravan, Kumbhkaran and Meghnad stand on the maidan as paper effigies.
// The guest draws the bow; the arrow flies to Ravan's navel (where the Ramlila says his life was kept), the effigy burns
// and fireworks open over the crowd. Ten heads: one large, four on one side, five on the other, as effigy makers build them.
// Art: scripts/art/d_dussehra.py. Dussehra 2027: Saturday 9 October (Drik Panchang, Prokerala).
export const config = design({
  id: 'dussehra-001', name: 'The Tenth Evening', occasion: 'festivals', for: ['dussehra'], titleSuffix: 'Dussehra invitation',
  words: { name: 'Family, society or committee name', sub: 'Line below (e.g. invites you to Ravan Dahan)', date: 'Dussehra date', time: 'Gathering starts at' },
  card: { opens: 'Draw the bow and release', style: 'Traditional', palette: 'festive',
    summary: 'A Dussehra invitation: guests pull back a bow and let go, the arrow finds the ten-headed Ravan, and the effigy goes up in flames and fireworks.',
    features: ['Bow that bends with the finger', 'Original ten-headed effigy and fair', 'Ramlila and Ravan Dahan timings', 'Countdown in days', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Yatra One', 'Hind:wght@400;500;600;700'],
  palette: { sand: '#FFE8D0', flame: '#B53A0C', black: '#1A0A10', sun: '#FFC24A', red: '#C4211F' },
  look: { foot: 'scene', cover: 'poster', cards: 'list', count: 'big', info: 'notes', head: 'left' },
  live: true, acts: { leave: [200, 480, 2.4], rsvp: { cam: [200, 500, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 130, dir: 1 }, kickerHi: 'विजयादशमी', kicker: 'Dussehra · Ravan Dahan', sayKick: 'Watch good win with', prompt: 'Pull the string down, let go', label: 'Invitation: Dussehra and Ravan Dahan',
    steps: [[20, 'fly'], [380, 'hit'], [620, 'burn'], [1350, 'fall'], [1800, 'works']], nameAt: 2000, leaveAt: 5600, bits: { n: 30, cls: 'dsBits' } },
  music: { mood: 'festive' },
  titles: { countdown: 'Until Ravan falls', events: 'Order of the evening', venue: 'The maidan', info: 'Before you come', rsvp: 'Shall we save you a place?' },
  demo: {
    cover: { partnerA: 'Gomti Vihar Residents', subtitle: 'invite you to Ravan Dahan on the maidan', heading: 'Vijayadashami 2027', message: 'Our own Ramlila, a forty-foot Ravan made by the colony’s children, and one very loud minute after sunset.', date: '2027-10-09', time: '17:00', city: 'Lucknow, Uttar Pradesh' },
    invite: { blessing: '॥ जय श्री राम ॥', greeting: 'Dear families of the colony', hosts: 'The Ramlila Committee, Gomti Vihar (demo)', request: 'invite you to celebrate the victory of Shri Ram', message: 'For three weeks our children have cut, pasted and painted ten heads. Come and clap for them before the arrow flies.' },
    events: [['The fair opens', '17:00', '18:00', 'Swings, chaat, bows and gadas for the little ones.'], ['Last scene of the Ramlila', '18:00', '19:00', 'Ram and Ravan meet. Our actors are your neighbours.', 'Anything festive, cotton is best'], ['Ravan Dahan', '19:00', '19:30', 'The arrow, the fire and ten minutes of fireworks.'], ['Aarti & prasad', '19:30', '20:30', 'Ram ji’s aarti, then hot jalebi and kachori.']],
    venue: ['Gomti Vihar Maidan (demo)', 'Gomti Nagar, Lucknow, Uttar Pradesh', 'Gate 2, beside the water tank (demo)'],
    info: [['info', 'Stand safe', 'Please stay behind the rope. The effigy falls to the north.'], ['etiquette', 'Little ones', 'It gets loud. Carry cotton for small ears.'], ['weather', 'Clean air', 'We use green crackers only, for ten minutes.'], ['parking', 'Parking', 'School ground, two minutes on foot.']],
    rsvp: 'Tell us how many are coming, so there is jalebi for all.', deadline: '2027-10-06', closing: ['Happy Dussehra', 'May the good in your home win every day, not only today.', 'Gomti Vihar Residents']
  }
});
export default config;
