// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Freshers' Party for a junior college or a new Class 11: a corridor of violet lockers. The guest pulls number 11 open; lime light
// falls out and a pile of vinyl stickers bursts over the corridor. No fixed date: new Class 11 batches usually settle in by August.
// Demo: Saturday 7 August 2027. Art: scripts/art/d_freshers_party.py.
export const config = design({
  id: 'freshers-party-001', name: 'Locker 11', occasion: 'education', for: ['freshers-party'], titleSuffix: 'Freshers’ Party invitation',
  words: { name: 'Party, school or college name', sub: 'Line below (e.g. your college)', date: 'Party date', time: 'Doors open at' },
  card: { opens: 'Pull the locker open', style: 'Playful', palette: 'festive',
    summary: 'A Freshers’ Party invitation: guests pull open a violet school locker, lime light falls out and a pile of stickers bursts across the corridor.',
    features: ['Pull-open locker', 'Fourteen original stickers', 'Programme with timings', 'Dress code and house rules', 'Countdown like a lock dial', 'Map and directions', 'Guest RSVP'] },
  fonts: ['Bungee', 'Sora:wght@400;500;600;700'],
  palette: { lime: '#C8F53A', violet: '#6D38EE', pink: '#FF4C9F', cyan: '#2FD8EC', orange: '#FF7F1F', ink: '#23094F' },
  look: { foot: 'scene', cover: 'card', cards: 'tag', count: 'strip', info: 'grid' },
  live: true, acts: { leave: [200, 500, 2.4], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 170, dir: 1 }, kicker: 'New here? Good.', sayKick: 'You are on the list for', prompt: 'Pull the locker open', label: 'Invitation: Freshers’ Party',
    steps: [[60, 'spill'], [500, 'boom']], nameAt: 1300, leaveAt: 4800 },
  music: { mood: 'festive' },
  titles: { countdown: 'The lock opens in', events: 'What is on', venue: 'Find the hall', info: 'House rules', rsvp: 'Are you in?' },
  demo: {
    cover: { partnerA: 'Freshers’ Party ’27', subtitle: 'Seaface Junior College', heading: 'For the new Class 11', message: 'You have survived the first weeks. Come and meet everyone properly.', date: '2027-08-07', time: '16:30', city: 'Mumbai, Maharashtra' },
    invite: { greeting: 'Hello, new people', hosts: 'Class 12, Seaface Junior College (demo)', request: 'invite you to an evening of music, food and new friends at', message: 'Science, Commerce, Arts: one hall, one playlist. You do not need to know anybody. By the end you will know at least ten of us.' },
    events: [['Stickers and hellos', '16:30', '17:15', 'Pick a sticker, find the person wearing the same one, get a free vada pav together.'], ['The open stage', '17:15', '18:30', 'Two bands, one stand-up set and five minutes for any fresher brave enough.', 'One thing in lime or violet'], ['Dance floor', '18:30', '20:00', 'Requests at the desk. Slow songs are banned.']],
    venue: ['Seaface Junior College (demo)', 'Dadar West, Mumbai, Maharashtra', 'Main hall, second gate (demo)'],
    info: [['info', 'College ID', 'Carry it. No card, no entry.'], ['kids', 'Zero ragging', 'Nobody has to do anything. Tell a teacher if it happens.'], ['food', 'Food', 'Vada pav, pani puri, cold coffee. All vegetarian.'], ['transport', 'Going home', 'We end at 8 PM. The station is five minutes away.']],
    rsvp: 'Say yes so we can cut a sticker for you.', deadline: '2027-08-04', closing: ['Your locker is waiting', 'Bring a friend from your new class, or come and find one here.', 'The Class 12 committee']
  }
});
export default config;
