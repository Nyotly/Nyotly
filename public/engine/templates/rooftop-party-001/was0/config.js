// The look this design had until 2026-12-30T03:40:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Rooftop party: a city terrace at blue hour with the black water tank, a charpai and a wire of bulbs. Every bulb the guest touches lights up
// and wakes one part of the city. Art: scripts/art/d_rooftop_party.py. Demo date: Saturday 23 January 2027 (free choice, before Ramzan).
export const config = design({
  id: 'rooftop-party-001', name: 'Blue Hour', occasion: 'parties', for: ['rooftop-party'], titleSuffix: 'Rooftop party invitation', single: true,
  words: { name: 'Party name or host', sub: 'Line below the name', date: 'Party date', time: 'Start time' },
  card: { opens: 'Light the five bulbs', style: 'Modern', palette: 'dark',
    summary: 'A rooftop party invitation: guests touch five bulbs on a wire, each one lights a part of the city, and the terrace glows amber at blue hour.',
    features: ['Five-bulb opening', 'Original terrace and skyline artwork', 'Evening plan from sunset', 'Countdown to blue hour', 'Building and lift directions', 'Google Maps venue', 'Guest RSVP'] },
  fonts: ['Unbounded:wght@600;700;800', 'Albert Sans:wght@400;500;600;700'],
  palette: { midnight: '#12143F', indigo: '#2C318F', violet: '#5F4CB4', amber: '#FFC25C', tangerine: '#FF8A3D' },
  look: { foot: 'wide', cover: 'full', cards: 'ticket', count: 'strip', info: 'grid', head: 'left' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 320, 2.2], rsvp: { cam: [200, 500, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'The terrace is open', sayKick: 'Come upstairs for', prompt: 'Light all five bulbs', label: 'Invitation: a rooftop party',
    steps: [[50, 'door'], [350, 'lit']], nameAt: 1000, leaveAt: 4400 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Bulbs on in', events: 'From sunset', venue: 'Which terrace', info: 'Before you climb', rsvp: 'Are you coming up?' },
  demo: {
    cover: { partnerA: 'Blue Hour', subtitle: 'one terrace, one long evening', heading: 'Rhea and Kunal are on the roof', message: 'The sky does something good at half past six. We have the bulbs, the speaker and a charpai with your name on it.', date: '2027-01-23', time: '18:00', city: 'Bandra West, Mumbai' },
    invite: { greeting: 'Hello from the seventh floor', hosts: 'Rhea Fernandes & Kunal Bhatia (demo)', request: 'would like you on their terrace for', message: 'Friends, neighbours and the friend you always bring along are all welcome.' },
    events: [['Sky watching', '18:00', '19:00', 'Cold drinks and salted peanuts by the parapet while the light goes.'], ['Bulbs on', '19:00', '20:30', 'Pav bhaji off the big tawa, paneer rolls and prawn koliwada.', 'Something you can sit on the floor in'], ['Low volume, long talk', '20:30', '23:00', 'The speaker goes down at ten for the neighbours. The chai does not.']],
    venue: ['Terrace, Sea Breeze Building (demo)', 'Off Hill Road, Bandra West, Mumbai', 'The building with the blue gate (demo)'],
    info: [['accessible', 'Lift', 'Up to the 7th floor, then twelve steps with a rail.'], ['weather', 'Bring a layer', 'It gets windy after eight. We have a few shawls.'], ['parking', 'Parking', 'None in the lane. An auto or a cab is easier.'], ['kids', 'Children', 'Welcome, with a grown-up near the parapet.']],
    rsvp: 'Tell us how many are coming so we can borrow enough cushions.', deadline: '2027-01-19', closing: ['See you above the traffic', 'Come before half past six if you can. The best part is free and lasts twenty minutes.', 'Rhea & Kunal']
  }
});
export default config;
