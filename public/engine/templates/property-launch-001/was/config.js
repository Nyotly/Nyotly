// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Property launch: an architect's white paper model stands on contour-cut layers. While the guest holds, the building rises floor by
// floor beside a blueprint scale; the terraces, trees and visitors arrive and the lamps inside come on. No price, return, booking or
// approval claims anywhere: the page is an invitation to see a model. Art: scripts/art/d_property_launch.py. Demo date: Saturday 27 February 2027.
export const config = design({
  id: 'property-launch-001', name: 'Contour House', occasion: 'housewarming', for: ['property-launch'], titleSuffix: 'Property launch invitation',
  words: { name: 'Property or project name', sub: 'Line below (e.g. a first look at the model)', date: 'Launch date', time: 'Start time' },
  card: { opens: 'Hold to raise the building', style: 'Modern', palette: 'light',
    summary: 'A property launch invitation: guests press and hold, and a white paper model rises floor by floor on its contour-cut hill until the lamps come on.',
    features: ['Building rises floor by floor', 'Original paper model artwork', 'Room for your project name', 'Launch evening timings', 'Countdown to the launch', 'Venue with Google Maps', 'Guest RSVP'] },
  fonts: ['Josefin Sans:wght@300;400;600', 'Figtree:wght@400;500;600;700'],
  palette: { paper: '#F7F5F0', putty: '#DAD4C6', blueprint: '#2456A6', ink: '#1C2740', lamp: '#FFC86B' },
  look: { foot: 'scene', cover: 'split', cards: 'ticket', count: 'line', info: 'grid', side: 'right' },
  live: true, acts: { leave: [200, 500, 2.4], rsvp: { cam: [200, 480, 390], ar: 1 } },
  opening: { act: 'hold', holdMs: 2600, kicker: 'You are invited to a launch', sayKick: 'Introducing', prompt: 'Hold to raise the building', label: 'Invitation: a property launch',
    steps: [[150, 'pop'], [650, 'lamps']], nameAt: 1300, leaveAt: 4500 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Until the launch', events: 'The evening', venue: 'Visit us here', info: 'Plan your visit', rsvp: 'Shall we expect you?' },
  demo: {
    cover: { partnerA: 'Contour House', subtitle: 'Terraced homes on a hillside', heading: 'Property launch', message: 'We have worked on this model for two years. Come and walk around it with the people who designed it.', date: '2027-02-27', time: '17:30', city: 'Pune, Maharashtra' },
    invite: { greeting: 'Dear guest', hosts: 'Joglekar & Shaikh Architects (demo)', request: 'invite you to the launch of', message: 'See the model, open the drawings and ask us anything. The evening is a first look, with no obligation of any kind.' },
    events: [['Welcome & model', '17:30', '18:15', 'Coffee, and time to look closely at the paper model.'], ['How it was drawn', '18:15', '19:00', 'The architects explain the slope, the terraces and the light.', 'Smart casual'], ['Drawings & dinner', '19:00', '21:00', 'Floor plans on the tables and a light dinner on the terrace.']],
    venue: ['The Model Room (demo)', 'Baner Road, Pune, Maharashtra', 'Second floor, above the garden café (demo)'],
    info: [['parking', 'Valet parking', 'Hand over your car at the main porch.'], ['accessible', 'Lift access', 'A lift opens beside the Model Room.'], ['kids', 'Children', 'A paper-building table is ready for them.'], ['info', 'About the pictures', 'Artist’s impression only. The project’s RERA number and website go here (demo).']],
    rsvp: 'Please reply with the number of guests so that we can seat you.', deadline: '2027-02-22', closing: ['Come and look around', 'We would love to show you what we have made.', 'Meera Joglekar & Imran Shaikh']
  }
});
export default config;
