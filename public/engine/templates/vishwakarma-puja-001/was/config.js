// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Vishwakarma Puja: a small engineering works dressed for the puja. The guest pulls the lever; a real gear train (24, 16 and 12
// teeth, turning at the right speeds) starts, Bengal's puja-day kites climb over the saw-tooth roof and the diyas light.
// Art: scripts/art/d_vishwakarma_puja.py. Vishwakarma Puja 2027 (Kanya Sankranti): Friday 17 September (prokerala.com, two pages).
export const config = design({
  id: 'vishwakarma-puja-001', name: 'Workshop Kites', occasion: 'puja', for: ['vishwakarma-puja'], titleSuffix: 'Vishwakarma Puja invitation',
  words: { name: 'Workshop, factory or host name', sub: 'Line below (e.g. invites you for Vishwakarma Puja)', date: 'Puja date', time: 'Puja time' },
  card: { opens: 'Pull the workshop lever', style: 'Playful', palette: 'festive',
    summary: 'A Vishwakarma Puja invitation: guests pull the workshop lever, three garlanded gears turn together, and kites climb over the factory roof.',
    features: ['Lever and gears opening', 'Original workshop and kite art', 'Puja and lunch timings', 'Countdown', 'Venue with Google Maps', 'Guest RSVP for staff and customers', 'Festive music'] },
  fonts: ['Big Shoulders Display:wght@600;700;800', 'Barlow:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { steel: '#1D4C6C', sky: '#8FD0EA', orange: '#F08A14', copper: '#B4501A', paper: '#EDF4F8' },
  look: { foot: 'scene', cover: 'split', cards: 'ticket', count: 'strip', info: 'grid', head: 'left' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 200, dir: 1 }, kickerHi: '॥ ॐ विश्वकर्मणे नमः ॥', kicker: 'Today the tools are honoured', sayKick: 'Vishwakarma Puja at', prompt: 'Pull the lever down', label: 'Invitation: Vishwakarma Puja at the workshop',
    steps: [[100, 'run'], [500, 'lamps'], [700, 'petals']], nameAt: 1400, leaveAt: 4800, bits: { n: 24, cls: 'vkp' } },
  music: { mood: 'festive' },
  titles: { countdown: 'Until the lamps are lit', events: 'Order of the day', venue: 'Find the workshop', info: 'On the shop floor', rsvp: 'Shall we count you in?' },
  demo: {
    cover: { partnerA: 'Dutta Engineering Works', subtitle: 'invites you for Vishwakarma Puja', heading: 'Forty years at the lathe', message: 'On this one day the machines rest. We clean them, garland them and thank the hands that run them. Come and eat with us.', date: '2027-09-17', time: '10:00', city: 'Howrah, West Bengal' },
    invite: { blessing: '॥ ॐ विश्वकर्मणे नमः ॥', greeting: 'Dear customers, suppliers & neighbours', hosts: 'Tapan Dutta, Farida Khatun and the shop floor team (demo)', request: 'invite you to the puja at our workshop', message: 'My father started here in 1987 with one lathe and a borrowed vice. That lathe still gets the first garland.' },
    events: [['Machine cleaning & garlands', '08:00', '09:30', 'For the team and their children. Cotton waste, brass polish and marigolds are ready.'], ['Puja & pushpanjali', '10:00', '11:30', 'Every tool in the shop gets a tilak, from the big press to the smallest file.'], ['Lunch for everyone', '12:30', '14:30', 'Khichuri, mixed labra, papad, tomato chutney and hot jilipi.'], ['Kites on the roof', '15:00', '17:30', 'Bring your latai. The stairs are beside the store room.']],
    venue: ['Dutta Engineering Works (demo)', 'Belilious Road, Howrah, West Bengal', 'Blue gate opposite the tea stall (demo)'],
    info: [['info', 'No work today', 'All machines stay off. Please do not start one for a photo.'], ['parking', 'Parking', 'In the loading yard. No lorries that day.'], ['gift', 'Children', 'Closed shoes on the shop floor, please.'], ['food', 'Food', 'Vegetarian lunch, cooked in our own yard.']],
    rsvp: 'Tell us how many are coming, so the cook can plan.', deadline: '2027-09-14', closing: ['Come, the kites are ready', 'May your tools stay sharp and your hands stay safe all year.', 'Everyone at Dutta Engineering']
  }
});
export default config;
