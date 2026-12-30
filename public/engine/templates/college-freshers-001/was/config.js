// The look this design had until 2026-12-30T07:18:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// College freshers' party: a new student's ID card on a lanyard. The guest swipes it through the campus gate; the red crosses go out,
// the lamps turn green, and the gate slides open on a tunnel of light and music bars. Hosted by the seniors, and clearly ragging-free
// (ragging is banned in Indian colleges under the UGC regulations of 2009).
// Art: scripts/art/d_college_freshers.py. No fixed date in the year; most are held in August or September. Demo: Saturday, 28 August 2027.
export const config = design({
  id: 'college-freshers-001', name: 'Swipe In', occasion: 'education', for: ['college-freshers'], titleSuffix: 'College Freshers’ Party invitation',
  words: { name: 'Party name', sub: 'Line below (e.g. your department and college)', date: 'Party date', time: 'Gates open at' },
  card: { opens: 'Swipe an ID card', style: 'Modern', palette: 'dark',
    summary: 'A college freshers’ party invitation: guests swipe a new ID card through the campus gate, red lamps turn green, and the gate slides open on lights and music bars.',
    features: ['Swipe-to-enter opening', 'Original ID card and light tunnel artwork', 'Set times', 'Entry and no-ragging rules', 'Countdown to gates open', 'Venue with Google Maps', 'Guest list by RSVP', 'Party music'] },
  fonts: ['Unbounded:wght@600;700;800', 'Chakra Petch:wght@400;500;600;700'],
  palette: { acid: '#C8FF00', black: '#0A0C0A', aqua: '#5BFFB0', white: '#F6F9F2', red: '#FF3B3B' },
  look: { foot: 'scene', cover: 'poster', cards: 'panel', count: 'tiles', info: 'list', head: 'left' },
  live: true, acts: { leave: [200, 420, 2.6], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 230, dir: 1 }, kicker: 'New here?', sayKick: 'Access granted', prompt: 'Swipe your card right', label: 'Invitation: college freshers’ party',
    steps: [[60, 'ok'], [420, 'gate'], [800, 'beat']], nameAt: 1300, leaveAt: 4900 },
  music: { mood: 'festive' },
  titles: { countdown: 'Gate opens in', events: 'Set times', venue: 'Drop pin', info: 'House rules', rsvp: 'Get on the list' },
  demo: {
    cover: { partnerA: 'First Swipe', subtitle: 'Freshers’ party, School of Design (demo)', heading: 'College freshers’ party', message: 'Your ID card finally works. Use it for something better than the library.', date: '2027-08-28', time: '18:00', city: 'Hyderabad, Telangana' },
    invite: { greeting: 'Hello, first years', hosts: 'The second years, School of Design, Musi University (demo)', request: 'are throwing you a party called', message: 'You have found the canteen, lost your timetable and learnt four new names. Come and learn the other hundred and twenty.' },
    events: [['Card swap', '18:00', '18:45', 'You get a stranger’s card at the gate. Find them, say hello, swap back.'], ['Open mic, first years only', '18:45', '20:00', 'Two minutes each, only if you want to. Sing, rap or tell us a bad joke.', 'Black, and one neon thing'], ['Lights off, sound on', '20:00', '22:00', 'Student DJs Ayaan and Srilekha, then biryani and double ka meetha.']],
    venue: ['Student Centre, Musi University (demo)', 'Gachibowli, Hyderabad, Telangana', 'Turnstile 3, opposite the workshop (demo)'],
    info: [['etiquette', 'Zero ragging', 'Nobody has to perform or prove anything. National helpline: 1800-180-5522.'], ['info', 'Entry', 'College ID only. No card yet? Bring your fee receipt.'], ['food', 'Food and drink', 'Veg and non-veg dinner. No alcohol, no smoking.'], ['transport', 'Going back', 'Hostel buses from 9:30 PM. The last one leaves at 10:30.']],
    rsvp: 'Put your name down so we can print your card for the swap.', deadline: '2027-08-24', closing: ['See you inside', 'Come alone if you like. You will not leave that way.', 'Second years, School of Design']
  }
});
export default config;
