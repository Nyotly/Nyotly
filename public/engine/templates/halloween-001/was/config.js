// The look this design had until 2026-12-30T08:11:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Halloween: a big pumpkin waits on the steps of an old hill bungalow with its face only chalked on. One touch carves it: eyes,
// nose and grin light up one by one, then the windows, a shy ghost, the smaller pumpkins and the bats.
// Art: scripts/art/d_halloween.py. Halloween is 31 October every year; in 2027 a Sunday, two days after Diwali (29 October 2027).
export const config = design({
  id: 'halloween-001', name: 'Boo Bungalow', occasion: 'parties', for: ['halloween'], titleSuffix: 'Halloween party invitation',
  words: { name: 'Party name', sub: 'Line below (e.g. who is hosting)', date: 'Halloween date', time: 'Party starts at' },
  card: { opens: 'Carve the pumpkin', style: 'Playful', palette: 'dark',
    summary: 'A Halloween invitation: one touch carves the chalk-marked pumpkin, its grin lights up, and the old bungalow behind it wakes with bats and a shy ghost.',
    features: ['Carve-the-pumpkin opening', 'Original haunted bungalow artwork', 'Trick-or-treat programme', 'Countdown to the fright night', 'Costume and candy notes', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Spicy Rice', 'Quicksand:wght@500;600;700'],
  palette: { midnight: '#1D0F36', violet: '#7450A8', pumpkin: '#FF9A3D', moon: '#FFE6B8', leaf: '#8FA84A' },
  look: { foot: 'wide', cover: 'full', cards: 'tag', count: 'big', info: 'notes' }, coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 630, 2.6], rsvp: { cam: [200, 590, 300], ar: 1.15 } },
  opening: { act: 'tap', kicker: 'The lights are off. For now.', sayKick: 'Come if you dare to', prompt: 'Tap to carve the pumpkin', label: 'Invitation: Halloween party',
    steps: [[60, 'cut'], [1000, 'glow'], [1500, 'wake']], nameAt: 1900, leaveAt: 5200, bits: { n: 24, cls: 'hw-sparks' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Nights left to hide', events: 'What happens after dark', venue: 'Find the house', info: 'Survival notes', rsvp: 'Brave enough?', closing: 'Sleep well until then' },
  demo: {
    cover: { partnerA: 'Boo Bungalow', subtitle: 'a Halloween party for all ages', heading: 'Someone left the gate open', message: 'Pumpkins on the steps, sweets in the bowl and one ghost who is more scared of you.', date: '2027-10-31', time: '17:30', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'Dear witches, wizards and small monsters', hosts: 'Tanvi & Joel Mascarenhas (demo)', request: 'dare you to visit us at', message: 'It is the Sunday after Diwali, so bring your leftover sweets and your best scary face. Everything here is funny-scary, never nasty.' },
    events: [['Trick or treat', '17:30', '18:30', 'Eight doors in the lane are playing. Look for the orange lantern and knock twice.', 'Any costume you like'], ['Carve a pumpkin', '18:30', '19:30', 'We have the pumpkins and the spoons. Grown-ups hold the knives.'], ['The brave walk', '19:30', '20:00', 'A dark corridor, some cold spaghetti and a lot of giggling. You may turn back at any time.'], ['Monster supper', '20:00', '21:30', 'Mummy rolls, pumpkin soup and a very green cake.']],
    venue: ['The Mascarenhas house (demo)', 'Cooke Town, Bengaluru, Karnataka', 'The gate with two pumpkins (demo)'],
    info: [['dress', 'Costumes', 'Home-made is best. Please keep masks off on the stairs.'], ['kids', 'Little ones', 'The front room stays bright and quiet for under-fives.'], ['diet', 'Sweets', 'All treats are egg-free. Nuts are in a separate, marked bowl.'], ['essentials', 'Bring', 'A bag for sweets and a small torch.']],
    rsvp: 'Tell us how many of you are coming, and what you will be.', deadline: '2027-10-26', closing: ['Sleep well until then', 'If you hear a tap at the window, it is only the ghost asking what time you will come.', 'Tanvi, Joel & the ghost']
  }
});
export default config;
