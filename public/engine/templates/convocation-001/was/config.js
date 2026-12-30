// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Convocation: the university hall at dusk. The guest touches the scene, the ceremonial mace knocks three times on the stone, the
// windows light, the doors open and the academic procession walks up the carpet.
// Art: scripts/art/d_convocation.py. In Indian universities the Registrar usually leads the procession with the mace. "Satyam vada,
// dharmam chara" is from the teacher's parting advice to students, Taittiriya Upanishad 1.11.
// No fixed date in the year; the demo uses Saturday, 13 November 2027.
export const config = design({
  id: 'convocation-001', name: 'The Mace and the Hall', occasion: 'education', for: ['convocation'], titleSuffix: 'Convocation invitation',
  words: { name: 'Event or university name', sub: 'Line below (e.g. university and year)', date: 'Convocation date', time: 'Procession time' },
  card: { opens: 'Three knocks open the hall', style: 'Luxury', palette: 'dark',
    summary: 'A convocation invitation: one touch and the ceremonial mace knocks three times, the hall doors open to warm light and the robed procession walks in.',
    features: ['Ceremonial mace opening', 'Original university hall artwork', 'Order of the ceremony', 'Robe and entry instructions', 'Countdown to the procession', 'Venue with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Libre Caslon Display', 'Spectral:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { black: '#1D0A11', maroon: '#A3172E', blush: '#F3B59B', silver: '#D9D3E0', ink: '#F8ECE6' },
  look: { foot: 'scene', cover: 'split', cards: 'panel', count: 'line', info: 'list', head: 'center', side: 'right' },
  live: true, acts: { leave: [200, 450, 2.4], rsvp: { cam: [200, 450, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Please rise', sayKick: 'You are cordially invited to', prompt: 'Touch to knock', label: 'Invitation: Convocation',
    steps: [[1250, 'lit'], [1450, 'open'], [2000, 'carpet'], [2350, 'proc']], nameAt: 2700, leaveAt: 6200 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Until the procession', events: 'Order of the ceremony', venue: 'The Convocation Hall', info: 'For graduands and guests', rsvp: 'Kindly confirm your place', closing: 'The hall awaits you' },
  demo: {
    cover: { partnerA: 'The Ninth Convocation', subtitle: 'Vindhya Crest University (demo)', heading: 'Conferment of degrees 2027', message: 'The Chancellor, the Senate and the faculty request the pleasure of your company.', date: '2027-11-13', time: '16:00', city: 'Lucknow, Uttar Pradesh' },
    invite: { blessing: 'सत्यं वद । धर्मं चर ।', greeting: 'Speak the truth. Do what is right.', hosts: 'Prof. Nandini Raghuvanshi, Vice-Chancellor (demo)', request: 'cordially invites you to', message: 'Six hundred and twelve degrees, twenty-four doctorates and nine medals will be conferred. The convocation address is by Dr Kabir Lakhanpal, physicist (demo).' },
    events: [['Robing & seating', '14:30', '15:40', 'Graduands collect robes and sit by faculty. Guests use the east door.', 'Formal'], ['Academic procession', '16:00', '16:15', 'The Registrar leads with the mace. Everyone stands until the Chancellor is seated.'], ['Conferment & address', '16:15', '18:15', 'Doctorates, medals and degrees, then the convocation address and the pledge.'], ['High tea on the lawns', '18:30', '19:30', 'With the faculty and families, in front of the hall.']],
    venue: ['Convocation Hall (demo)', 'Vindhya Crest University, Gomti Nagar Extension, Lucknow', 'Enter by the Clock Gate (demo)'],
    info: [['clock', 'Be seated by 3:40 PM', 'The doors are closed during the procession.'], ['dress', 'Dress', 'Graduands: white or cream under the robe. Guests: formal or Indian wear.'], ['info', 'Entry', 'Bring this invitation and a photo ID. Two guests for each graduand.'], ['accessible', 'Easy access', 'A ramp and wheelchairs are at the east door.']],
    rsvp: 'Please confirm by the date below, so that a seat is kept in your name.', deadline: '2027-11-03', closing: ['The hall awaits you', 'We look forward to standing with you when the doors open.', 'The Registrar, Vindhya Crest University']
  }
});
export default config;
