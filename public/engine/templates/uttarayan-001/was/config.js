// The look this design had until 2026-12-29T12:24:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Uttarayan in Ahmedabad: the whole old city is on its terraces. The guest pulls the string down; our kite climbs from the
// parapet, crosses the string of a violet kite and cuts it. "Kai po che!" is what the terrace shouts when a string is cut.
// Cut-paper style, because kites are paper. Shaking minarets, carved pol houses, the tree jaali of the old city and the evening
// tukkal lanterns are the local details. Different from patang-birthday-001 (one child's kite, no city, no cut).
// Art: scripts/art/d_uttarayan.py. Uttarayan in Gujarat is kept on 14 January every year (Thursday in 2027), Vasi Uttarayan on the 15th.
export const config = design({
  id: 'uttarayan-001', name: 'Kai Po Che', occasion: 'festivals', for: ['uttarayan'], titleSuffix: 'Uttarayan invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you to our terrace)', date: 'Uttarayan date', time: 'Terrace opens at' },
  card: { opens: 'Pull the string, launch the kite', style: 'Playful', palette: 'light',
    summary: 'An Uttarayan invitation: guests pull the string, a paper kite climbs over Ahmedabad’s terraces, and one rival string is cut. Kai po che!',
    features: ['Kite that climbs with the finger', 'Original cut-paper Ahmedabad', 'Two-day terrace programme', 'Countdown to the first kite', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Mogra', 'Mukta Vaani:wght@400;500;600;700'],
  palette: { sky: '#EAF6FB', blue: '#125390', kite: '#E63B2E', marigold: '#FFC21F', manja: '#F0569B' },
  look: { foot: 'scene', cover: 'split', cards: 'tag', count: 'round', info: 'notes', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 190, dir: 1 }, kickerHi: 'ઉત્તરાયણની શુભકામનાઓ', kickerLang: 'gu', kicker: 'Uttarayan', sayKick: 'Fly from the terrace of', prompt: 'Pull the string down', label: 'Invitation: Uttarayan on our terrace',
    steps: [[60, 'cross'], [420, 'cut'], [700, 'shout'], [1000, 'more']], nameAt: 1700, leaveAt: 5300 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'First kite goes up in', events: 'On the terrace', venue: 'Which terrace?', info: 'Before you climb up', rsvp: 'Are you on our side?' },
  demo: {
    cover: { partnerA: 'The Parikhs of Khadia', subtitle: 'invite you up to their terrace', heading: 'Uttarayan 2027', message: 'Four hundred kites, two loudspeakers and one very serious grandfather on the firki. Come and take his side.', date: '2027-01-14', time: '08:00', city: 'Ahmedabad, Gujarat' },
    invite: { blessing: 'જય શ્રી કૃષ્ણ', greeting: 'Dear friends, cousins and rivals', hosts: 'Zankhana & Mehul Parikh (demo)', request: 'invite you to spend Uttarayan on our roof', message: 'Our family has flown from this terrace since 1962. There is a kite with your name on it. If somebody cuts it, there are more.' },
    events: [['First wind', '08:00', '12:30', 'Tea, chikki, bor and sugarcane while the sky fills up.', 'Bright cotton, cap and sunglasses'], ['Undhiyu lunch', '12:30', '14:30', 'Hot undhiyu, puri and jalebi, eaten in turns so nobody leaves the firki.'], ['Tukkal evening', '19:00', '20:30', 'Once the birds are home, paper lanterns with small LED lights go up on the last string.'], ['Vasi Uttarayan', '09:00', '13:00', 'One more morning for everyone who still has kites left.', '', '2027-01-15']],
    venue: ['Parikh ni Haveli (demo)', 'Desai ni Pol, Khadia, Ahmedabad, Gujarat', 'Blue door, then four floors up (demo)'],
    info: [['gift', 'Kites', 'Kites and firkis are ready. Bring only your luck.'], ['info', 'Safe string', 'Plain cotton string only. No glass-coated manja and no nylon, please.'], ['weather', 'Birds first', 'We bring the kites down at dawn and dusk, when birds fly home.'], ['parking', 'Parking', 'Leave the car at Raipur Gate. The pol is for feet.']],
    rsvp: 'Tell us how many are coming. We are counting puris and kites.', deadline: '2027-01-11', closing: ['See you on the roof', 'Bring a loud voice. You will need it when we cut the first one.', 'The Parikhs']
  }
});
export default config;
