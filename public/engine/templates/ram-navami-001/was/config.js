// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Ram Navami: Shri Ram was born at midday, so the invitation opens at noon. One touch: the sun climbs over Ayodhya and the Sarayu to
// the top of the sky, a ray falls through the bow-shaped rail into the cradle (the feeling of the Surya Tilak), and the bells ring.
// Only Ram Lalla's crown lies in the cradle; there is no figure. Art: scripts/art/d_ram_navami.py.
// Ram Navami 2027: Thursday, 15 April; New Delhi madhyahna 11:04 to 13:38, midday moment 12:21 (drikpanchang.com, hindutone.com).
export const config = design({
  id: 'ram-navami-001', name: 'Surya Tilak', occasion: 'puja', for: ['ram-navami'], titleSuffix: 'Ram Navami invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. Ram Navami puja at home)', date: 'Ram Navami date', time: 'Janm aarti time' },
  card: { opens: 'Raise the noon sun over Ayodhya', style: 'Traditional', palette: 'light',
    summary: 'A Ram Navami invitation: with one touch the sun climbs over Ayodhya, a ray falls into Ram Lalla’s cradle, the bells ring and your name appears.',
    features: ['Noon sun opening with a ray of light', 'Original Ayodhya, Sarayu and cradle art', 'Janm aarti and prasad timings', 'Countdown to noon on Ram Navami', 'Venue with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Yatra One', 'Sarala:wght@400;700', 'Tiro Devanagari Hindi'],
  palette: { sun: '#FFD84A', sky: '#7CC4E4', sarayu: '#1D5F80', kesari: '#E8501E', cream: '#FFF9E0' },
  look: { foot: 'scene', cover: 'split', cards: 'panel', count: 'round', info: 'grid', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'tap', kickerHi: '॥ जय श्री राम ॥', kicker: 'Ram Navami', sayKick: 'At noon, Ram Janm with', prompt: 'Tap to bring the noon sun', label: 'Invitation: Ram Navami',
    steps: [[1150, 'ray'], [1500, 'bells']], nameAt: 2000, bits: { n: 24, cls: 'rn-petals' } },
  music: { mood: 'devotional' },
  titles: { countdown: 'Noon on Ram Navami is in', events: 'The day', venue: 'Come to our home', info: 'Good to know', rsvp: 'Will you rock the cradle?' },
  demo: {
    cover: { partnerA: 'The Pathak Family', subtitle: 'invites you to Ram Navami at home', heading: 'Ram Janmotsav', message: 'Shri Ram was born when the sun stood highest. Be with us by the cradle at that minute.', date: '2027-04-15', time: '12:00', city: 'Ayodhya, Uttar Pradesh' },
    invite: { blessing: '॥ श्री राम जय राम जय जय राम ॥', greeting: 'Dear family and friends', hosts: 'Usha & Kailash Pathak (demo)', request: 'invite you to celebrate the birth of Ram Lalla', message: 'The cradle was carved by our Baba and comes out once a year. Every guest gives it one gentle push.' },
    events: [['Ramcharitmanas path', '10:00', '11:45', 'We read the Balkand and reach the birth just before noon.', 'Yellow, if you like'], ['Janm aarti', '12:00', '12:45', 'Bells, conch and “Bhaye Pragat Kripala”. Then we rock the cradle.'], ['Prasad & phalahar lunch', '13:00', '15:00', 'Panjiri, panchamrit, sabudana khichdi and fruit.']],
    venue: ['Pathak home (demo)', 'Naya Ghat Road, Ayodhya, Uttar Pradesh', 'Yellow gate near the tulsi garden (demo)'],
    info: [['clock', 'Please be early', 'The birth is at noon. Try to be seated by half past eleven.'], ['food', 'Fasting?', 'All the food is vrat-friendly, with sendha namak.'], ['kids', 'Children', 'Come dressed as Ram, Sita or Lakshman if you wish.'], ['transport', 'Roads', 'The old town closes to cars that day. Take an e-rickshaw.']],
    rsvp: 'Tell us how many are coming, and how many are fasting.', deadline: '2027-04-12', closing: ['Jai Shri Ram', 'May your home be as bright as Ayodhya was that noon.', 'The Pathaks']
  }
});
export default config;
