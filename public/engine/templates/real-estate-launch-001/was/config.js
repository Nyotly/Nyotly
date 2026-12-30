// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Real estate project launch: the masterplan of a township seen from above at night. The guest touches the park, the lake, the club and
// the towers; each lights up, then the lamps run along the roads and the project's name appears. The page makes no claim about price,
// returns, approvals or possession, and says that the plan is an artist's view. Art: scripts/art/d_real_estate_launch.py. Demo date: Saturday 17 April 2027.
export const config = design({
  id: 'real-estate-launch-001', name: 'Night Masterplan', occasion: 'housewarming', for: ['real-estate-launch'], titleSuffix: 'Real estate project launch invitation',
  words: { name: 'Project or township name', sub: 'Line below (e.g. a township by the lake)', date: 'Launch date', time: 'Start time' },
  card: { opens: 'Light the four parts', style: 'Luxury', palette: 'dark',
    summary: 'A project launch invitation: guests light the park, lake, club and towers on a night masterplan, then the road lamps come on and your project name appears.',
    features: ['Light-the-masterplan opening', 'Original aerial township artwork', 'Separate wide cover for laptops', 'Launch evening timings', 'Countdown to the launch', 'Venue with Google Maps', 'Guest RSVP'] },
  fonts: ['Marcellus', 'Mulish:wght@400;500;600;700'],
  palette: { night: '#041A15', forest: '#0B3A2D', gold: '#E3BE6E', lamp: '#FFD98A', water: '#1C6673' },
  look: { foot: 'wide', cover: 'full', cards: 'panel', count: 'round', info: 'list' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'A new address, by night', sayKick: 'You are invited to see', prompt: 'Light the four parts', label: 'Invitation: a real estate project launch',
    steps: [[150, 'roads']], nameAt: 1100, leaveAt: 4500, eachWait: 700 },
  music: { mood: 'elegant' },
  titles: { countdown: 'The lights come on in', events: 'Launch evening', venue: 'How to find us', info: 'For your visit', rsvp: 'May we save you a place?' },
  demo: {
    cover: { partnerA: 'Saptavan', subtitle: 'A township around a lake', heading: 'Project launch', message: 'Join us at dusk to walk the site, meet the planners and see the masterplan lit up.', date: '2027-04-17', time: '18:30', city: 'Hyderabad, Telangana' },
    invite: { greeting: 'Dear guest', hosts: 'The Saptavan team (demo)', request: 'request the pleasure of your company at the launch of', message: 'Spend an evening by the water. Look around, ask every question and take your time. There is nothing to sign.' },
    events: [['Arrival by the lake', '18:30', '19:15', 'A welcome drink and a short walk along the water.'], ['The masterplan', '19:15', '20:00', 'The planners explain the park, the lake, the club and the homes.', 'Evening wear'], ['Dinner under the trees', '20:00', '22:00', 'Hyderabadi and vegetarian dinner with live flute and sitar.']],
    venue: ['Saptavan site pavilion (demo)', 'Shankarpally Road, Hyderabad, Telangana', 'Follow the lamps from the main gate (demo)'],
    info: [['transport', 'Shuttle', 'A shuttle runs from the metro station every half hour from 5:30 PM.'], ['essentials', 'Footwear', 'The lake walk is on a gravel path, so wear flat shoes.'], ['accessible', 'Easy access', 'Carts are ready at the gate for anyone who needs one.'], ['info', 'About the pictures', 'Artist’s impression, not a site drawing. The project’s RERA number and website go here (demo).']],
    rsvp: 'Please reply so that we can arrange your shuttle and dinner.', deadline: '2027-04-10', closing: ['Until the evening', 'We look forward to walking the grounds with you.', 'The Saptavan team']
  }
});
export default config;
