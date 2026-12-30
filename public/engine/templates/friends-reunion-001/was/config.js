// The look this design had until 2026-12-30T08:11:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Friends reunion: one Delhi auto (green body, yellow hood) picks up three friends and all their luggage. The guest pulls it along the road.
// Art: scripts/art/d_friends_reunion.py. No fixed date in the year. Demo: Saturday, 20 November 2027.
export const config = design({
  id: 'friends-reunion-001', name: 'One Auto, All of Us', occasion: 'parties', for: ['friends-reunion'], titleSuffix: 'Friends reunion invitation',
  words: { name: 'Name of your group', sub: 'Line below (e.g. back in one city after ten years)', date: 'Reunion date', time: 'Meeting time' },
  card: { opens: 'Pull the auto along', style: 'Playful', palette: 'festive',
    summary: 'A friends reunion invitation: guests pull an auto down the road, three friends squeeze in one by one with their luggage, and it stops at a tea stall with the lights on.',
    features: ['Pull-the-auto opening', 'Original street artwork that moves', 'Road-map style plan', 'Meter countdown', 'Notes for people travelling in', 'Map and directions', 'Guest RSVP', 'Cheerful road music'] },
  fonts: ['Lilita One', 'Hind:wght@400;500;600;700'],
  palette: { hood: '#FFC91F', green: '#0A5A32', tar: '#1B1A17', cream: '#FFF7DC', chilli: '#E4452E' },
  look: { foot: 'wide', cover: 'full', cards: 'path', count: 'big', info: 'chips', head: 'left' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 560, 2.2], rsvp: { cam: [200, 530, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 250, dir: 1 }, kicker: 'Three more to pick up', sayKick: 'Everyone is in', prompt: 'Pull the auto to the right', label: 'Invitation: friends reunion',
    steps: [[60, 'honk'], [420, 'lit']], nameAt: 1100, leaveAt: 4700 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'The meter is running', events: 'The route', venue: 'Last stop', info: 'Before you get in', rsvp: 'Shall we keep you a seat?' },
  demo: {
    cover: { partnerA: 'The Back Seat Four', subtitle: 'in one city again, after eleven years', heading: 'Friends reunion', message: 'Same auto, same argument about who sits in the middle.', date: '2027-11-20', time: '11:00', city: 'Lajpat Nagar, New Delhi' },
    invite: { greeting: 'Oye, you too', hosts: 'Sukhmani, Tarun, Wasim & Nidhi (demo)', request: 'want you at the reunion of', message: 'Hostel friends, flatmates, and everyone who ever paid our share and never got it back. Come and collect.' },
    events: [['Tea, old stall style', '11:00', '12:30', 'Matka chai, bun maska, matthi and four kinds of gossip. Wasim is paying, he has been told.'], ['Long lunch', '13:00', '16:00', 'Chole bhature, kebabs from the lane behind, and a paneer table.'], ['One round of the city', '16:30', '18:30', 'Eight autos, three to each, leave from the green gate. One playlist, and a stop for photos.', 'Shoes you can walk in'], ['Carrom and singing', '19:00', '23:00', 'Tarun has tuned the guitar. We have asked him to stop at two songs.']],
    venue: ['Nidhi\'s terrace, 3rd floor (demo)', 'Lajpat Nagar, New Delhi', 'The green gate opposite the sabzi stall'],
    info: [['stay', 'Coming from outside', 'Three spare rooms and many mattresses. Tell Nidhi.'], ['transport', 'Metro', 'Five minutes on foot from the station.'], ['camera', 'Old photos', 'Send them by 10 November. The bad ones too.'], ['weather', 'November evenings', 'The terrace gets cold after seven. Bring a shawl.']],
    rsvp: 'Tell us how many are coming, so we can call enough autos.', deadline: '2027-11-10', closing: ['Get in, move over', 'If we have missed someone from the old gang, please pass this on.', 'The Back Seat Four']
  }
});
export default config;
