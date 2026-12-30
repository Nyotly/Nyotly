// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Gender reveal for India: a party AFTER the birth. Finding out or telling the sex of an unborn baby is illegal under the
// PCPNDT Act 1994, so every text says the baby is already here, and neither the picture nor the colours give the answer away.
// The guest lifts the lid; balloons in all colours float out and the question stays open until the party.
// Art: scripts/art/d_gender_reveal.py. Demo: Saturday 10 April 2027, a baby born in March.
export const config = design({
  id: 'gender-reveal-001', name: 'Peekaboo Box', occasion: 'baby-shower', for: ['gender-reveal'], titleSuffix: 'Baby is here: boy or girl? invitation',
  words: { name: 'Baby’s surname or parents’ names', sub: 'Line below (say that baby has arrived)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Lift the lid, balloons float out', style: 'Playful', palette: 'pastel',
    summary: 'A boy-or-girl party held after the baby is born: guests lift the lid of a two-colour box, balloons float out, and the answer waits for the party.',
    features: ['Lift-the-lid opening', 'Original balloon and box artwork', 'Wording for a party after the birth', 'Big countdown', 'Visiting notes for a newborn', 'Venue with Google Maps', 'Guest RSVP with a guess', 'Background music'] },
  fonts: ['Bagel Fat One', 'Figtree:wght@400;600;700'],
  palette: { sunshine: '#FFE88C', mint: '#BDEFD7', orange: '#F0762B', violet: '#7B5BB5', ink: '#17403D' },
  look: { foot: 'scene', cover: 'card', cards: 'tag', count: 'big', info: 'notes', head: 'badge' },
  live: true, acts: { leave: [200, 480, 2.2], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 190, dir: -1 }, kickerHi: 'Boy or girl?', kickerLang: 'en', kicker: 'Baby is here. Come and find out', sayKick: 'Come and meet', prompt: 'Lift the lid', label: 'Invitation: baby is here, boy or girl?',
    steps: [[80, 'out'], [700, 'pop']], nameAt: 1700, bits: { n: 26, cls: 'grconf' } },
  blessingLang: 'en',
  music: { mood: 'cheerful' },
  titles: { countdown: 'The big answer in', events: 'The plan', venue: 'Find us here', info: 'Please read', rsvp: 'What is your guess?' },
  demo: {
    cover: { partnerA: 'Baby Kulkarni', subtitle: 'is here, safe and well', heading: 'Boy or girl?', message: 'Only four of us know so far. Come for cake, make your guess, and be there when we tell.', date: '2027-04-10', time: '17:00', city: 'Pune, Maharashtra' },
    invite: { blessing: 'Born in March, revealed in April', greeting: 'Dear family and friends', hosts: 'Isha & Tejas Kulkarni (demo)', request: 'invite you to meet their newborn and hear the news in person', message: 'We kept the secret through every phone call. Please help us keep it until the lid comes off.' },
    events: [['Arrive and guess', '17:00', '17:30', 'Pin on a badge to show your guess: sunshine for a girl, mint for a boy.', 'Any happy colour'], ['The box opens', '17:30', '17:45', 'Both grandmothers lift the lid together. Phones ready.'], ['Cake and snacks', '17:45', '19:00', 'Eggless mango cake, vada pav, corn chaat and cold kokum.']],
    venue: ['Kulkarni home, garden side (demo)', 'Aundh, Pune, Maharashtra', 'Behind the public library (demo)'],
    info: [['info', 'After the birth only', 'Baby is already born. In India it is against the law to find out or share the sex before birth, so we waited.'], ['medical', 'Meeting a newborn', 'Please wash your hands. No kisses yet. If you have a cold, join by video call.'], ['camera', 'Photos', 'Take many, but please do not post baby’s face.'], ['gift', 'Gifts', 'A picture book in any language would be lovely.']],
    rsvp: 'Write your guess, boy or girl, in the message.', deadline: '2027-04-06', closing: ['Keep the secret with us', 'Whatever the answer, this baby is already very loved.', 'Isha, Tejas and the little one']
  }
});
export default config;
