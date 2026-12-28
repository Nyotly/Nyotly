// The look this design had until 2026-12-28T03:45:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Couple celebration: a city balcony at dusk. Four instant photographs of dates (chai in the rain, an auto ride, a record, the sea)
// stand on a bench; the guest touches each one and it clips itself to the string, then bulbs and windows light up. A cat is asleep
// behind them. Art: scripts/art/d_couple_celebration.py. Demo date: Saturday 3 April 2027 (free choice; clear of Ramzan and of Maha Shivaratri, 6 March).
export const config = design({
  id: 'couple-celebration-001', name: 'Balcony of Us', occasion: 'engagement', for: ['couple-celebration'], titleSuffix: 'Couple celebration invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Party date', time: 'Start time' },
  card: { opens: 'Hang the four photos', style: 'Modern', palette: 'pastel',
    summary: 'A couple celebration invitation: guests hang four little photographs of dates on a string across a balcony, and the evening lights come on.',
    features: ['Hang-the-photos opening', 'Original illustrated Indian balcony', 'For any happy reason to celebrate a couple', 'Programme and countdown', 'Venue with Google Maps', 'Guest RSVP', 'Romantic music'] },
  fonts: ['Bricolage Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800', 'Albert Sans:wght@400;600;700'],
  palette: { lilac: '#E9E0F5', violet: '#4A2F68', terracotta: '#9A3E20', bougainvillea: '#E0487F', leaf: '#2F7A5E' },
  look: { foot: 'scene', cover: 'poster', cards: 'tag', count: 'tiles', info: 'notes' },
  live: true, acts: { leave: [200, 330, 2.4], rsvp: { cam: [200, 330, 400], ar: 1 } },
  opening: { act: 'each', eachWait: 900, kicker: 'Four dates and one string', sayKick: 'A party for two', prompt: 'Hang up the four photos', label: 'Invitation: a couple celebration',
    steps: [[100, 'dusk'], [500, 'glow']], nameAt: 1200, leaveAt: 4900 },
  music: { mood: 'romantic' },
  titles: { countdown: 'Kettle on in', events: 'An evening on the balcony', venue: 'Third floor, blue door', info: 'Little notes', rsvp: 'Shall we save you a chair?' },
  demo: {
    cover: { partnerA: 'Mira', partnerB: 'Kunal', subtitle: 'are celebrating the two of them', heading: 'A couple celebration', message: 'Five years since the first chai, and a new home with a balcony. That is reason enough for a party.', date: '2027-04-03', time: '17:30', city: 'Hyderabad, Telangana' },
    invite: { greeting: 'Hello, you lovely people', hosts: 'From our balcony to yours (demo)', request: 'come over for an evening with', message: 'You heard about the missed bus, the burnt dosa and the wrong film. Now come and see the photographs.', connector: '&' },
    events: [['Chai & Osmania biscuits', '17:30', '18:30', 'The kettle stays on. Find your photo on the string.', 'Come as you are'], ['The quiz about us', '18:45', '19:30', 'Ten questions, two teams, one very small trophy.'], ['Dinner & records', '19:45', '22:30', 'Biryani, mirchi ka salan and double ka meetha. You choose side A.']],
    venue: ['Mira & Kunal’s flat (demo)', 'Sainikpuri, Hyderabad, Telangana', 'Building with the pink bougainvillea (demo)'],
    info: [['camera', 'Bring a photo', 'One of you with us, from any year. We have spare clips.'], ['food', 'Food', 'Vegetarian biryani is made in its own pot.'], ['parking', 'Parking', 'Park along the main road. Our lane is narrow.'], ['etiquette', 'The cat', 'Biscuit is friendly but sleeps on every bag. Please close the door.']],
    rsvp: 'We have twelve chairs and many cushions. Tell us how many to put out.', deadline: '2027-03-27', closing: ['Come hang out with us', 'Bring a story, take home a photograph. We will leave the balcony lights on.', 'Mira & Kunal']
  }
});
export default config;
