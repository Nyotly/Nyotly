// The look this design had until 2026-12-30T09:44:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Custom occasion: a blank paper theatre that becomes whatever you need. The guest lifts out a paper sun, moon and star; hills rise,
// clouds slide in, stars come down on threads, and the name appears on the stage. All headings are neutral and editable.
// Art: scripts/art/d_custom_occasion.py. Demo date: Saturday 4 December 2027 (no festival).
export const config = design({
  id: 'custom-occasion-001', name: 'Sun, Moon and Star', occasion: 'personal', for: ['custom-occasion'], titleSuffix: 'Invitation',
  words: { name: 'Name of the event', sub: 'Line below the name', date: 'Date', time: 'Start time' },
  card: { opens: 'Lift the sun, moon and star', style: 'Modern', palette: 'light',
    summary: 'An invitation for any occasion: guests lift out a paper sun, moon and star, the little stage builds itself, and your event name appears.',
    features: ['Paper theatre opening', 'Suits any event, big or small', 'Every heading can be changed', 'Programme and countdown', 'Venue with Google Maps', 'Guest RSVP', 'Easy, elegant music'] },
  fonts: ['Fraunces:opsz,wght@9..144,500;9..144,600', 'Outfit:wght@400;500;600;700'],
  palette: { teal: '#146169', apricot: '#F6A873', orange: '#E9824A', cream: '#FFF4E6', mist: '#B4D9D5' },
  look: { foot: 'wide', cover: 'frame', cards: 'tag', count: 'round', info: 'grid' }, coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 370, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'The stage is yours', sayKick: 'You are invited to', prompt: 'Lift out the three shapes', label: 'Invitation',
    eachWait: 900, steps: [[50, 'lit']], nameAt: 700, leaveAt: 4300 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Counting the days', events: 'The plan', venue: 'Where to find us', info: 'Good to know', rsvp: 'Will you join us?' },
  demo: {
    cover: { partnerA: 'An Evening at Ours', subtitle: 'with Kavya and Daniel', heading: 'You are invited', message: 'Good food, good company and a few surprises. All we need now is you.', date: '2027-12-04', time: '18:00', city: 'Bengaluru, Karnataka' },
    invite: { blessing: '', greeting: 'Dear friends', hosts: 'Kavya & Daniel', request: 'would love your company at', message: 'Use this space to tell your guests what the day is about, who will be there and why it matters to you. A few honest lines are enough.' },
    events: [['Welcome', '18:00', '18:45', 'Come in, find a corner you like and meet everyone.'], ['The main moment', '18:45', '20:00', 'Please be seated by a quarter to seven.', 'Smart and comfortable'], ['Dinner together', '20:00', '22:00', 'Long tables, warm plates and time to talk.']],
    venue: ['The Courtyard House', 'Richmond Town, Bengaluru, Karnataka', 'Opposite the small park'],
    info: [['parking', 'Parking', 'Inside the gate, on the left.'], ['food', 'Food', 'Vegetarian and non-vegetarian. Tell us about allergies.'], ['kids', 'Children', 'Welcome, with a quiet room upstairs.'], ['accessible', 'Access', 'Step-free from the gate to the table.']],
    rsvp: 'Please reply so that we can keep a place for you.', deadline: '2027-11-27', closing: ['See you there', 'Thank you for making time for us.', 'Kavya & Daniel']
  }
});
export default config;
