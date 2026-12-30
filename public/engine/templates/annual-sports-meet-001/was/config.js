// The look this design had until 2026-12-30T09:44:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Annual Sports Meet: athletics for older students under floodlights. One tap and the torch lights the cauldron; the stadium lights
// up ring by ring. Our own torch and stadium, no Olympic symbols. Art: scripts/art/d_annual_sports_meet.py.
// A sports meet has no fixed day; demo dates: Friday 10 and Saturday 11 December 2027 (cool, dry evenings in Ahmedabad).
export const config = design({
  id: 'annual-sports-meet-001', name: 'Light the Cauldron', occasion: 'education', for: ['annual-sports-meet'], titleSuffix: 'Annual Sports Meet invitation',
  words: { name: 'Event or school name', sub: 'School name and classes', date: 'First day of the meet', time: 'Start time' },
  card: { opens: 'Light the cauldron', style: 'Modern', palette: 'dark',
    summary: 'A Sports Meet invitation for older students: one tap carries the torch to the cauldron, and a night stadium lights up ring by ring.',
    features: ['Torch and cauldron opening', 'Original night stadium artwork', 'Two-day order of events', 'Seating, parking and medical notes', 'Countdown', 'Ground location with Google Maps', 'RSVP for parents'] },
  fonts: ['Teko:wght@500;600', 'Archivo:wght@400;600;700'],
  palette: { ink: '#0E1430', night: '#26347A', flame: '#FF7A1A', track: '#C2480F', light: '#FFF1CF' },
  look: { foot: 'scene', cover: 'split', cards: 'ticket', count: 'big', info: 'list', head: 'left', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 500, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'The stadium is waiting', sayKick: 'Take your seats for the', prompt: 'Light the cauldron', label: 'Invitation: Annual Sports Meet',
    steps: [[60, 'reach'], [680, 'fire'], [1050, 'rings'], [1900, 'flood']], nameAt: 2300, leaveAt: 5500, bits: { n: 20, cls: 'smEmber' } },
  music: { mood: 'festive' },
  titles: { countdown: 'To the starting gun', events: 'Order of events', venue: 'The ground', info: 'For spectators', rsvp: 'Shall we hold your seats?' },
  demo: {
    cover: { partnerA: 'Annual Sports Meet 2027', subtitle: 'Sabar Ridge Senior School', heading: 'Athletics, Classes 8 to 12', message: 'Two evenings of track and field, 214 athletes, and one relay that nobody wants to miss.', date: '2027-12-10', time: '16:30', city: 'Ahmedabad, Gujarat' },
    invite: { blessing: '', greeting: 'Dear parents and alumni', hosts: 'Coach Imran Shaikh and the student sports council', request: 'invite you to the stands for the', message: 'Our athletes have trained since July, most mornings before class. They run faster when somebody they know is shouting.' },
    events: [['March past and torch', '16:30', '17:15', 'Four houses march in. Last year’s champion lights the cauldron.'], ['Sprints and jumps', '17:30', '20:00', '100 m, 200 m, hurdles, long jump and high jump: heats and finals.'], ['Middle distance and throws', '16:30', '18:45', '800 m, 1500 m, shot put and discus.', '', '2027-12-11'], ['4 × 400 m relay and medals', '19:00', '20:15', 'The house relay, then the medals and the trophy.', '', '2027-12-11']],
    venue: ['Sabar Ridge Athletics Ground', 'Bopal, Ahmedabad, Gujarat', 'Spectators enter by Gate 2'],
    info: [['clock', 'Seats', 'Stands open at 4 PM. The first two rows are for elders and anyone who cannot climb steps.'], ['weather', 'Cool after sunset', 'Bring a light jacket for the evening.'], ['medical', 'First aid', 'A doctor and an ambulance stay beside the finish line.'], ['parking', 'Parking', 'In the back field. The school lane is kept clear for buses.']],
    rsvp: 'Tell us how many seats you need and on which evening.', deadline: '2027-12-04', closing: ['On your marks', 'We will keep the lights on for you.', 'The Student Sports Council']
  }
});
export default config;
