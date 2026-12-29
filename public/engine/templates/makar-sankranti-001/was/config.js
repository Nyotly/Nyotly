// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Makar Sankranti in Maharashtra: the sun leaves Dhanu (Sagittarius) and enters Makar (Capricorn) and the days grow longer.
// One tap moves the sun along the zodiac wheel into Makar above the Godavari ghats; the river lights up and til-gul laddus go
// into leaf bowls. Black clothes, sugar-bead jewellery (halwyache dagine), sugad pots and haldi-kunku belong to this festival.
// Art: scripts/art/d_makar_sankranti.py. 2027: the sun enters Makar at about 9:10 pm on 14 January, after sunset, so the
// festival is Friday 15 January (Drik Panchang, Prokerala). Haldi-kunku goes on until Rath Saptami.
export const config = design({
  id: 'makar-sankranti-001', name: 'Tilgul', occasion: 'festivals', for: ['makar-sankranti'], titleSuffix: 'Makar Sankranti invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you for til-gul and haldi-kunku)', date: 'Sankranti date', time: 'Guests welcome from' },
  card: { opens: 'Tap to turn the sun', style: 'Luxury', palette: 'dark',
    summary: 'A Makar Sankranti invitation: guests tap and the sun moves from Dhanu into Makar over the river ghats, then til-gul laddus are shared out for them.',
    features: ['Sun that travels the zodiac wheel', 'Original ghats, sugad and til-gul art', 'Haldi-kunku timings', 'Countdown to Sankranti', 'Venue with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Vesper Libre:wght@400;500;700;900', 'Mukta:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { black: '#141014', cotton: '#FBF7EF', orange: '#F26A1B', til: '#E3A65A', kunku: '#A83208' },
  look: { foot: 'scene', cover: 'card', cards: 'path', count: 'line', info: 'list', head: 'center' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'tap', kickerHi: 'मकर संक्रांत', kickerLang: 'mr', kicker: 'Makar Sankranti', sayKick: 'Til-gul is ready with', prompt: 'Tap to turn the sun', label: 'Invitation: Makar Sankranti',
    steps: [[30, 'move'], [1250, 'lit'], [1700, 'share']], nameAt: 2100, leaveAt: 5500 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Longer days begin in', events: 'The day with us', venue: 'Come home', info: 'Small things to know', rsvp: 'May we expect you?' },
  demo: {
    cover: { partnerA: 'The Phadke Family', subtitle: 'invites you for til-gul and haldi-kunku', heading: 'Tilgul ghya, god god bola', message: 'Take a til-gul, speak sweetly. The laddus are rolled and the sugad pots are full.', date: '2027-01-15', time: '10:30', city: 'Nashik, Maharashtra' },
    invite: { blessing: 'तिळगूळ घ्या, गोड गोड बोला', greeting: 'Dear family and friends', hosts: 'Mrunal & Sanket Phadke (demo)', request: 'invite you to celebrate Sankranti at our home', message: 'This is Mrunal’s first Sankranti after the wedding, so she will wear the black Chandrakala sari and the sugar-bead jewellery her aunts have made.' },
    events: [['Sugad puja', '10:30', '11:30', 'Small clay pots filled with sugarcane, carrot, ber, green gram and wheat.'], ['Tilgul & lunch', '12:30', '14:30', 'Gulachi poli with ghee, khichdi, and bhogichi bhaji made once more.', 'Black, for this one day of the year'], ['Haldi-kunku', '17:00', '20:00', 'For all the women of the family and the lane. Every guest takes home a small vaan.']],
    venue: ['Phadke Wada (demo)', 'Panchavati, Nashik, Maharashtra', 'Five minutes from Ramkund (demo)'],
    info: [['dress', 'Wear black', 'We avoid it on most festivals. Today it keeps us warm.'], ['gift', 'Vaan', 'Please do not bring gifts. The small gift goes from us to you.'], ['food', 'Food', 'Vegetarian Maharashtrian lunch, no onion or garlic.'], ['parking', 'Parking', 'By the river road. Rickshaws reach the door.']],
    rsvp: 'Tell us how many are coming, so we can roll enough laddus.', deadline: '2027-01-12', closing: ['Tilgul ghya, god god bola', 'May your days grow longer, warmer and sweeter from here.', 'The Phadkes']
  }
});
export default config;
