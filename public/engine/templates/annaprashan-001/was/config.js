// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Annaprashan as a Bengali mukhe bhaat. The red oxide floor of an old Bengal house: the guest touches the four things of the tray
// game (book, pen, soil, silver coin) and a white alpona blooms under each; then the silver spoon lifts the first payesh.
// Art: scripts/art/d_annaprashan.py. No fixed calendar day: the demo uses Sunday 18 April 2027 (Baisakh, waxing moon,
// Uttara Phalguni star; a plain demo day, not a listed muhurat), when the baby is six months old. Families confirm the lagna with their purohit.
export const config = design({
  id: 'annaprashan-001', name: 'Lal Alpona', occasion: 'baby-shower', for: ['annaprashan'], titleSuffix: 'Annaprashan invitation',
  words: { name: 'Baby’s name', sub: 'Line below (e.g. mukhe bhaat, first rice)', date: 'Annaprashan date', time: 'Muhurat time' },
  card: { opens: 'Touch four things, alpona blooms', style: 'Traditional', palette: 'festive',
    summary: 'A Bengali annaprashan invitation: guests touch the book, pen, soil and coin, white alpona blooms on a red floor, and a silver spoon lifts the first payesh.',
    features: ['Tray-game opening', 'Original alpona, topor and silver artwork', 'Bengali heading', 'Muhurat and bhoj timings', 'Countdown', 'Venue with Google Maps', 'Guest RSVP', 'Background music'] },
  fonts: ['Atma:wght@400;500;600;700', 'Hind Siliguri:wght@400;600;700'],
  palette: { alta: '#B5121B', shola: '#FBFAF8', silver: '#C6CCD5', slate: '#4C525C', ink: '#2A1416' },
  look: { foot: 'wide', cover: 'frame', cards: 'list', count: 'line', info: 'list' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 600, 2.6], rsvp: { cam: [200, 560, 400], ar: 1 } },
  opening: { act: 'each', eachWait: 1000, kickerHi: 'মুখে ভাত', kickerLang: 'bn', kicker: 'First rice, first choice', sayKick: 'Come and bless', prompt: 'Touch the four things', label: 'Invitation: Annaprashan',
    steps: [[60, 'grand'], [600, 'spoon']], nameAt: 1500 },
  blessingLang: 'bn',
  music: { mood: 'festive' },
  titles: { countdown: 'First payesh in', events: 'The day', venue: 'Our home', info: 'Good to know', rsvp: 'Will you eat with us?' },
  demo: {
    cover: { partnerA: 'Arko', subtitle: 'Annaprashan · mukhe bhaat', heading: 'His first rice', message: 'Six months old, two teeth, and very ready for payesh.', date: '2027-04-18', time: '10:15', city: 'Chandannagar, West Bengal' },
    invite: { blessing: 'শুভ অন্নপ্রাশন', greeting: 'Dear family and friends', hosts: 'Moumita & Sayantan Dutta (demo)', request: 'invite you to the annaprashan of their son', message: 'His mama will feed him the first spoon of payesh. Then we all wait to see what he picks from the tray.' },
    events: [['Puja and first payesh', '10:15', '11:15', 'Arko wears his little topor. Mama feeds him first, then the grandparents.', 'Saree, dhuti or panjabi'], ['The tray game', '11:30', '12:00', 'Book, pen, soil or silver coin: guess what he will reach for. Mama stays beside him.'], ['Dupurer bhoj', '12:30', '15:00', 'Luchi, shukto, bhetki paturi, kosha mangsho, chutney and mishti doi. A full vegetarian meal too.']],
    venue: ['Dutta Bari (demo)', 'Bagbazar, Chandannagar, West Bengal', 'Near the riverside Strand (demo)'],
    info: [['gift', 'Blessings', 'Dhan and durba are kept ready for the elders to bless him.'], ['camera', 'Photos', 'Please keep the flash off while he eats.'], ['transport', 'By train', 'Chandannagar station is ten minutes away by toto.'], ['kids', 'Little guests', 'A shaded play corner is open all day.']],
    rsvp: 'Tell us how many of you will join the bhoj.', deadline: '2027-04-12', closing: ['Come hungry', 'One small spoon for him, a full plate for you.', 'The Dutta family']
  }
});
export default config;
