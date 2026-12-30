// The look this design had until 2026-12-30T07:47:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Trade show: an empty isometric hall with five marked plots. Each touch makes a booth pop up (technology, plants, cloth,
// machines, food); then the flags go up and visitors walk in. Booths carry no names, so any company can use the design.
// Art: scripts/art/d_trade_show.py. Demo dates: Thursday 9 to Saturday 11 September 2027 (any dates work).
export const config = design({
  id: 'trade-show-001', name: 'Five Stalls', occasion: 'corporate', for: ['trade-show'], titleSuffix: 'Trade show invitation',
  words: { name: 'Trade show or company name', sub: 'Industry or stall number', date: 'First day', time: 'Hall opens at' },
  card: { opens: 'Build five stalls with taps', style: 'Modern', palette: 'festive',
    summary: 'A trade show invitation: guests touch five empty plots in the hall, a stall pops up on each one, the flags go up and visitors walk in.',
    features: ['Pop-up stalls opening', 'Day-by-day plan', 'Countdown to the hall opening', 'Venue with Google Maps', 'Visitor registration', 'Travel and parking notes', 'Cheerful music'] },
  fonts: ['Saira Condensed:wght@600;700;800', 'Saira:wght@400;600;700'],
  palette: { blue: '#1546D2', yellow: '#FFC91F', orange: '#FF6B3D', white: '#FFFFFF', ink: '#0A1C52' },
  look: { foot: 'scene', cover: 'split', cards: 'ticket', count: 'tiles', info: 'grid', head: 'badge', side: 'right' },
  live: true, acts: { leave: [200, 470, 2.4], rsvp: { cam: [200, 480, 400], ar: 1 } },
  opening: { act: 'each', eachWait: 650, kicker: 'The hall is empty', sayKick: 'Visit us at', prompt: 'Tap each plot to build', label: 'Invitation to a trade show',
    steps: [[50, 'open'], [350, 'crowd']], nameAt: 1300 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Hall opens in', events: 'What is on in the hall', venue: 'Getting to the hall', info: 'Plan your visit', rsvp: 'Register to visit' },
  demo: {
    cover: { partnerA: 'Made Nearby Expo', subtitle: '140 small manufacturers under one roof', heading: 'Trade show 2027', message: 'Meet the people who make the parts, the cloth, the jars and the machines you buy.', date: '2027-09-09', time: '10:00', city: 'Coimbatore, Tamil Nadu' },
    invite: { blessing: '', greeting: 'Dear buyer', hosts: 'Kongu Small Makers’ Forum (demo)', request: 'invites you to three days of samples, prices and plain talk', message: 'Entry is free for registered trade visitors. Find us at stall C 12, near the coffee counter.' },
    events: [['Buyers’ morning', '10:00', '13:00', 'Quiet hours for registered buyers, with samples ready at every stall.'], ['Live machine floor', '11:00', '17:00', 'See the looms, the packing line and the small robot arm at work.', '', '2027-09-10'], ['Open day', '10:00', '16:00', 'Students and first-time makers are welcome. The forum helps you find a mentor.', '', '2027-09-11']],
    venue: ['Hall B, Trade Grounds (demo)', 'Avinashi Road, Coimbatore, Tamil Nadu', 'Gate 3, beside the bus bay (demo)'],
    info: [['essentials', 'Entry pass', 'Show your reply on your phone at Gate 3.'], ['transport', 'Shuttle', 'Every 20 minutes from the railway station.'], ['parking', 'Parking', 'Free in lot P2 for visitors.'], ['food', 'Food court', 'Meals, tiffin and good filter coffee.']],
    rsvp: 'Tell us how many are coming from your company. Your pass will be ready at the gate.', deadline: '2027-09-06', closing: ['See you at the stall', 'Bring your questions and a big bag for the samples.', 'Kongu Small Makers’ Forum']
  }
});
export default config;
