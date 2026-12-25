// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Holi: a clean white chikan kurta on the line, and four bowls of gulal. Every touch throws one colour; after the fourth the name
// stands in white where the colour is thickest. Art: scripts/art/d_holi.py.
// Holi (day of colours) 2027: Monday 22 March, the morning after Holika Dahan on Sunday 21 March (drikpanchang.com, bhaktibharat.com).
export const config = design({
  id: 'holi-001', name: 'Last Clean Kurta', occasion: 'festivals', for: ['holi'], titleSuffix: 'Holi invitation',
  words: { name: 'Host, family or party name', sub: 'Line below (e.g. invites you to play Holi)', date: 'Holi date', time: 'Colours start at' },
  card: { opens: 'Throw four bowls of gulal', style: 'Playful', palette: 'festive',
    summary: 'A Holi invitation: guests throw four bowls of gulal at a white wall and a white kurta, and your name stands out in white from the colour.',
    features: ['Throw-the-gulal opening', 'Original gulal clouds and chikan kurta', 'Colours, rain dance and lunch timings', 'Big countdown', 'What to wear and what to bring', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Modak', 'Quicksand:wght@500;600;700', 'Tiro Devanagari Hindi'],
  palette: { white: '#FFFFFF', gulal: '#E5106F', neel: '#5A35D6', haldi: '#FFB800', hara: '#06AE90' },
  look: { foot: 'scene', cover: 'card', cards: 'tag', count: 'big', info: 'notes' },
  live: true, acts: { leave: [200, 500, 2.4], rsvp: { cam: [200, 520, 400], ar: 1 } },
  opening: { act: 'each', eachWait: 650, kickerHi: 'होली है!', kicker: 'This kurta is far too clean', sayKick: 'Come play Holi with', prompt: 'Throw all four colours', label: 'Invitation: Holi party',
    steps: [[50, 'mix'], [700, 'palm']], nameAt: 1000, leaveAt: 4400, bits: { n: 34, cls: 'hodust' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Your kurta stays white for', events: 'How the day goes', venue: 'Come to this lawn', info: 'Read this first', rsvp: 'Are you in?' },
  demo: {
    cover: { partnerA: 'The Rastogi Family', subtitle: 'invites you to play Holi', heading: 'Holi 2027', message: 'Gulal, a dhol, one garden hose and more gujiya than we can eat. Bring the children and the grandparents.', date: '2027-03-22', time: '10:00', city: 'Lucknow, Uttar Pradesh' },
    invite: { blessing: 'होली है!', greeting: 'Dear friends and neighbours', hosts: 'Kavita & Anurag Rastogi (demo)', request: 'invite you to a morning of colours with', message: 'We play on the lawn until the last bowl is empty. Then everyone washes up, sits down and eats together.' },
    events: [['Gulal & dhol', '10:00', '11:30', 'Dry colours on the lawn. Elders get a small tika first.', 'White'], ['Rain dance', '11:30', '13:00', 'Water starts now. Phones go into the box by the door.'], ['Gujiya, thandai & lunch', '13:30', '15:30', 'Puri, aloo, kanji vada, dahi bade and plenty of gujiya.']],
    venue: ['Rastogi Bagh (demo)', 'Mahanagar, Lucknow, Uttar Pradesh', 'White gate next to the park (demo)'],
    info: [['dress', 'Wear', 'Old white cotton you can say goodbye to.'], ['gift', 'Colours', 'We have herbal gulal for all. Please bring no other colours.'], ['info', 'Wash and change', 'Taps, towels and two rooms. Bring a second set of clothes.'], ['kids', 'Ask first', 'Holi is for those who want to play. Please ask before you colour anyone.']],
    rsvp: 'Tell us how many are coming, so there is a gujiya for each.', deadline: '2027-03-18', closing: ['Bura na mano, Holi hai!', 'See you in white. Go home in every other colour.', 'The Rastogis']
  }
});
export default config;
