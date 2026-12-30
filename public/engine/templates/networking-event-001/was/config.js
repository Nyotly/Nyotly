// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Networking Event: six name badges on a white wall. Each badge the guest touches sends a coral thread to the next person; when
// all six are linked, a blank "Hello" badge drops into the middle, for the guest, and threads run out to everyone.
// Art: scripts/art/d_networking_event.py. No fixed date in the year; the demo uses Thursday, 10 June 2027.
export const config = design({
  id: 'networking-event-001', name: 'Six Threads', occasion: 'corporate', for: ['networking-event'], titleSuffix: 'Networking Event invitation',
  words: { name: 'Event name', sub: 'Line below (e.g. host or who it is for)', date: 'Event date', time: 'Doors open at' },
  card: { opens: 'Touch six badges, link the people', style: 'Modern', palette: 'light',
    summary: 'A networking event invitation: guests touch six name badges, a coral thread links person to person, and a blank Hello badge drops in for them.',
    features: ['Link-the-badges opening', 'Original badge and thread artwork', 'Plan of the evening', 'Countdown to the event', 'Notes on badges, food and parking', 'Venue with Google Maps', 'Guest list by RSVP', 'Cheerful music'] },
  fonts: ['Bricolage Grotesque:opsz,wght@12..96,600;12..96,700', 'DM Sans:wght@400;600;700'],
  palette: { white: '#FFFFFF', ink: '#171A21', coral: '#FF5F4C', blush: '#FFE8E3', fog: '#EEF0F3' },
  look: { foot: 'scene', cover: 'poster', cards: 'ticket', count: 'round', info: 'chips', head: 'center' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 430, 380], ar: 1 } },
  opening: { act: 'each', eachWait: 700, kicker: 'Who will you meet?', sayKick: 'You are invited to', prompt: 'Touch each badge to link', label: 'Invitation: Networking Event',
    steps: [[100, 'you'], [450, 'web']], nameAt: 1200, leaveAt: 4700 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'First hello in', events: 'How the evening runs', venue: 'Find the room', info: 'Good to know', rsvp: 'Put me on the list', closing: 'Your badge is waiting' },
  demo: {
    cover: { partnerA: 'Six New Hellos', subtitle: 'An evening for small business owners', heading: 'Networking evening', message: 'Come alone and leave with six people you can call. Short chats, long tables, good filter coffee.', date: '2027-06-10', time: '18:00', city: 'Kochi, Kerala' },
    invite: { greeting: 'Hello', hosts: 'Backwater Business Circle (demo)', request: 'invites you to', message: 'We seat you with people from other trades: a printer, a baker, a software team, a boat builder. Nobody has to give a speech.' },
    events: [['Badges and coffee', '18:00', '18:30', 'Write your name and one thing you can help with.'], ['Six short tables', '18:30', '19:45', 'Ten minutes at each table, with a bell in between.'], ['Open floor and dinner', '19:45', '21:30', 'Find the people you wanted more time with.']],
    venue: ['The Rope Works (demo)', 'Fort Kochi, Kochi, Kerala', 'Blue gate beside the ferry road (demo)'],
    info: [['essentials', 'Bring', 'Business cards, or a QR code on your phone.'], ['food', 'Food', 'Kerala snacks and dinner. Tell us what you do not eat.'], ['dress', 'Dress', 'Come as you go to work.'], ['parking', 'Parking', 'Park at the ferry ground, two minutes on foot.']],
    rsvp: 'Tell us your name and your trade, so that we can seat you well.', deadline: '2027-06-05', closing: ['Your badge is waiting', 'It is blank for now. Bring your name.', 'Annamma, Faisal and the Circle team']
  }
});
export default config;
