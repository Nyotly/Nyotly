// The look this design had until 2026-12-30T06:22:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Company anniversary: the guest pulls a woven timeline from right to left past five milestones (first shed, first van, first machines,
// factory, campus). At each one a slice of a tree grows a ring; at the end it puts out leaves. No year is drawn into the art, so the
// design serves any anniversary. Art: scripts/art/d_company_anniversary.py. Company and people are invented. Demo date: Saturday 10 July 2027.
export const config = design({
  id: 'company-anniversary-001', name: 'Growth Rings', occasion: 'corporate', for: ['company-anniversary'], titleSuffix: 'Company anniversary invitation',
  words: { name: 'Company name', sub: 'Line below (e.g. 25 years)', date: 'Celebration date', time: 'Guests arrive from' },
  card: { opens: 'Pull the timeline, grow the tree', style: 'Modern', palette: 'dark',
    summary: 'A company anniversary invitation: guests pull a timeline from the first shed to the campus while a tree grows a ring for each milestone.',
    features: ['Pull-the-timeline opening', 'Original tree-ring artwork', 'Evening programme', 'Countdown to the celebration', 'Venue with Google Maps', 'RSVP with family count'] },
  fonts: ['DM Serif Display', 'Figtree:wght@400;600;700'],
  palette: { sage: '#E9EEE6', forest: '#1F4D3A', deep: '#0F2C21', bronze: '#A8692B', linen: '#F1EBDD' },
  look: { foot: 'scene', cover: 'card', cards: 'path', count: 'round', info: 'chips' },
  live: true, acts: { leave: [200, 370, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 250, dir: -1 }, kicker: 'Our story so far', sayKick: 'Celebrate with', prompt: 'Pull the timeline left', label: 'Invitation: company anniversary',
    steps: [[60, 'grown'], [500, 'leaf']], nameAt: 1300, bits: { n: 12, cls: 'lvs' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'We celebrate in', events: 'The evening', venue: 'Where we meet', info: 'Good to know', rsvp: 'Will you be with us?', closing: 'Thank you for growing with us' },
  demo: {
    cover: { partnerA: 'Shilavan Engineering', subtitle: 'Twenty-five years, one ring at a time', heading: '25th anniversary', message: 'We began in a rented shed with two lathes. Please join us to thank the people who made the rest possible.', date: '2027-07-10', time: '17:30', city: 'Coimbatore, Tamil Nadu' },
    invite: { greeting: 'Dear friends and colleagues', hosts: 'Meenakshi & R. Karthikeyan, founders (demo)', request: 'invite you and your family to our silver jubilee evening', message: 'Everyone who has worked here, supplied us or bought from us has a ring in this tree. We would like to say thank you in person.' },
    events: [['Factory walk', '17:30', '18:30', 'See the first lathe, the new line and the wall of old photographs.'], ['Thanks & long-service awards', '18:45', '19:45', 'We honour colleagues who have been here twenty years or more.'], ['Dinner by the lawn', '20:00', '22:00', 'Under a rain-proof roof: Kongu Nadu dishes, filter coffee and a live veena recital.']],
    venue: ['Shilavan campus (demo)', 'Peelamedu, Coimbatore, Tamil Nadu', 'Gate 1, beside the neem trees (demo)'],
    info: [['transport', 'Buses', 'From Gandhipuram at 16:45, back at 22:15.'], ['kids', 'Families', 'Children are welcome. Play area by the lawn.'], ['food', 'Dinner', 'Vegetarian and non-vegetarian counters.'], ['gift', 'Gifts', 'No gifts, please. Old photographs are welcome.']],
    rsvp: 'Tell us how many of your family will come, so we can plan the buses and dinner.', deadline: '2027-07-01', closing: ['Thank you for growing with us', 'There is a sapling for every family to take home and plant.', 'The Shilavan family']
  }
});
export default config;
