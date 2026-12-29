// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Rang Panchami: the guest stands in the court of a Nashik wada holding a brass pichkari. Pushing the handle up drives out five jets of
// five colours; behind it lies a rahad, the square stone colour tank that Nashik fills only for this day.
// Art: scripts/art/d_rang_panchami.py. Rang Panchami 2027: Saturday 27 March (prokerala.com, bhaktibharat.com, hindu-blog.com);
// Phalgun Krishna Panchami, 26 March midday to 27 March midday.
export const config = design({
  id: 'rang-panchami-001', name: 'Five Jets in the Wada', occasion: 'festivals', for: ['rang-panchami'], titleSuffix: 'Rang Panchami invitation',
  words: { name: 'Host, family or group name', sub: 'Line below (e.g. invites you to play Rang Panchami)', date: 'Rang Panchami date', time: 'Colours start at' },
  card: { opens: 'Push the pichkari, five colours fly', style: 'Playful', palette: 'festive',
    summary: 'A Rang Panchami invitation: guests push a brass pichkari, five jets of five colours arc across a sunny wada courtyard, and your name appears.',
    features: ['Push-the-pichkari opening', 'Original wada courtyard and rahad', 'Breakfast, colours and lunch timings', 'Five-colour countdown', 'What to wear and bring', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Shrikhand', 'Karla:wght@400;500;600;700', 'Baloo 2:wght@700'],
  palette: { sun: '#FFDC52', gulabi: '#E5106F', kesari: '#F4601A', jambhala: '#7A3EC8', hirva: '#159C5B', nila: '#1E6FD9' },
  look: { foot: 'scene', cover: 'split', cards: 'panel', count: 'tiles', info: 'grid', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.6], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 150, dir: -1 }, kickerLang: 'mr', kickerHi: 'रंगपंचमी', kicker: 'The pichkari is full', sayKick: 'Rang Panchami with', prompt: 'Push the pichkari up', label: 'Invitation: Rang Panchami',
    steps: [[60, 'spray'], [260, 'land']], nameAt: 1200, leaveAt: 4600, bits: { n: 34, cls: 'rpdrop' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'The tank fills in', events: 'A morning in the wada', venue: 'Find our gate', info: 'Good to know', rsvp: 'Shall we fill one for you?' },
  demo: {
    cover: { partnerA: 'The Gaidhani Family', subtitle: 'invites you to play Rang Panchami', heading: 'Five days after Holi', message: 'In Nashik the real day of colours is Rang Panchami. Come to our wada and jump in with us.', date: '2027-03-27', time: '09:30', city: 'Nashik, Maharashtra' },
    invite: { blessing: 'रंगपंचमीच्या हार्दिक शुभेच्छा', greeting: 'Dear friends', hosts: 'Ashwini & Kedar Gaidhani (demo)', request: 'invite you to a morning of water and colour with', message: 'Our city still opens its old rahads on this day. We have a smaller tank in our court, warm water, and colour made from flowers.' },
    events: [['Misal & chaha', '09:30', '10:15', 'Eat first. Nashik misal, pav and hot tea on the front steps.'], ['Rang Panchami', '10:15', '12:30', 'Pichkaris, the colour tank and a halgi to dance to.', 'Old white cotton'], ['Bath & lunch', '13:00', '15:00', 'Hot water for everyone, then puran poli, katachi amti and rice.']],
    venue: ['Gaidhani Wada (demo)', 'Panchavati, Nashik, Maharashtra', 'The blue door near the old banyan (demo)'],
    info: [['info', 'New to this?', 'Rang Panchami is the fifth day after the Holi full moon. Here it is the main day to play.'], ['gift', 'Colours', 'We make them from flowers. Please bring no dyes or oil paints.'], ['kids', 'Children', 'A small tub and small pichkaris are kept apart for them.'], ['parking', 'Parking', 'By the river road. The old lanes close by ten.']],
    rsvp: 'Tell us how many pichkaris to keep ready.', deadline: '2027-03-23', closing: ['Bring a spare set of clothes', 'You will need it. We will keep the poli warm.', 'The Gaidhanis']
  }
});
export default config;
