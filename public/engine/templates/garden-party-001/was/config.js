// The look this design had until 2026-12-30T05:04:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Garden party: a white iron gate under a wisteria arch in a hill-town garden. The guest pulls the gate; the haze clears, the wisteria
// opens and butterflies come out over the lawn and the lemonade. Art: scripts/art/d_garden_party.py.
// Demo date: Sunday 4 April 2027 (free choice, wisteria season). Pukhlein is a Khasi sweet of rice flour and jaggery, fried; sha is tea.
// A Khasi couple does not share a clan name (marriage within the clan is taboo), so the hosts have two surnames.
export const config = design({
  id: 'garden-party-001', name: 'Wisteria Gate', occasion: 'parties', for: ['garden-party'], titleSuffix: 'Garden party invitation', single: true,
  words: { name: 'Party name or host', sub: 'Line below the name', date: 'Party date', time: 'Gate opens at' },
  card: { opens: 'Pull the garden gate', style: 'Floral', palette: 'pastel',
    summary: 'A garden party invitation: guests pull open a white iron gate, wisteria blooms over the arch, and butterflies fly out from the lawn.',
    features: ['Garden-gate opening', 'Original wisteria and flower border', 'Afternoon plan on a garden path', 'Countdown to the gate', 'Garden address with map', 'Weather and shoe notes', 'Guest RSVP'] },
  fonts: ['Rozha One', 'Alegreya Sans:wght@400;500;700;800'],
  palette: { leaf: '#2C6B41', lilac: '#BF9BEB', violet: '#5E3A9E', petal: '#FBF8FF', lemon: '#FFD84D' },
  look: { foot: 'wide', cover: 'frame', cards: 'path', count: 'strip', info: 'grid' }, coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 480, 3.2], rsvp: { cam: [200, 470, 390], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 170, dir: 1 }, kicker: 'The garden is in flower', sayKick: 'The gate is open for', prompt: 'Pull the gate open', label: 'Invitation: a garden party',
    steps: [[80, 'open'], [500, 'bloom'], [800, 'fly']], nameAt: 1500, leaveAt: 5200, bits: { n: 20, cls: 'gpPet' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'The gate opens in', events: 'Along the path', venue: 'The garden', info: 'Before you wander in', rsvp: 'Will you come and sit outside?' },
  demo: {
    cover: { partnerA: 'Lemonade on the Lawn', subtitle: 'a garden party with Daphi and Banri', heading: 'The wisteria is out', message: 'It flowers for two weeks and it seems a pity to look at it alone.', date: '2027-04-04', time: '14:00', city: 'Laitumkhrah, Shillong' },
    invite: { greeting: 'Dear friends and neighbours', hosts: 'Daphi Lyngdoh & Banri Nongrum (demo)', request: 'invite you into the garden for', message: 'There will be chairs in the shade, a long jug of lemonade and nothing at all to hurry for.' },
    events: [['Lemonade under the arch', '14:00', '15:00', 'Pick a glass, pick a straw hat, find your chair.', 'Florals, linen, flat shoes'], ['Croquet and cuttings', '15:00', '16:15', 'A slow game on the lawn. Banri will pot a cutting for everyone to take home.'], ['Tea and cake', '16:15', '17:30', 'Lemon cake, cucumber sandwiches, warm pukhlein and a big pot of sha (tea).']],
    venue: ['The Lyngdoh garden (demo)', 'Laitumkhrah, Shillong, Meghalaya', 'White gate past the old post box (demo)'],
    info: [['dress', 'Shoes', 'The lawn is soft. Heels will sink.'], ['weather', 'If it showers', 'We carry the cake to the verandah.'], ['kids', 'Children', 'A treasure hunt starts at three.'], ['medical', 'Bees and pollen', 'Tell us of allergies. We will seat you indoors.']],
    rsvp: 'Tell us how many chairs to carry out.', deadline: '2027-03-30', closing: ['Mind the daisies', 'Come through the white gate and follow the sound of ice in glasses.', 'Daphi & Banri']
  }
});
export default config;
