// The look this design had until 2026-12-30T11:52:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Pool party: the pool from straight above. One touch makes a splash, rings run across the water and the floats drift in
// (flamingo, doughnut, swim ring, melon, ball). Art: scripts/art/d_pool_party.py. Demo date: Sunday 9 May 2027 (free choice, before the monsoon).
export const config = design({
  id: 'pool-party-001', name: 'Big Splash', occasion: 'parties', for: ['pool-party'], titleSuffix: 'Pool party invitation', single: true,
  words: { name: 'Party name or host', sub: 'Line below the name', date: 'Party date', time: 'Start time' },
  card: { opens: 'Pull the diving board', style: 'Playful', palette: 'light',
    summary: 'A pool party invitation: guests pull down a diving board and let go, and it throws a flamingo into water that really splashes. Then the page sinks with them, from the shallow end to the floor of the pool.',
    features: ['Spring-board opening', 'Water that moves', 'A page that goes from shallow to deep', 'Afternoon plan', 'Countdown to the splash', 'Pool address with Google Maps', 'Safety and towel notes', 'Guest RSVP'] },
  fonts: ['Dela Gothic One', 'Rubik:wght@400;500;600;700'],
  palette: { aqua: '#2CC5D3', deep: '#0A5570', coral: '#FF6B4A', flamingo: '#FF7F9C', sand: '#FFE4CF', sunshine: '#FFD23F' },
  look: { cover: 'poster', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T21:35:00Z',
  live: true,
  opening: { kicker: 'The water is ready', sayKick: 'Jump in, it is', prompt: 'Pull the board down, let go', label: 'Invitation: a pool party' },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Splash in', events: 'Wet, dry, repeat', venue: 'Where the water is', info: 'Pack a bag', rsvp: 'Are you jumping in?' },
  demo: {
    cover: { partnerA: 'Sunday Splash', subtitle: 'floats, mangoes and a loud playlist', heading: 'The Sethis are filling the pool', message: 'It is far too hot to do anything else. Come in your swimwear and leave with wet hair.', date: '2027-05-09', time: '15:30', city: 'Chhatarpur, New Delhi' },
    invite: { greeting: 'Hello, melting people', hosts: 'Mehak & Rohan Sethi', request: 'have blown up nine floats and want you at', message: 'Children, non-swimmers (shallow end, please) and people who only dip their feet are all welcome. The flamingo is first come, first served.' },
    events: [['Everybody in', '15:30', '17:00', 'Music on, floats out. The shallow end is for the little ones.', 'Swimwear, please no cotton tees'], ['Snack break', '17:00', '17:45', 'Mango slices, bhel, grilled corn and cold nimbu pani by the deck.'], ['Water polo, badly', '17:45', '19:00', 'Two teams, one beach ball and no real rules. Dry off with chai.']],
    venue: ['Sethi farmhouse', 'Chhatarpur, New Delhi', 'White gate with the blue tiles'],
    info: [['essentials', 'Bring', 'A towel, slippers, sunscreen and dry clothes.'], ['kids', 'Children', 'A lifeguard is on duty. Stay within arm’s reach of little ones.'], ['info', 'Changing rooms', 'Two rooms and a shower beside the pool.'], ['weather', 'If it rains', 'We move to the verandah with the same snacks.']],
    rsvp: 'Tell us how many are swimming and how many are only here for the corn.', deadline: '2027-05-05', closing: ['Last one in brings the towels', 'See you on Sunday. The water will be cold and the playlist will be loud.', 'Mehak & Rohan']
  }
});
export default config;
