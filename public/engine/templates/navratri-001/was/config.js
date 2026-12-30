// The look this design had until 2026-12-30T00:06:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Navratri: ghatasthapana. One touch and the barley grows round the ghat while nine flowers open, one for each day, in the 2027
// colour order. Art: scripts/art/d_navratri.py. Sharad Navratri 2027 (Drik Panchang, Delhi): ghatasthapana Thursday 30 September,
// Durga Ashtami 7 October, Maha Navami 8 October, Vijayadashami 9 October. Colour order as printed there; it changes every year
// with the weekday of the first day, and some regions keep another list.
export const config = design({
  id: 'navratri-001', name: 'Nine Shoots, Nine Colours', occasion: 'puja', for: ['navratri'], titleSuffix: 'Navratri Puja invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you for nine evenings of aarti)', date: 'Ghatasthapana date', time: 'Ghatasthapana time' },
  card: { opens: 'Touch the ghat, barley grows', style: 'Traditional', palette: 'festive',
    summary: 'A Navratri Puja invitation: guests touch the ghat, barley shoots rise from the soil, and nine flowers in the nine day colours open around it.',
    features: ['Growing-barley opening', 'Nine flowers in the 2027 day colours', 'Colour of the day, all nine days', 'Ghatasthapana, aarti and kanya pujan timings', 'Countdown', 'Venue with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Arima:wght@500;600;700', 'Catamaran:wght@400;500;600;700;800', 'Tiro Devanagari Hindi', 'Mukta:wght@600'],
  palette: { cream: '#FFF8EA', geru: '#9E2F1B', chunri: '#CF2030', haldi: '#F5B81F', barley: '#86B53B' },
  look: { foot: 'scene', cover: 'frame', cards: 'tag', count: 'tiles', info: 'chips' },
  live: true, acts: { leave: [200, 540, 2.6], rsvp: { cam: [200, 560, 400], ar: 1 } },
  opening: { act: 'tap', kickerHi: 'जय माता दी', kicker: 'The first morning of Navratri', sayKick: 'Navratri Puja with', prompt: 'Touch the ghat to begin', label: 'Invitation: Navratri Puja',
    steps: [[100, 'grow'], [500, 'bloom'], [1700, 'lit']], nameAt: 2000, leaveAt: 5800 },
  music: { mood: 'devotional' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'venue', 'family', 'gallery', 'info', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the ghat is placed', events: 'Morning puja, evening aarti', venue: 'Our home', info: 'Good to know', rsvp: 'Which evening will you come?' },
  demo: {
    cover: { partnerA: 'The Khandelwal Family', subtitle: 'invites you to nine days of puja', heading: 'Navratri Puja 2027', message: 'We sow the barley, place the ghat and light the akhand jyot. Come any evening, or every evening.', date: '2027-09-30', time: '08:30', city: 'Jaipur, Rajasthan' },
    invite: { blessing: '॥ श्री दुर्गायै नमः ॥', greeting: 'Dear family and friends', hosts: 'Usha & Mahesh Khandelwal (demo)', request: 'invite you to welcome Maa into our home with', message: 'The children have already chosen the pot and painted it. By Ashtami the barley will be as tall as their hands.' },
    events: [['Ghatasthapana', '08:30', '10:00', 'Soil, barley, the ghat and the first aarti of nine days.', 'Yellow'], ['Evening aarti', '19:00', '20:00', 'Every evening until Navami. Bhajans, then prasad.'], ['Havan & kanya pujan', '09:30', '12:30', 'Durga Ashtami. We wash the little girls’ feet, tie a mauli and serve puri, chana and halwa.', 'Pink', '2027-10-07']],
    venue: ['Khandelwal home (demo)', 'Bani Park, Jaipur, Rajasthan', 'Opposite the children’s park (demo)'],
    info: [['food', 'Vrat food', 'Sabudana, kuttu and fruit every evening. No onion or garlic.'], ['gift', 'Bring', 'Red flowers or a coconut, if you wish.'], ['kids', 'Little girls', 'Tell us their names for kanya pujan on Ashtami.'], ['etiquette', 'Akhand jyot', 'The lamp burns all nine days. Please keep children a step away.']],
    rsvp: 'Tell us the evening in your message, and how many of you.', deadline: '2027-09-27', closing: ['Jai Mata Di', 'May these nine days bring strength and light to your home.', 'The Khandelwals']
  }
});
// the nine colours, one line each (theme.css paints line 1 to 9)
config.demo.custom = { show: true, items: [{ title: 'Colour of the day', text: 'Thu 30 Sep · Yellow\nFri 1 Oct · Green\nSat 2 Oct · Grey\nSun 3 Oct · Orange\nMon 4 Oct · White\nTue 5 Oct · Red\nWed 6 Oct · Royal blue\nThu 7 Oct · Pink\nFri 8 Oct · Purple\nLists differ from region to region. Wear what you have.' }] };
export default config;
