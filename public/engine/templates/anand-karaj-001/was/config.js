// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Anand Karaj: the darbar hall at first light. Sri Guru Granth Sahib rests in the palki sahib, covered with a rumala. The guest touches
// four bowls of petals, one for each laav, and a ring of petals is laid round the palki each time, in the direction the couple walks
// (clockwise). The palki itself is never touched or covered. No fire, no people, no picture of the Gurus. Art: scripts/art/d_anand_karaj.py.
// The Nishan Sahib is basanti, as the Sikh Rehat Maryada asks (not saffron). Demo date: Sunday 28 November 2027 (free choice; two weeks after Guru Nanak Gurpurab, 14 November 2027). The ceremony is in the morning.
export const config = design({
  id: 'anand-karaj-001', name: 'Four Laavan', occasion: 'wedding', wedding: true, price: 999, for: ['anand-karaj'], titleSuffix: 'Anand Karaj invitation',
  card: { opens: 'Lay petals for four laavan', style: 'Luxury', palette: 'pastel',
    summary: 'An Anand Karaj invitation: guests touch four bowls of petals, one for each laav, and four rings of flowers are laid around the palki sahib.',
    features: ['Four laavan opening', 'Original Gurdwara and palki sahib artwork', 'Ik Onkar in Gurmukhi', 'Laavan, ardas and langar timings', 'Both families named', 'Countdown to the first laav', 'Venue with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Yeseva One', 'Mukta Mahee:wght@400;600;700', 'Noto Serif Gurmukhi:wght@500;600'],
  palette: { blush: '#FDF4EE', royal: '#1F3C88', saffron: '#F29A3C', rose: '#F9C9B4', ink: '#142A63' },
  look: { foot: 'scene', cover: 'card', cards: 'path', count: 'round', info: 'grid' }, blessingLang: 'pa',
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 480, 400], ar: 1 } },
  opening: { act: 'each', kickerHi: 'ੴ ਸਤਿਗੁਰ ਪ੍ਰਸਾਦਿ ॥', kickerLang: 'pa', kicker: 'By the grace of the True Guru', sayKick: 'The Anand Karaj of', prompt: 'Lay petals for each laav', label: 'Invitation: an Anand Karaj', eachWait: 1500,
    steps: [[50, 'glow'], [500, 'shower']], nameAt: 1100, leaveAt: 4900, bits: { n: 24, cls: 'akPetal' } },
  music: { mood: 'devotional' },
  titles: { countdown: 'Until the first laav', events: 'The morning', family: 'Our families', venue: 'The Gurdwara', info: 'At the Gurdwara', rsvp: 'Will you sit with us?', closing: 'With folded hands' },
  demo: {
    cover: { partnerA: 'Harleen Kaur', partnerB: 'Gurveer Singh', heading: 'The Anand Karaj of', message: '', date: '2027-11-28', time: '10:00', city: 'Patiala, Punjab' },
    invite: { blessing: 'ੴ ਸਤਿਗੁਰ ਪ੍ਰਸਾਦਿ ॥', greeting: 'Waheguru Ji Ka Khalsa, Waheguru Ji Ki Fateh', hosts: 'Sdn. Manjit Kaur & S. Balwinder Singh Sandhu (demo)', request: 'With Waheguru’s grace, we request your presence at the Anand Karaj of our daughter', message: 'Please come and sit in the sangat, listen to the four laavan with us and give the couple your blessings.', connector: '&' },
    events: [['Milni & tea', '08:30', '09:45', 'The two families meet at the gate with ardas and garlands. Tea and breakfast follow.', 'Punjabi suits, pagri or a covered head'], ['Anand Karaj', '10:00', '11:45', 'Kirtan, the four laavan, Anand Sahib, ardas and hukamnama. Karah prasad is given to all.'], ['Guru ka langar', '12:00', '14:00', 'We sit in one line and eat together. Seva is open to everyone.'], ['Doli', '14:30', '15:15', 'We send Harleen to her new home with rice, songs and a few tears.']],
    family: { brideTitle: 'Daughter of', brideFamily: 'Sdn. Manjit Kaur & S. Balwinder Singh Sandhu, Patiala', groomTitle: 'Son of', groomFamily: 'Sdn. Paramjit Kaur & S. Jaswant Singh Grewal, Ludhiana', message: '' },
    venue: ['Gurdwara Sahib, Model Town (demo)', 'Model Town, Patiala, Punjab', 'Parking gate on the park side (demo)'],
    info: [['dress', 'Cover your head', 'Scarves are kept at the entrance if you need one.'], ['etiquette', 'Shoes', 'Leave them at the jora ghar and wash your hands and feet.'], ['info', 'Please do not carry', 'No tobacco or alcohol, on you or before you come.'], ['accessible', 'Seating', 'We sit on the floor. Benches are kept at the back for elders.']],
    rsvp: 'Tell us how many will come, so that the langar sevadars can plan.', deadline: '2027-11-18', closing: ['With folded hands', 'Your presence in the sangat is our blessing. Please come on time for the first laav.', 'The Sandhu and Grewal families']
  }
});
export default config;
