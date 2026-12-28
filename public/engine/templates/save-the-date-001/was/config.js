// The look this design had until 2026-12-28T02:59:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Save the date: a flat-colour travel poster of the Shimla hills. One touch brings a wooden rubber stamp down on the sun; it lifts
// away and the date is printed there. The printed date is live text: the "Date in figures" field (cover.subtitle), so it can be
// edited; it must be changed together with the calendar date. Kept short on purpose: no programme and no venue card yet.
// Demo date: Sunday 12 December 2027 (12.12.27; also in published 2027 wedding date lists). Art: scripts/art/d_save_the_date.py.
export const config = design({
  id: 'save-the-date-001', name: 'Hill Station Stamp', occasion: 'engagement', for: ['save-the-date'], titleSuffix: 'Save the date',
  words: { name: 'First name', sub: 'Date the stamp prints, like 12.12.27 (if you change the wedding date, change this too)', date: 'Wedding date (also change the stamp date above)', time: 'Start time (can change later)' },
  card: { opens: 'Stamp the date', style: 'Modern', palette: 'festive',
    summary: 'A save-the-date like a vintage travel poster: guests touch a wooden stamp, it prints your date on the sun while a little hill train goes by.',
    features: ['Rubber stamp opening', 'Original hill station poster artwork', 'Your date as the hero', 'Add to calendar', 'Countdown', 'Early travel notes', 'Quick yes, no or maybe'] },
  fonts: ['Josefin Sans:wght@400;600;700', 'Karla:wght@400;500;700'],
  palette: { cream: '#FBEFD6', brick: '#BF4A2D', teal: '#1F6A6B', pine: '#0F4347', apricot: '#F0B67A' },
  look: { foot: 'scene', cover: 'card', cards: 'ticket', count: 'strip', info: 'notes' },
  live: true, acts: { leave: [200, 260, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'One date to keep free', sayKick: 'Save the date for', prompt: 'Tap the stamp', label: 'Save the date',
    steps: [[260, 'press'], [620, 'ink']], nameAt: 1250, leaveAt: 4900, bits: { n: 16, cls: 'sdSnow' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Until we climb the hill', info: 'Plan ahead', rsvp: 'Can you keep it free?', closing: 'Invitation to follow' },
  demo: {
    cover: { partnerA: 'Ahana', partnerB: 'Rohan', subtitle: '12.12.27', heading: 'Save the date', message: 'We are getting married in the hills.', date: '2027-12-12', time: '16:00', city: 'Shimla, Himachal Pradesh' },
    info: [['transport', 'Trains', 'The Kalka to Shimla hill train fills early. Book as soon as dates open.'], ['stay', 'Rooms', 'We are holding rooms from 10 to 13 December.'], ['weather', 'Weather', 'Cold and clear, perhaps snow. Pack your best coat.']],
    rsvp: 'No promises yet. A yes, no or maybe helps us hold enough rooms.', deadline: '2027-08-31', closing: ['Invitation to follow', 'The full plan comes in September. For now, just circle the day.', 'Ahana & Rohan']
  }
});
export default config;
