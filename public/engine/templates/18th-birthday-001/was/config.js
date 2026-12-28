// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// 18th birthday: a rooftop neon sign at midnight. The guest switches on the 1, the two rings of the 8 and the key, tube by tube.
// Art: scripts/art/d_18th_birthday.py. Demo date: Saturday 19 June 2027; the cake is cut at midnight, when the birthday starts.
export const config = design({
  id: '18th-birthday-001', name: 'Rooftop Neon', occasion: 'birthday', for: ['18th-birthday'], titleSuffix: '18th birthday invitation',
  words: { name: 'Birthday name', sub: 'Line below (e.g. is officially eighteen)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Switch on the neon 18', style: 'Modern', palette: 'dark',
    summary: 'An 18th birthday invitation: guests touch four neon tubes, the 18 and its key flicker on above the city, and the whole rooftop lights up.',
    features: ['Four-tube neon opening', 'Rooftop city artwork for phone and laptop', 'Countdown to the party', 'Night programme up to the midnight cake', 'Travel and pick-up notes', 'Venue with Google Maps', 'Guest RSVP'] },
  fonts: ['Tilt Neon', 'Sora:wght@400;600;700'],
  palette: { midnight: '#0D0B2B', hot: '#FF2E88', cyan: '#22E3FF', yellow: '#FFE14A', plum: '#7A2478' },
  look: { foot: 'wide', cover: 'full', cards: 'list', count: 'line', info: 'list' }, coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 460, 2.2], rsvp: { cam: [200, 450, 390], ar: 1 } },
  opening: { act: 'each', eachWait: 650, kicker: 'The power is off', sayKick: 'Lights on for', prompt: 'Touch each neon tube', label: 'Invitation: an 18th birthday party',
    steps: [[100, 'chase'], [450, 'roof']], nameAt: 1200, leaveAt: 4600, bits: { n: 16, cls: 'nk-sparks' } },
  music: { mood: 'festive' },
  titles: { countdown: 'Lights on in', events: 'Till midnight', venue: 'The rooftop', rsvp: 'On the list?' },
  demo: {
    cover: { partnerA: 'Simran', subtitle: 'is officially eighteen', heading: 'One night on the roof', message: 'Eighteen years of being told to come home early. This time home is coming to the party.', date: '2027-06-19', time: '20:30', city: 'Chandigarh' },
    invite: { greeting: 'Dear friends and cousins', hosts: 'Harpreet & Manjit Gill (demo)', request: 'invite you to a rooftop night for the 18th birthday of', message: 'Her birthday starts at midnight, so that is when we cut the cake. Please stay for it.' },
    events: [['Doors and dinner', '20:30', '22:00', 'Kulcha counter, noodles and cold mango shakes under the lights.', 'Black with one bright colour'], ['Dance floor', '22:00', '23:50', 'Half Punjabi, half everything else. Wireless headphones after ten, so the street can sleep.'], ['Midnight cake', '00:00', '00:30', 'Count down from eighteen, in your loudest whisper.', '', '2027-06-20']],
    venue: ['The Gill family rooftop (demo)', 'Sector 35, Chandigarh', 'Lift to the top floor, then one flight up (demo)'],
    info: [['transport', 'Getting home', 'Cars leave together at 12:45 AM. Ask for a seat.'], ['food', 'Food and drinks', 'Vegetarian and chicken. No alcohol.'], ['contact', 'For parents', 'Harpreet and Manjit are there all night.'], ['weather', 'If it rains', 'Same time, one floor down.']],
    rsvp: 'Add your name and one song you will dance to.', deadline: '2027-06-13', closing: ['See you under the sign', 'Come dressed to dance. Leave with a cousin you did not know you had.', 'Simran']
  }
});
export default config;
