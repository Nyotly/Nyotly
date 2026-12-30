// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Employee appreciation: a heart of thank-you notes on the office wall is missing five. The guest sticks each one up,
// the heart is complete, and the lights come on.
// The day falls in Ramzan 2027, so the food note offers an iftar table.
// Art: scripts/art/d_employee_appreciation.py. Demo date: Friday 5 March 2027 (the first Friday of March, kept by many offices as Employee Appreciation Day).
export const config = design({
  id: 'employee-appreciation-001', name: 'Wall of Thanks', occasion: 'corporate', for: ['employee-appreciation'], titleSuffix: 'Employee appreciation invitation',
  words: { name: 'Event or company name', sub: 'Line below (who it is for)', date: 'Event date', time: 'Start time' },
  card: { opens: 'Stick up five thank-you notes', style: 'Playful', palette: 'festive',
    summary: 'An employee appreciation invitation: guests stick up the last five thank-you notes, the heart on the wall is complete, and the lights come on for your team.',
    features: ['Thank-you notes opening', 'Programme on sticky notes', 'Countdown to the day', 'Venue with Google Maps', 'Team RSVP with family count', 'Cheerful music'] },
  fonts: ['Grandstander:wght@600;700;800', 'Nunito Sans:wght@400;600;700'],
  palette: { sunshine: '#FFD34D', teal: '#0B5B5E', white: '#FFFFFF', orange: '#F47E40', mint: '#C9F0E4' },
  look: { foot: 'scene', cover: 'poster', cards: 'tag', count: 'round', info: 'notes' },
  live: true, acts: { leave: [200, 400, 2.6], rsvp: { cam: [200, 400, 400], ar: 1 } },
  opening: { act: 'each', eachWait: 900, kicker: 'Five notes are still on the desk', sayKick: 'This one is for you', prompt: 'Tap to stick up each note', label: 'Invitation to an employee appreciation event',
    steps: [[50, 'full'], [450, 'glow']], nameAt: 1300 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Until we say it aloud', events: 'An easy afternoon', venue: 'Same place, better food', info: 'Small things', rsvp: 'Will you be there?' },
  demo: {
    cover: { partnerA: 'Thank You, Team', subtitle: 'An afternoon for all 84 of us', heading: 'Employee appreciation day', message: 'For the late dispatches, the kind phone calls and the person who always refills the printer.', date: '2027-03-05', time: '15:30', city: 'Indore, Madhya Pradesh' },
    invite: { blessing: '', greeting: 'Dear colleagues', hosts: 'Paper Lantern Logistics (demo)', request: 'invites you to stop work early and be thanked properly', message: 'We asked everyone to write one note about someone who helped them this year. Come and read yours.' },
    events: [['Read the wall', '15:30', '16:15', 'Find the notes with your name on them. Take them home.'], ['Thank-yous, out loud', '16:15', '17:00', 'Short stories from each team, told by the people who were helped.'], ['Chaat and music', '17:00', '19:00', 'Live chaat counters, filter coffee and our own office band.', 'Anything comfortable']],
    venue: ['The Terrace, Head Office (demo)', 'Vijay Nagar, Indore, Madhya Pradesh', 'Lift to the sixth floor (demo)'],
    info: [['kids', 'Family', 'Bring up to two people from home.'], ['clock', 'Work', 'All shifts end at three that day.'], ['food', 'Food', 'Vegetarian, a Jain counter and an iftar table at sunset.'], ['transport', 'Going home', 'Office cabs leave at 7:15.']],
    rsvp: 'Tell us who is coming with you so that there is enough chaat.', deadline: '2027-03-01', closing: ['You did this', 'It was a good year because of how you treated each other. See you on the terrace.', 'Devika Malviya and the people team']
  }
});
export default config;
