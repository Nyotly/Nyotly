// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Bachelor party: a weekend road trip to Jaisalmer. The guest pulls the gear down; the road runs, the sun drops and the dhaba's
// neon sign flickers on. Right-hand drive, sober drivers, seatbelts. Art: scripts/art/d_bachelor_party.py.
// Demo dates: Friday 5 to Sunday 7 February 2027, cool desert weather and before Ramzan begins (a bachelor trip has no fixed calendar date).
export const config = design({
  id: 'bachelor-party-001', name: 'Desert Highway', occasion: 'engagement', for: ['bachelor-party'], titleSuffix: 'Bachelor party invitation',
  words: { name: 'Groom’s first name', sub: 'Line below the name', date: 'Trip start date', time: 'Start time' },
  card: { opens: 'Pull the gear and go', style: 'Playful', palette: 'festive',
    summary: 'A road trip bachelor party invitation: guests pull the gear of an old car, the desert road starts to run and a neon dhaba sign lights up at dusk.',
    features: ['Pull-the-gear opening', 'Original dashboard, desert and neon artwork', 'Day-by-day road plan', 'Packing and driving notes', 'Meeting point with Google Maps', 'Guest RSVP', 'Upbeat music'] },
  fonts: ['Shrikhand', 'Barlow:wght@400;600;700'],
  palette: { sand: '#FFEFD8', teal: '#0B5560', tangerine: '#FF8A3D', rust: '#A83A1A', night: '#07303E' },
  look: { foot: 'scene', cover: 'split', cards: 'path', count: 'strip', info: 'chips', head: 'left' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 130, dir: 1 }, kicker: 'Last road trip before the ring', sayKick: 'Bachelor road trip with', prompt: 'Pull the gear down', label: 'Invitation: a bachelor road trip',
    steps: [[50, 'drive'], [500, 'dusk'], [1300, 'neon']], nameAt: 1900, leaveAt: 5400 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Engine starts in', events: 'The road plan', venue: 'Where we meet', info: 'Before we leave', rsvp: 'Are you in the car?', closing: 'Keep the aux ready' },
  demo: {
    cover: { partnerA: 'Dhruv', subtitle: 'gets one last road trip before the wedding', heading: 'Jodhpur to Jaisalmer, two jeeps', message: 'Three days of desert, dhabas and very loud singing. He knows the dates. He does not know the plan.', date: '2027-02-05', time: '07:30', city: 'Jodhpur, Rajasthan' },
    invite: { greeting: 'To the usual gang', hosts: 'Samar, Imran & Joel, who are driving (demo)', request: 'are taking a passenger, and it is', message: 'We have shared a hostel room, a cricket kit and one good shirt with this man. Come and help us return him well fed and on time.' },
    events: { show: true, title: 'The road plan', layout: 'spotlight', timer: 'none', items: [
      ['Tea & roll out', '2027-02-05', '07:30', '17:30', 'Clock Tower, Jodhpur', 'Kachori at the clock tower, then west on the desert highway. Lunch at the neon dhaba, in camp before sunset.', 'Comfortable, with a cap'],
      ['Dunes at Sam', '2027-02-06', '15:30', '21:30', 'Our camp near Sam (demo)', 'Jeep safari with a trained local driver, sunset, Manganiyar folk music and a bonfire dinner.', ''],
      ['Fort breakfast & home', '2027-02-07', '08:30', '18:00', 'Jaisalmer Fort', 'One slow walk through the golden fort, then the drive home in daylight.', '']
    ].map(([name, date, start, end, venue, description, dressCode]) => ({ name, date, start, end, venue, description, style: 'classic', tone: 'auto', dressCode })) },
    venue: ['Clock Tower parking (demo)', 'Sardar Market, Jodhpur, Rajasthan', 'Look for two orange jeeps (demo)'],
    info: [['transport', 'Driving', 'Three rested, sober drivers take turns, by daylight only. Seatbelts on, always.'], ['essentials', 'Pack', 'One small bag, sunscreen, a warm jacket for desert nights.'], ['stay', 'Stay', 'Two nights in a tented camp. Four to a tent, choose wisely.'], ['info', 'Cost', 'We split it equally. Samar has the sheet.']],
    rsvp: 'There are ten seats, each with a seatbelt. Tell us by the 20th so we can book the camp.', deadline: '2027-01-20', closing: ['Keep the aux ready', 'No speeches, no matching T-shirts. Only the road and the right people.', 'Samar, Imran & Joel']
  }
});
export default config;
