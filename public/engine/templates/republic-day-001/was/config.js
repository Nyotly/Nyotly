// The look this design had until 2026-12-29T22:17:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Republic Day: a misty January morning on the parade road. One touch and three aircraft cross the sky with saffron, white and green smoke,
// the lamps glow and the band steps off. Smoke colours only, no flag is drawn, so nothing can lie over it. Art: scripts/art/d_republic_day.py.
// 26 January 2027 is a Tuesday: the 78th Republic Day (the 77th was in 2026). The Constitution came into force on 26 January 1950.
export const config = design({
  id: 'republic-day-001', name: 'Hum, Bharat Ke Log', occasion: 'festivals', for: ['republic-day'], titleSuffix: 'Republic Day invitation',
  words: { name: 'School, society or host name', sub: 'Line below (e.g. invites you to the Republic Day function)', date: 'Republic Day date', time: 'Flag unfurling time' },
  card: { opens: 'Start the fly-past', style: 'Luxury', palette: 'dark',
    summary: 'One touch sends three aircraft over a misty parade road with saffron, white and green smoke, while the band marches towards the arch.',
    features: ['Fly-past opening', 'Original arch, band and winter morning', 'Unfurling, Preamble and programme timings', 'Countdown to 26 January', 'Venue with Google Maps', 'Guest RSVP', 'Stately music'] },
  fonts: ['Cinzel:wght@500;600;700', 'Source Sans 3:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { navy: '#0C1D45', mist: '#A98FA6', sandstone: '#F4E3BF', saffron: '#FF7A2A', green: '#1F8F55' },
  look: { foot: 'wide', cover: 'full', cards: 'panel', count: 'strip', info: 'grid' }, coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 480, 3], rsvp: { cam: [200, 650, 270], ar: 1.1 } },
  opening: { act: 'tap', kickerHi: 'गणतंत्र दिवस', kicker: '26 January 2027', sayKick: 'Republic Day at', prompt: 'Touch to start the fly-past', label: 'Invitation: Republic Day function',
    steps: [[40, 'fly'], [60, 'march']], nameAt: 1900, leaveAt: 5600 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Until the unfurling', events: 'Order of the day', venue: 'The parade ground', info: 'For our guests', rsvp: 'Will you be with us?', closing: 'Jai Hind' },
  demo: {
    cover: { partnerA: 'Himgiri Public School', subtitle: 'invites parents to the 78th Republic Day', heading: '26 January 2027', message: 'A parade by four houses, the Preamble in one voice, and hot soup after.', date: '2027-01-26', time: '09:00', city: 'Dehradun, Uttarakhand' },
    invite: { blessing: 'हम, भारत के लोग', greeting: 'Dear parents, teachers and old students', hosts: 'The Principal and staff, Himgiri Public School (demo)', request: 'invite you to the Republic Day function', message: 'On this day in 1950 our Constitution came into force. Class 5 will lead us all in reading its first lines.' },
    events: [['Guests take their seats', '08:30', '08:50', 'Tea is served near Gate 1. Please be seated by ten to nine.', 'Warm clothes'], ['Unfurling & anthem', '09:00', '09:15', 'The flag is unfurled by Col. Suresh Negi (Retd., demo), then the National Anthem.'], ['March past', '09:20', '10:00', 'Four houses, the scouts and guides, and the school band.'], ['The Preamble & songs', '10:00', '11:00', 'Class 5 leads the Preamble in Hindi and English. Everyone may join.']],
    venue: ['Main ground, Himgiri Public School (demo)', 'Rajpur Road, Dehradun, Uttarakhand', 'Entry from Gate 1 (demo)'],
    info: [['weather', 'Cold morning', 'It may be 6°C with mist. Bring a shawl and gloves.'], ['etiquette', 'Anthem', 'Please stand still, and keep phones silent.'], ['food', 'After the parade', 'Tomato soup, samosa and gajar halwa.'], ['parking', 'Parking', 'At the lower field. A school bus brings you up.']],
    rsvp: 'Tell us how many seats to keep for your family.', deadline: '2027-01-22', closing: ['Jai Hind', 'Come early, sit in the sun and cheer for every house.', 'Himgiri Public School']
  }
});
export default config;
