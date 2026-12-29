// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Hariyali Teej: the Sawan swing. In the rain below a hill fort near Jaipur, the guest pulls a flower-wound rope swing on a neem
// branch. Let go, and it swings, the rain clouds part and a peacock opens its tail. Leheriya, ghewar, green bangles and mehndi are the day's own things.
// Art: scripts/art/d_teej.py. Hariyali Teej 2027 (Shravan Shukla Tritiya): Wednesday 4 August 2027 (Drik Panchang, Prokerala). A few almanacs print 5 August.
export const config = design({
  id: 'teej-001', name: 'Sawan Swing', occasion: 'festivals', for: ['teej'], titleSuffix: 'Hariyali Teej invitation',
  words: { name: 'Family, group or host name', sub: 'Line below (e.g. invites you for Hariyali Teej)', date: 'Teej date', time: 'Start time' },
  card: { opens: 'Pull the swing and let go', style: 'Floral', palette: 'festive',
    summary: 'A Hariyali Teej invitation: guests pull a flower-covered swing in the rain. It swings, the clouds part, a peacock opens its tail and your name appears.',
    features: ['Pull-the-swing opening', 'Original leheriya, ghewar and peacock artwork', 'Sinjara, puja and jhoola timings', 'Countdown to Teej', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Laila:wght@500;600;700', 'Martel Sans:wght@400;600;700'],
  palette: { sawan: '#EEF6DF', leaf: '#1B6239', leheriya: '#F2C233', gulabi: '#B52860', rain: '#7FB693' },
  look: { foot: 'scene', cover: 'poster', cards: 'path', count: 'line', info: 'notes' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 150, dir: -1 }, kickerHi: 'आया सावन, आई तीज', kicker: 'The swing is free', sayKick: 'Happy Teej from', prompt: 'Pull the swing left, let go', label: 'Invitation: Hariyali Teej',
    steps: [[300, 'clear'], [900, 'mor']], nameAt: 1900, leaveAt: 6200, bits: { n: 18, cls: 'tjPhool' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Until the swing goes up', events: 'Two days of Teej', venue: 'Under this tree', info: 'Little notes', rsvp: 'Will you come and swing?' },
  demo: {
    cover: { partnerA: 'The Rathore Family', subtitle: 'invites you for Hariyali Teej', heading: 'Hariyali Teej 2027', message: 'The neem tree is strong, the ghewar is ordered and it will probably rain. Wear green and come anyway.', date: '2027-08-04', time: '16:00', city: 'Jaipur, Rajasthan' },
    invite: { blessing: 'हरियाली तीज की शुभकामनाएँ', greeting: 'Dear sisters, daughters and friends', hosts: 'Madhulika Rathore & Chandrika Bua (demo)', request: 'invite you to celebrate Teej with', message: 'Our daughters are coming home for Sawan and the house is loud again. Bring yours. There is a turn on the swing for every age.' },
    events: [['Sinjara & mehndi', '17:00', '20:00', 'The evening before Teej. Two mehndi artists, green bangles in every size.', 'Leheriya if you have one', '2027-08-03'], ['Teej puja', '16:00', '16:45', 'We worship Teej Mata and listen to the katha together.', 'Green'], ['Jhoola & ghewar', '17:00', '19:30', 'Swings, Sawan songs with a dholak, and ghewar with rabdi.']],
    venue: ['Rathore garden (demo)', 'Bani Park, Jaipur, Rajasthan', 'The house with the big neem tree (demo)'],
    info: [['weather', 'If it pours', 'We move to the verandah. The swing waits.'], ['food', 'Fasting?', 'Tell us. We will keep your thali for after the puja.'], ['essentials', 'Footwear', 'The grass is wet. Leave the heels at home.'], ['kids', 'Children', 'A small swing hangs lower for them.']],
    rsvp: 'Tell us how many, and the bangle sizes if you know them.', deadline: '2027-07-31', closing: ['Happy Hariyali Teej', 'May your home stay green and your songs stay loud.', 'The Rathores']
  }
});
export default config;
