// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Bhai Dooj: one touch and the sister's finger puts the roli tilak on her brother's forehead. Rice grains stay on it, the diya is lit and
// the aarti thali goes round once. Art: scripts/art/d_bhai_dooj.py.
// Bhai Dooj 2027: Sunday 31 October (Kartik Shukla Dwitiya; Drik Panchang, New Delhi: tilak time 1:11 to 3:24 PM).
export const config = design({
  id: 'bhai-dooj-001', name: 'Tilak', occasion: 'festivals', for: ['bhai-dooj'], titleSuffix: 'Bhai Dooj invitation',
  words: { name: 'Sister’s name (or family name)', sub: 'Line below (e.g. invites her brothers for tilak and lunch)', date: 'Bhai Dooj date', time: 'Tilak time' },
  card: { opens: 'Put the tilak', style: 'Traditional', palette: 'festive',
    summary: 'One touch, and a sister’s finger puts the roli tilak on her brother’s forehead. The rice, the diya and one round of aarti follow.',
    features: ['Tilak and aarti opening', 'Original thali and aipan art', 'Tilak and lunch timings', 'Countdown to the tilak', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Arima:wght@500;600;700', 'Karla:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { rose: '#EE8FA6', haldi: '#F7B92C', geru: '#A63A24', roli: '#CF1230', rice: '#FFFBEA' },
  look: { foot: 'scene', cover: 'split', cards: 'plain', count: 'strip', info: 'chips' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'tap', kickerHi: 'शुभ भाई दूज', kicker: 'A tilak, and a full plate', sayKick: 'Bhai Dooj with', prompt: 'Touch to put the tilak', label: 'Invitation: Bhai Dooj tilak and lunch',
    steps: [[30, 'touch'], [900, 'tilak'], [1250, 'rice'], [1600, 'aarti']], nameAt: 2300, leaveAt: 6000, bits: { n: 24, cls: 'bd-gr' } },
  music: { mood: 'festive' },
  titles: { countdown: 'Until the tilak', events: 'What we will do', venue: 'Didi’s home', info: 'Before you come', rsvp: 'Are you coming, bhai?', closing: 'Come hungry' },
  demo: {
    cover: { partnerA: 'Vandana Didi', subtitle: 'invites her brothers for tilak and lunch', heading: 'Bhai Dooj at Didi’s home', message: 'Three brothers, one thali, and everything you used to steal from my plate.', date: '2027-10-31', time: '13:15', city: 'Prayagraj, Uttar Pradesh' },
    invite: { blessing: 'भाई दूज की हार्दिक शुभकामनाएँ', greeting: 'Dear Manish, Rohit and Chhotu', hosts: 'Vandana & Alok Srivastava (demo)', request: 'invite you, with bhabhi and the children, for Bhai Dooj', message: 'I will not eat until the tilak is done, so please do not be late. Cousins and rakhi brothers are just as welcome.' },
    events: [['Tilak & aarti', '13:15', '14:15', 'Roli, rice, a dry coconut and a paan for each brother. Eldest first.', 'Kurta, if you can'], ['Lunch by Didi', '14:15', '16:00', 'Kachori, kaddu, matar paneer, boondi raita and kheer.'], ['Chai & old albums', '16:30', '18:00', 'Bring one photo from school days.']],
    venue: ['Srivastava home (demo)', 'Civil Lines, Prayagraj, Uttar Pradesh', 'Behind the old church (demo)'],
    info: [['gift', 'Gifts', 'Your time is enough. Something small for the children, if you must.'], ['transport', 'Trains', 'The city is full after Diwali. Book the return ticket early.'], ['food', 'Food', 'Vegetarian, home cooked. Less sugar for those who need it.'], ['info', 'If you are far away', 'Join by video at 1:15 PM and keep your own roli ready.']],
    rsvp: 'Tell me how many of you are coming, so I can plan the kachoris.', deadline: '2027-10-27', closing: ['Come hungry', 'May you all stay well, and may you always find time to come home.', 'Vandana Didi']
  }
});
export default config;
