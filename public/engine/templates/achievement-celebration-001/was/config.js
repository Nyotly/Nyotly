// The look this design had until 2026-12-28T11:14:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Personal achievement celebration: a snow mountain drawn like a contour map. The guest pulls a flag up the switchbacks; three camps light
// as it passes (the people who helped along the way), and at the top the whole sky turns vermilion.
// Art: scripts/art/d_achievement_celebration.py. No fixed date. Demo: a first full marathon (42.195 km); lunch on Saturday, 20 November 2027.
export const config = design({
  id: 'achievement-celebration-001', name: 'Flag on the Summit', occasion: 'birthday', for: ['achievement-celebration'], titleSuffix: 'Achievement Celebration invitation',
  words: { name: 'Name of the person', sub: 'The achievement (e.g. finished her first marathon)', date: 'Party date', time: 'Starts at' },
  card: { opens: 'Pull the flag to the top', style: 'Modern', palette: 'light',
    summary: 'An achievement celebration invitation: guests pull a flag up a snowy contour-map mountain, three camps light on the way, and the sky turns vermilion at the top.',
    features: ['Pull-the-flag opening', 'Original contour-map mountain artwork', 'Space for the story behind the win', 'Thank-you note to the people who helped', 'Programme with timings', 'Countdown to the party', 'Map and directions', 'Guest RSVP'] },
  fonts: ['Big Shoulders Display:wght@700;800;900', 'Albert Sans:wght@400;500;600;700'],
  palette: { vermilion: '#D63C1E', snow: '#FBFCFD', ice: '#C9D8E4', ink: '#1B2A3A', flag: '#FFC53A' },
  look: { foot: 'scene', cover: 'poster', cards: 'path', count: 'big', info: 'chips', head: 'left' },
  live: true, acts: { leave: [200, 300, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 330, dir: -1 }, kicker: 'The last stretch', sayKick: 'All the way to the top', prompt: 'Pull the flag up', label: 'Invitation: achievement celebration',
    steps: [[80, 'top'], [420, 'sky']], nameAt: 1500, leaveAt: 4900, bits: { n: 26, cls: 'acbits' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Days to the summit lunch', events: 'The easy part', venue: 'Base camp', info: 'Pack light', rsvp: 'Are you climbing with us?' },
  demo: {
    cover: { partnerA: 'Kavita Negi', subtitle: 'finished her first marathon at 46', heading: 'Achievement celebration', message: 'Forty-two kilometres, two old knees and one stubborn woman. Come and eat with her.', date: '2027-11-20', time: '11:00', city: 'Shimla, Himachal Pradesh' },
    invite: { greeting: 'Dear friends and family', hosts: 'Rajeev, Tanya & Kabir Negi (demo)', request: 'invite you to celebrate', message: 'Three years ago she could not run to the bus stop. She trained at five every morning, stopped for a bad ankle, and started again. If you ever held a water bottle or minded the shop for her, this lunch is for you too.' },
    events: [['One slow kilometre', '11:00', '11:45', 'An easy walk together through the deodars. Running is not allowed.', 'Walking shoes'], ['Lunch in the garden', '12:30', '14:30', 'Chana madra, siddu with ghee, rice and warm meetha.'], ['Thank you, one by one', '14:30', '15:30', 'Kavita has a list of names and a few words for each.']],
    venue: ['Deodar House (demo)', 'Mashobra, Shimla, Himachal Pradesh', 'Five minutes above the bus stop (demo)'],
    info: [['weather', 'Cold after three', 'Bring a warm layer, even if the sun is out.'], ['accessible', 'Not walking?', 'Come straight for lunch at 12:30. The garden is level.'], ['gift', 'No gifts', 'Bring a story from the training days.'], ['parking', 'Parking', 'Small cars only. Please share a ride.']],
    rsvp: 'Tell us how many plates, and whether you will walk the kilometre.', deadline: '2027-11-14', closing: ['See you at the top', 'Nobody gets up a hill alone. Thank you for every push.', 'Kavita, Rajeev, Tanya and Kabir']
  }
});
export default config;
