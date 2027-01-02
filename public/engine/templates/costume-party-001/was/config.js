// The look this design had until 2026-12-30T10:06:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Costume party for grown-ups (not Halloween): a harlequin hides behind a mask on a stick in a moonlit Goan garden. The guest pulls the mask aside,
// golden eyes open, wink, and the paper star lanterns light. Art: scripts/art/d_costume_party.py. Demo date: Saturday 11 December 2027 (two nights before the full moon).
export const config = design({
  id: 'costume-party-001', name: 'Moonlit Masks', occasion: 'parties', for: ['costume-party'], titleSuffix: 'Costume party invitation', single: true,
  words: { name: 'Party name or host', sub: 'Line below the name', date: 'Party date', time: 'Start time' },
  card: { opens: 'Pull the mask aside', style: 'Luxury', palette: 'dark',
    summary: 'A costume party invitation: guests pull a feathered mask aside in a moonlit garden, golden eyes open and wink, and star lanterns light up.',
    features: ['Pull-the-mask opening', 'Original mask and harlequin artwork', 'Costume notes for guests', 'Evening programme with parade', 'Countdown to the unmasking', 'Google Maps venue', 'Guest RSVP'] },
  fonts: ['Grenze Gotisch:wght@500;600;700;800', 'Figtree:wght@400;500;600;700'],
  palette: { night: '#23082F', plum: '#5C1A63', magenta: '#B52C6E', orange: '#FF8A3A', moon: '#FFDFAE' },
  look: { foot: 'wide', cover: 'frame', cards: 'list', count: 'line', info: 'list' }, coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 385, 3], rsvp: { cam: [200, 390, 390], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 170, dir: 1 }, kicker: 'Who is behind it?', sayKick: 'You are wanted, in disguise, at', prompt: 'Pull the mask aside', label: 'Invitation: a costume party',
    steps: [[60, 'wake'], [500, 'lamps'], [2500, 'wink']], nameAt: 1100, leaveAt: 4700 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Masks on in', events: 'By moonlight', venue: 'Find the garden', info: 'In disguise', rsvp: 'Who are you coming as?' },
  demo: {
    cover: { partnerA: 'The Moonlit Mask', subtitle: 'a costume party for grown-ups', heading: 'Lara and Neil invite you, or somebody like you', message: 'Come as a queen, a pirate or a very serious teapot. Tell no one until midnight.', date: '2027-12-11', time: '20:00', city: 'Panjim, Goa' },
    invite: { greeting: 'Dear mysterious stranger', hosts: 'Lara D’Souza & Neil Kamat', request: 'request the pleasure of not recognising you at', message: 'We open the old garden, hang the star lanterns and lock up our real names for one night.' },
    events: [['Arrivals in disguise', '20:00', '21:00', 'A welcome drink and one guess each. Do not answer to your own name.', 'Any costume, any century'], ['The long table', '21:00', '22:15', 'Prawn rissóis, mushroom xacuti, pão and warm bebinca.'], ['Parade and dance', '22:15', '23:45', 'One walk around the fountain, three prizes, and a live band. No loudspeakers after ten.'], ['Unmasking', '23:45', '00:15', 'Masks off together, under the moon.']],
    venue: ['Casa Kamat garden', 'Fontainhas, Panjim, Goa', 'The orange house with oyster-shell windows'],
    info: [['dress', 'Costume', 'Homemade beats hired. A mask alone is enough.'], ['gift', 'Spare masks', 'There is a basket at the gate if you come without one.'], ['etiquette', 'Kind costumes', 'Please do not dress up as someone’s faith or community.'], ['transport', 'Getting home', 'Cabs are booked from half past eleven. Tell us if you need one.']],
    rsvp: 'Tell us how many are coming. Keep the costume a secret.', deadline: '2027-12-05', closing: ['We will not know you', 'Follow the star lanterns to the garden gate. The moon will be nearly full.', 'Lara & Neil']
  }
});
export default config;
