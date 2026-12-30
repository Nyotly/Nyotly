// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Jagran: the whole night in one long touch. While the guest holds, the moon crosses over the Trikuta hills, the akhand jyot grows,
// and the stars give way to dawn. No image of the Devi is drawn. Art: scripts/art/d_jagran.py.
// A jagran is held on a night the family chooses. Demo: Saturday 16 October 2027, the weekend of Sharad Purnima (purnima tithi 14 to 15 October 2027;
// Drik Panchang, PanchangBodh), so a nearly full moon really is up all night. For Navratri: 30 September to 8 October 2027.
export const config = design({
  id: 'jagran-001', name: 'Jaagti Raat', occasion: 'puja', for: ['jagran'], titleSuffix: 'Mata ka Jagran invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you to a Mata ka Jagran)', date: 'Jagran date', time: 'Jyot time' },
  card: { opens: 'Hold through the night', style: 'Modern', palette: 'dark',
    summary: 'Guests press and hold while a whole night passes: the moon crosses the hills, the akhand jyot grows, and the invitation opens at sunrise.',
    features: ['Night-to-dawn opening', 'Original hills, moon and jyot', 'Hour-by-hour night plan', 'Countdown to the jyot', 'Venue with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Eczar:wght@500;600;700', 'Anek Latin:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { midnight: '#141044', indigo: '#2A2E80', jyot: '#FFC24A', dawn: '#D9738A', sunrise: '#FFE3A0' },
  look: { foot: 'scene', cover: 'poster', cards: 'path', count: 'big', info: 'chips' },
  live: true, acts: { leave: [200, 520, 2.4], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 3600, kickerHi: 'जय माता दी', kicker: 'One night, one jyot', sayKick: 'Stay awake with', prompt: 'Press and hold till dawn', label: 'Invitation: Mata ka Jagran',
    steps: [[50, 'rays']], nameAt: 900, leaveAt: 4900 },
  music: { mood: 'devotional' },
  titles: { countdown: 'Nights to go', events: 'From dusk to dawn', venue: 'Where the jyot burns', info: 'For a long night', rsvp: 'Will you stay awake with us?', closing: 'See you at sunrise' },
  demo: {
    cover: { partnerA: 'The Bhalla Family', subtitle: 'invites you to a Mata ka Jagran', heading: 'Jai Mata Di', message: 'The jyot is lit at nine and we sing until the sky turns pink.', date: '2027-10-16', time: '21:00', city: 'Ludhiana, Punjab' },
    invite: { blessing: 'जय माता दी', greeting: 'Dear family and friends', hosts: 'Neelam & Rajinder Bhalla (demo)', request: 'invite you to spend one night in Mata Rani’s name', message: 'Come for an hour or for the whole night. There is always hot chai, and always a place to sit near the jyot.' },
    events: [['Jyot prachand', '21:00', '21:45', 'Ganesh vandana first, then the akhand jyot is lit.', 'Warm clothes'], ['Mata ki bhetein', '22:00', '23:55', 'The jagran mandli sings. Clap, join in, ask for your favourite.'], ['Tara Rani ki katha', '03:00', '04:00', 'The old story, told in the quietest hour.', '', '2027-10-17'], ['Aarti at first light', '05:45', '06:45', 'The last aarti, then halwa, puri and chana for all.', '', '2027-10-17']],
    venue: ['Shamiana, Leisure Valley side (demo)', 'Sarabha Nagar, Ludhiana, Punjab', 'Look for the red gate with bulbs (demo)'],
    info: [['weather', 'Dress warm', 'October nights are cool after two.'], ['food', 'Food', 'Vegetarian langar until midnight, no onion or garlic. Chai all night.'], ['stay', 'A place to rest', 'Mattresses and blankets in the side room.'], ['parking', 'Parking', 'On the school ground, with a guard all night.']],
    rsvp: 'Tell us how many of you are coming, and if you will stay till morning.', deadline: '2027-10-12', closing: ['See you at sunrise', 'Bring your voice. Mata Rani will do the rest.', 'The Bhallas']
  }
});
export default config;
