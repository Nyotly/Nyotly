// The look this design had until 2026-12-25T21:59:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Corporate conference: the LED wall behind a keynote stage is a plain grid of dots. One touch and the dots gather into a globe,
// the hall lights come up on the audience and the conference name appears. The host company and speakers are invented.
// Art: scripts/art/d_conference.py. Demo date: Thursday 22 April 2027.
export const config = design({
  id: 'conference-001', name: 'Keynote', occasion: 'corporate', for: ['conference'], titleSuffix: 'Corporate conference invitation',
  words: { name: 'Event or company name', sub: 'Theme or line below the name', date: 'Conference date', time: 'Registration opens at' },
  card: { opens: 'Tap to light the stage', style: 'Modern', palette: 'dark',
    summary: 'A conference invitation: one tap turns the dots on a keynote wall into a globe, then delegates see the agenda, the venue and the reply form.',
    features: ['Dots-to-globe keynote opening', 'Agenda with session times', 'Countdown to registration', 'Speakers and hall details', 'Venue with Google Maps', 'Delegate RSVP with count'] },
  fonts: ['Schibsted Grotesk:wght@500;700;800', 'IBM Plex Sans:wght@400;600;700'],
  palette: { white: '#FFFFFF', electric: '#0B3BE8', navy: '#061234', mist: '#EDF2FD', cyan: '#5BE0FF' },
  coverWide: 'wide.svg',
  look: { foot: 'wide', cover: 'full', cards: 'list', count: 'line', info: 'list', head: 'left' },
  live: 'wide', acts: { leave: [200, 368, 3], rsvp: { cam: [200, 400, 360], ar: 1.1, card: true } },
  opening: { act: 'tap', kicker: 'Please take your seat', sayKick: 'You are invited to', prompt: 'Tap to light the stage', label: 'Invitation: corporate conference',
    steps: [[80, 'gather'], [1300, 'net'], [1700, 'lit']], nameAt: 2000 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Doors open in', events: 'Agenda', venue: 'Venue', info: 'For delegates', rsvp: 'Confirm your seat', closing: 'See you in the hall' },
  demo: {
    cover: { partnerA: 'Common Ground 2027', subtitle: 'One day on how teams build together', heading: 'Annual conference', message: 'Twelve speakers, two halls and enough time between sessions to talk to each other.', date: '2027-04-22', time: '09:00', city: 'Hyderabad, Telangana' },
    invite: { greeting: 'Dear colleague', hosts: 'Varnavi Systems (demo)', request: 'invites you to its annual conference for engineering and operations teams', message: 'This year’s theme is work that crosses departments. Come with one problem you would like to solve. You will meet people who have tried.' },
    events: [['Registration & coffee', '09:00', '09:45', 'Collect your badge at the desk in the main lobby.'], ['Opening keynote', '10:00', '10:50', 'Farhana Siddiqui on what makes a handover work. Hall A.'], ['Parallel sessions', '11:15', '13:00', 'Track 1, planning, in Hall A. Track 2, field work, in Hall B.'], ['Panel & close', '14:15', '16:30', 'Four team leads take questions from the floor, then tea.']],
    venue: ['Deccan Convention Hall (demo)', 'Gachibowli, Hyderabad, Telangana', 'Entrance from the service road (demo)'],
    info: [['essentials', 'Your badge', 'Bring a photo ID. The badge is needed for both halls.'], ['food', 'Lunch', 'A vegetarian and a non-vegetarian buffet at 13:00.'], ['parking', 'Parking', 'Basement levels 1 and 2, free for delegates.'], ['accessible', 'Access', 'Both halls are step-free, with reserved front seats.']],
    rsvp: 'Tell us how many are coming from your team, so every seat has a badge.', deadline: '2027-04-12', closing: ['See you in the hall', 'The final agenda will stay on this page. If a session moves, you will find the new time here.', 'The Common Ground team']
  }
});
export default config;
