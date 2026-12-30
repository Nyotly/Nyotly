// The look this design had until 2026-12-30T06:22:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Memorial gathering: before dawn, one white flower and an unlit candle rest on still water. The guest holds a finger on the
// picture, the candle takes the flame, the light comes up slowly, and the name appears under "In loving memory of".
// No religious sign, no countdown, no confetti; families add their own prayer in the text. Art: scripts/art/d_memorial_gathering.py.
// Demo date: Sunday 11 July 2027 (no festival).
export const config = design({
  id: 'memorial-gathering-001', name: 'Still Water', occasion: 'personal', for: ['memorial-gathering'], titleSuffix: 'Memorial gathering',
  words: { name: 'Name of the person remembered', sub: 'Line below (e.g. years, or who they were to us)', date: 'Gathering date', time: 'Start time' },
  card: { opens: 'Hold to light the candle', style: 'Minimal', palette: 'pastel',
    summary: 'A quiet memorial or prayer meeting notice: guests light one candle beside a white flower on still water, and the name appears in the first light.',
    features: ['Candle-lighting opening', 'Calm, non-religious artwork', 'Prayer and remembrance timings', 'No countdown unless you add it', 'Venue with Google Maps', 'Simple attendance reply', 'Gentle music, or silence'] },
  fonts: ['Gilda Display', 'Mulish:wght@400;500;600;700'],
  palette: { mist: '#EDF1F4', white: '#FFFFFF', water: '#8FA6B4', slate: '#34495A', candle: '#FFE3AE' },
  look: { foot: 'wide', cover: 'full', cards: 'list', count: 'line', info: 'list' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [160, 560, 2], rsvp: { cam: [200, 520, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 1900, kicker: 'With love and remembrance', sayKick: 'In loving memory of', prompt: 'Hold to light the candle', label: 'Memorial gathering notice',
    steps: [[100, 'lit'], [500, 'calm']], nameAt: 1300, leaveAt: 5000 },
  music: { mood: 'elegant', volume: .2, fadeInMs: 5000 },
  titles: { events: 'The morning', venue: 'Where we will gather', info: 'For those attending', family: 'The family', rsvp: 'If you are able to come', contacts: 'To reach the family' },
  demo: {
    cover: { partnerA: 'Nirupama Chakladar', subtitle: '1946 to 2027', heading: 'In loving memory', message: 'Please join us for a prayer meeting and a quiet hour of remembrance.', date: '2027-07-11', time: '10:30', city: 'Kolkata, West Bengal' },
    invite: { blessing: '', greeting: 'Dear family and friends', hosts: 'Rohini, Partha and family (demo)', request: 'invite you to a gathering in memory of our mother', message: 'She taught mathematics for thirty-four years, kept a balcony full of jasmine, and never let anyone leave without tea. We would be grateful for your company.' },
    events: [['Silence and prayers', '10:30', '11:00', 'We begin with two minutes of silence. Each of us may pray in our own way.'], ['Songs and memories', '11:00', '12:00', 'Her favourite songs, sung by her students. Anyone who wishes to may say a few words.'], ['Tea and a simple lunch', '12:00', '13:30', 'Please stay and sit with the family. The food is vegetarian.']],
    venue: ['Lakeside Community Hall (demo)', 'Southern Avenue, Kolkata, West Bengal', 'Ground floor, beside the library (demo)'],
    info: [['dress', 'Clothing', 'White or any quiet colour.'], ['gift', 'Flowers', 'A single flower is enough. We will float them together in a bowl of water.'], ['accessible', 'Seating', 'Chairs for everyone, and a ramp at the side entrance.'], ['contact', 'If you cannot come', 'Please write a memory in your reply. We will read every one.']],
    rsvp: 'A short reply helps us arrange seating. Your thoughts are enough if you cannot travel.', deadline: '2027-07-08', closing: ['Thank you', 'Your kindness has meant a great deal to us in these weeks.', 'Rohini, Partha and family']
  }
});
config.demo.countdown.show = false;   // a memorial is not counted down to; the section can still be switched on in the editor
export default config;
