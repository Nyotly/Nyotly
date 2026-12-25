// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Pool party: the pool from straight above. One touch makes a splash, rings run across the water and the floats drift in
// (flamingo, doughnut, swim ring, melon, ball). Art: scripts/art/d_pool_party.py. Demo date: Sunday 9 May 2027 (free choice, before the monsoon).
export const config = design({
  id: 'pool-party-001', name: 'Big Splash', occasion: 'parties', for: ['pool-party'], titleSuffix: 'Pool party invitation', single: true,
  words: { name: 'Party name or host', sub: 'Line below the name', date: 'Party date', time: 'Start time' },
  card: { opens: 'Tap the water', style: 'Playful', palette: 'light',
    summary: 'A pool party invitation: guests tap still water, a splash sends out rings, and a flamingo, a doughnut and other floats drift in.',
    features: ['Splash opening', 'Original pool floats artwork', 'Afternoon plan', 'Countdown to the splash', 'Pool address with Google Maps', 'Safety and towel notes', 'Guest RSVP'] },
  fonts: ['Dela Gothic One', 'Rubik:wght@400;500;600;700'],
  palette: { aqua: '#2CC5D3', deep: '#0A5570', coral: '#FF6B4A', flamingo: '#FF7F9C', sand: '#FFE4CF', sunshine: '#FFD23F' },
  look: { foot: 'scene', cover: 'poster', cards: 'tag', count: 'tiles', info: 'chips', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'The water is ready', sayKick: 'Jump in, it is', prompt: 'Tap to make a splash', label: 'Invitation: a pool party',
    steps: [[60, 'splash'], [450, 'float']], nameAt: 1500, leaveAt: 5000 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Splash in', events: 'Wet, dry, repeat', venue: 'Where the water is', info: 'Pack a bag', rsvp: 'Are you jumping in?' },
  demo: {
    cover: { partnerA: 'Sunday Splash', subtitle: 'floats, mangoes and a loud playlist', heading: 'The Sethis are filling the pool', message: 'It is far too hot to do anything else. Come in your swimwear and leave with wet hair.', date: '2027-05-09', time: '15:30', city: 'Chhatarpur, New Delhi' },
    invite: { greeting: 'Hello, melting people', hosts: 'Mehak & Rohan Sethi (demo)', request: 'have blown up nine floats and want you at', message: 'Children, non-swimmers (shallow end, please) and people who only dip their feet are all welcome. The flamingo is first come, first served.' },
    events: [['Everybody in', '15:30', '17:00', 'Music on, floats out. The shallow end is for the little ones.', 'Swimwear, please no cotton tees'], ['Snack break', '17:00', '17:45', 'Mango slices, bhel, grilled corn and cold nimbu pani by the deck.'], ['Water polo, badly', '17:45', '19:00', 'Two teams, one beach ball and no real rules. Dry off with chai.']],
    venue: ['Sethi farmhouse (demo)', 'Chhatarpur, New Delhi', 'White gate with the blue tiles (demo)'],
    info: [['essentials', 'Bring', 'A towel, slippers, sunscreen and dry clothes.'], ['kids', 'Children', 'A lifeguard is on duty. Stay within arm’s reach of little ones.'], ['info', 'Changing rooms', 'Two rooms and a shower beside the pool.'], ['weather', 'If it rains', 'We move to the verandah with the same snacks.']],
    rsvp: 'Tell us how many are swimming and how many are only here for the corn.', deadline: '2027-05-05', closing: ['Last one in brings the towels', 'See you on Sunday. The water will be cold and the playlist will be loud.', 'Mehak & Rohan']
  }
});
export default config;
