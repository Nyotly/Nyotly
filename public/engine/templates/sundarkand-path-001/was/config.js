// The look this design had until 2026-12-30T02:12:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Sundarkand Path: the fifth kand of the Ramcharitmanas opens with Hanuman ji's leap over the ocean to Lanka. The guest pulls
// upward and a gada with a saffron pennant crosses from Bharat's shore, past golden Mainak hill, to the gate of the golden city.
// The ring in the divider is the mudrika "with Ram's name on it" that he carries to Sita ji.
// Art: scripts/art/d_sundarkand_path.py. No fixed date: read on Tuesdays and Saturdays. Saturday, 20 February 2027.
export const config = design({
  id: 'sundarkand-path-001', name: 'The Great Leap', occasion: 'puja', for: ['sundarkand-path'], titleSuffix: 'Sundarkand Path invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. Sundarkand Path at home)', date: 'Date of the path', time: 'Path begins at' },
  card: { opens: 'Pull up to cross the ocean', style: 'Traditional', palette: 'festive',
    summary: 'A Sundarkand Path invitation: guests pull upward and Hanuman ji’s gada leaps from Bharat’s shore, over the ocean, to the gate of golden Lanka.',
    features: ['Ocean leap that follows the finger', 'Original golden Lanka and Mainak hill', 'Path, Chalisa and aarti timings', 'Countdown to the path', 'Venue with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Rozha One', 'Mukta:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { sky: '#EAF6F5', ocean: '#0B5478', wave: '#3FA6AE', saffron: '#F2701E', gold: '#F0B23A' },
  look: { foot: 'scene', cover: 'full', cards: 'path', count: 'line', info: 'list', head: 'left' },
  live: true, acts: { leave: [250, 300, 2.6], rsvp: { cam: [215, 350, 340], ar: 1.05 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 230, dir: -1 }, kickerHi: '॥ जय श्री राम ॥', kicker: 'Sundarkand Path', sayKick: 'Read the Sundarkand with', prompt: 'Pull up to take the leap', label: 'Invitation: Sundarkand Path',
    steps: [[60, 'land'], [450, 'gold']], nameAt: 1300, bits: { n: 24, cls: 'sk-rain' } },
  music: { mood: 'devotional' },
  titles: { countdown: 'The path begins in', events: 'Our evening of path', venue: 'Where we will read', info: 'Good to know', rsvp: 'Will you read with us?' },
  demo: {
    cover: { partnerA: 'The Tiwari Family', subtitle: 'invites you to a Sundarkand Path', heading: 'Jai Shri Ram', message: 'We are reading the Sundarkand together at home. Come and add your voice.', date: '2027-02-20', time: '17:00', city: 'Jabalpur, Madhya Pradesh' },
    invite: { blessing: '॥ श्री रामचन्द्राय नमः ॥', greeting: 'Dear family, friends and neighbours', hosts: 'Rekha & Mahesh Tiwari (demo)', request: 'invite you to a sangeetmay Sundarkand Path', message: 'Our daughter begins her new job this month. We want to start it with Hanuman ji’s courage and your blessings.' },
    events: [['Puja & sankalp', '17:00', '17:30', 'We offer sindoor, flowers and a lamp, and take the sankalp.', 'Traditional, easy to sit in'], ['Sundarkand Path', '17:30', '20:00', 'All the dohas and chaupais, sung with dholak and harmonium.'], ['Hanuman Chalisa & aarti', '20:00', '20:30', 'Everyone stands for the aarti.'], ['Prasad & dinner', '20:30', '22:00', 'Boondi laddoo, then a simple meal together.']],
    venue: ['Tiwari home (demo)', 'Napier Town, Jabalpur, Madhya Pradesh', 'Opposite the children’s park (demo)'],
    info: [['info', 'Books', 'A Sundarkand gutka is kept ready for every guest.'], ['etiquette', 'Joining late', 'Come in quietly and follow the doha being sung.'], ['food', 'Food', 'Satvik, without onion or garlic.'], ['parking', 'Parking', 'Along the park wall. Someone will guide you.']],
    rsvp: 'Tell us how many gutkas to keep for you.', deadline: '2027-02-17', closing: ['Jai Shri Ram', 'May every hard crossing in your life become a leap.', 'The Tiwaris']
  }
});
export default config;
