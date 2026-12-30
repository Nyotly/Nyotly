// The look this design had until 2026-12-30T08:11:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Exhibition (company, design or product exhibition): black and white striped partitions stand in front of a dark hall.
// The guest pulls them aside and the lights fall on everyday objects in glass cubes: a tiffin carrier, a brass lota,
// a cane moodha, a tea kettle and a woven hand fan.
// Art: scripts/art/d_exhibition.py. Demo date: Saturday 16 October 2027 (any date works).
export const config = design({
  id: 'exhibition-001', name: 'Behind the Lines', occasion: 'corporate', for: ['exhibition'], titleSuffix: 'Exhibition invitation',
  words: { name: 'Exhibition title or company name', sub: 'What is on show', date: 'Opening date', time: 'Doors open at' },
  card: { opens: 'Slide the partitions apart', style: 'Minimal', palette: 'dark',
    summary: 'An exhibition invitation: guests pull striped partitions aside, spotlights come on over five glass display cubes, and the title of your exhibition appears.',
    features: ['Sliding partitions opening', 'Original museum-style artwork', 'Opening-day programme', 'Countdown to the preview', 'Venue with Google Maps', 'Visitor RSVP', 'Quiet background music'] },
  fonts: ['Syne:wght@600;700;800', 'Work Sans:wght@400;600;700'],
  palette: { black: '#121212', white: '#F6F6F4', orange: '#FF7A2E', graphite: '#262524' },
  look: { foot: 'scene', cover: 'poster', cards: 'panel', count: 'big', info: 'list', head: 'left' },
  live: true, acts: { leave: [200, 500, 2.4], rsvp: { cam: [200, 500, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 210, dir: 1 }, kicker: 'Something useful is behind', sayKick: 'You are invited to see', prompt: 'Slide the partitions right', label: 'Invitation to an exhibition',
    steps: [[150, 'lamps']], nameAt: 1100 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Until the doors open', events: 'Opening day', venue: 'The gallery', info: 'Visitor notes', rsvp: 'Reserve a visit' },
  demo: {
    cover: { partnerA: 'Made to Last', subtitle: 'Sixty useful things from Indian homes', heading: 'Exhibition', message: 'A tiffin carrier, a brass lota, a cane moodha. Objects so good that nobody thought to redesign them.', date: '2027-10-16', time: '11:00', city: 'New Delhi' },
    invite: { blessing: '', greeting: 'Dear guest', hosts: 'Open Shelf Design House (demo)', request: 'invites you to its first public exhibition', message: 'Each object has been lent by a family who still uses it. Their stories are on the labels.' },
    events: [['Preview walk', '11:00', '12:00', 'Curator Rukmini Bhargava opens the hall and walks the first group through.'], ['Meet the makers', '12:30', '14:00', 'A cane weaver, a brass worker and a steel presser, with their tools.'], ['Repair table', '15:00', '18:00', 'Bring one broken thing from home. We will try to mend it with you.']],
    venue: ['Shed No. 4 Gallery (demo)', 'Okhla Industrial Area, New Delhi', 'Black door, orange handle (demo)'],
    info: [['clock', 'Open daily', '11 am to 7 pm until 24 October. Closed on Mondays.'], ['camera', 'Photographs', 'Welcome, without flash.'], ['accessible', 'Access', 'Step-free entrance, wheelchairs at the desk.'], ['kids', 'Children', 'There is a table of things they may touch.']],
    rsvp: 'Opening day is by reservation. Tell us how many of you will come.', deadline: '2027-10-12', closing: ['Look closely', 'You probably have one of these at home. We hope you see it differently.', 'Open Shelf Design House']
  }
});
export default config;
