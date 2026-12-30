// The look this design had until 2026-12-30T05:23:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Training workshop: the guest pulls a green marker across a whiteboard; it draws a line through three steps (ask, sketch,
// test) and ends in a tick, then sticky notes land around it. Company, trainers and venue are invented.
// Art: scripts/art/d_workshop.py. Demo date: Saturday 8 May 2027.
export const config = design({
  id: 'workshop-001', name: 'Whiteboard', occasion: 'corporate', for: ['workshop'], titleSuffix: 'Training workshop invitation',
  words: { name: 'Workshop or company name', sub: 'What people will learn', date: 'Workshop date', time: 'Start time' },
  card: { opens: 'Pull the marker across', style: 'Modern', palette: 'light',
    summary: 'A training workshop invitation: guests pull a marker across a whiteboard, it draws a three-step plan, sticky notes land, and the day plan follows.',
    features: ['Drawing marker opening', 'Hour by hour day plan', 'What to bring notes', 'Countdown to the first session', 'Venue with Google Maps', 'Seat booking by RSVP'] },
  fonts: ['Bricolage Grotesque:wght@500;700;800', 'Atkinson Hyperlegible:wght@400;700'],
  palette: { board: '#FFFFFF', green: '#0C7A4C', mint: '#C7EBD5', note: '#FBE58A', graphite: '#2A3134' },
  look: { foot: 'scene', cover: 'poster', cards: 'tag', count: 'tiles', info: 'notes', head: 'left' },
  live: true, acts: { leave: [200, 410, 2.4], rsvp: { cam: [200, 420, 390], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 235, dir: 1 }, kicker: 'A hands-on workshop', sayKick: 'Save your seat for', prompt: 'Pull the marker right', label: 'Invitation: training workshop',
    steps: [[100, 'drawn'], [350, 'notes']], nameAt: 1300 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Markers out in', events: 'Plan for the day', venue: 'Where we meet', info: 'Before you come', rsvp: 'Book your seat', closing: 'Bring a real problem' },
  demo: {
    cover: { partnerA: 'Clear by Design', subtitle: 'A one-day workshop on explaining ideas simply', heading: 'Training workshop', message: 'Bring one idea you find hard to explain. Leave with a drawing that does it for you.', date: '2027-05-08', time: '09:30', city: 'Pune, Maharashtra' },
    invite: { greeting: 'Hello team leads', hosts: 'Tarang Learning Studio (demo)', request: 'invites you to a small, practical workshop', message: 'There are twenty-four seats and very few slides. You will work in groups of four, on paper and at the board. No drawing skill is needed.' },
    events: [['Ask: find the real question', '09:30', '11:00', 'Mrunal Kelkar helps each group turn a long brief into one clear question.'], ['Sketch: draw three versions', '11:20', '13:00', 'Quick drawings on paper. The first one is allowed to be bad.'], ['Test: explain it to a stranger', '14:00', '15:45', 'Joel D’Mello leads. Another group reads your drawing back to you.'], ['Your plan for Monday', '16:00', '16:45', 'Write down one change for your own team, then tea.']],
    venue: ['Tarang Studio, Floor 2 (demo)', 'Baner Road, Baner, Pune, Maharashtra', 'Above the stationery shop (demo)'],
    info: [['essentials', 'Bring', 'One real brief from work. We supply paper and markers.'], ['dress', 'Wear', 'Something comfortable. We stand up a lot.'], ['food', 'Lunch & tea', 'Vegetarian lunch. Tell us about any allergy.'], ['accessible', 'Access', 'There is a lift, and seats for those who need them.']],
    rsvp: 'Please tell us your name and how many seats you need.', deadline: '2027-04-30', closing: ['Bring a real problem', 'We will email the photographs of every board to you on Monday.', 'Mrunal, Joel and the Tarang team']
  }
});
export default config;
