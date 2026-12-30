// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Mata ki Chowki: the darbar at home. The guest offers a chunri, the shringar and the flame; the kalash that stands for the Devi is
// dressed, the jyot rises and her mukut shines. No face or figure is drawn. Art: scripts/art/d_mata_ki_chowki.py.
// A chowki can be held on any chosen day. Demo date: Saturday 10 April 2027, inside Chaitra Navratri (7 to 15 April 2027; Drik Panchang, Prokerala, Hindutone).
export const config = design({
  id: 'mata-ki-chowki-001', name: 'Laal Chunariya', occasion: 'puja', for: ['mata-ki-chowki'], titleSuffix: 'Mata ki Chowki invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you to Mata ki Chowki)', date: 'Chowki date', time: 'Jyot time' },
  card: { opens: 'Offer chunri, shringar and jyot', style: 'Traditional', palette: 'royal',
    summary: 'Mata’s darbar in red and gota gold. Guests offer a chunri, the shringar and the flame, the jyot rises, and the family’s invitation appears.',
    features: ['Three-offerings opening', 'Original darbar, chunri and mukut', 'Jyot, bhents and prasad timings', 'Countdown to the chowki', 'Venue with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Rozha One', 'Martel Sans:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { chunri: '#C3143F', rani: '#8A0B34', gota: '#FFD98A', sindoor: '#E4305F', deep: '#4A0618' },
  look: { foot: 'scene', cover: 'frame', cards: 'panel', count: 'round', info: 'list' },
  live: true, acts: { leave: [200, 400, 2.6], rsvp: { cam: [200, 420, 400], ar: 1 } },
  opening: { act: 'each', kickerHi: 'जय माता दी', kicker: 'The darbar is ready', sayKick: 'Mata ki Chowki with', prompt: 'Make the three offerings', label: 'Invitation: Mata ki Chowki',
    steps: [[150, 'lamps'], [500, 'lit'], [800, 'crown']], nameAt: 2000, leaveAt: 5200, bits: { n: 24, cls: 'mcPet' } },
  music: { mood: 'devotional' },
  titles: { countdown: 'Until the jyot is lit', events: 'The evening', venue: 'Come to the darbar', info: 'Good to know', rsvp: 'Will you sit with us?' },
  demo: {
    cover: { partnerA: 'The Chadha Family', subtitle: 'invites you to Mata ki Chowki', heading: 'Jai Mata Di', message: 'It is the fourth evening of Chaitra Navratri. Come and sing with us.', date: '2027-04-10', time: '18:30', city: 'Rajouri Garden, New Delhi' },
    invite: { blessing: 'जय माता दी', greeting: 'Dear family and friends', hosts: 'Simran & Vikas Chadha (demo)', request: 'invite you to an evening in Mata Rani’s name', message: 'We kept a small wish last year and it came true. This chowki is our thank you, and we would like you beside us.' },
    events: [['Jyot & Ganesh vandana', '18:30', '19:15', 'Please be seated by half past six. The jyot is lit first.', 'Something red, if you like'], ['Mata ki bhetein', '19:15', '21:00', 'Pappu ji and his group (demo) sing. Requests are welcome.'], ['Aarti & bhog', '21:00', '21:30', 'Bring your family to the front for the aarti.'], ['Prasad & dinner', '21:30', '23:00', 'Halwa, puri and kale chane. A full vrat thali too.']],
    venue: ['Community hall, J Block (demo)', 'Rajouri Garden, New Delhi', 'Beside the children’s park (demo)'],
    info: [['etiquette', 'Head cover', 'We keep dupattas and rumals at the entrance.'], ['food', 'Food', 'Pure vegetarian, no onion or garlic. Vrat food is served apart.'], ['kids', 'Children', 'Little ones are welcome. There is a quiet room to sleep.'], ['parking', 'Parking', 'Behind the hall, from the park side.']],
    rsvp: 'Tell us how many of you will come, and how many are fasting.', deadline: '2027-04-07', closing: ['Jai Mata Di', 'Come as you are, and take the prasad home.', 'The Chadhas']
  }
});
export default config;
