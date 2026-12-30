// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Durga Puja in Bengal: the guest beats two dhaks and lights the dhunuchi; the smoke rises, the autumn clouds part and Ma's face
// appears in her white shola crown. Art: scripts/art/d_durga_puja.py.
// Durga Puja 2027 (Drik Panchang, Kolkata): Shashthi Tue 5 October, Saptami Wed 6, Ashtami Thu 7, Sandhi Puja early Fri 8,
// Navami Fri 8 / Sat 9, Dashami with sindoor khela Sun 10 October. Printed Bengali almanacs may shift Ashtami by a day.
export const config = design({
  id: 'durga-puja-001', name: 'Dhak in the Kash Field', occasion: 'puja', for: ['durga-puja'], titleSuffix: 'Durga Puja invitation',
  words: { name: 'Family, club or committee name', sub: 'Line below (e.g. invites you to barir pujo)', date: 'First day (e.g. Shashthi)', time: 'Bodhon time' },
  card: { opens: 'Beat the dhaks, light the dhunuchi', style: 'Traditional', palette: 'light',
    summary: 'A Bengali Durga Puja invitation: guests beat two dhaks and light the dhunuchi, the smoke rises, the clouds part and Ma’s face appears.',
    features: ['Two dhaks and a dhunuchi to touch', 'Original face of Ma in a white shola crown', 'Shashthi to Dashami programme', 'Bhog and pushpanjali details', 'Countdown', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Tiro Bangla', 'Hind Siliguri:wght@400;500;600;700'],
  palette: { cloud: '#F6FBFE', sharat: '#1F6FA8', alta: '#B8102B', kash: '#E9E4E6', shiuli: '#F0701E' },
  look: { foot: 'scene', cover: 'split', cards: 'plain', count: 'round', info: 'grid', head: 'badge', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'each', kickerHi: 'শুভ শারদীয়া', kickerLang: 'bn', kicker: 'Ma is on her way', sayKick: 'Durga Puja with', prompt: 'Beat the dhak, light the dhunuchi', label: 'Invitation: Durga Puja',
    eachWait: 700, steps: [[100, 'smoke'], [900, 'part'], [1300, 'ma']], nameAt: 2600, leaveAt: 6600, bits: { n: 18, cls: 'dps' } },
  music: { mood: 'festive' },
  titles: { countdown: 'Ma arrives in', events: 'Shashthi to Dashami', venue: 'The thakurdalan', info: 'Good to know', rsvp: 'Which day will you come?' },
  demo: {
    cover: { partnerA: 'The Lahiri Family', subtitle: 'invites you to barir pujo', heading: 'Durga Puja 2027', message: 'The kash is in flower, the dhakis have come from Bankura, and the thakurdalan is painted. Come home for Pujo.', date: '2027-10-05', time: '18:30', city: 'Bhowanipore, Kolkata' },
    invite: { blessing: 'শ্রীশ্রী দুর্গা সহায়', greeting: 'Dear family, friends and para', hosts: 'Sharmila & Dipankar Lahiri (demo)', request: 'invite you to five days of Pujo with', message: 'Our Ma is an ekchala protima in daker saaj, made in the same courtyard every year. There is always one more plate for bhog.' },
    events: [['Shashthi: Bodhon', '18:30', '20:30', 'Ma’s face is unveiled and the first dhak is beaten.'], ['Ashtami: Pushpanjali & bhog', '09:00', '14:00', 'Anjali in three batches. Then khichuri, labra, chutney and payesh.', 'White and red', '2027-10-07'], ['Dhunuchi naach', '19:30', '21:30', 'After the sandhya aarti. Bring courage and flat shoes.', '', '2027-10-07'], ['Dashami: Sindoor khela', '10:00', '13:00', 'Boron, sindoor khela and mishti before the visarjan.', '', '2027-10-10']],
    venue: ['Lahiri Bari (demo)', 'Bhowanipore, Kolkata, West Bengal', 'The red house with green shutters (demo)'],
    info: [['food', 'Bhog', 'Served from half past twelve on Saptami, Ashtami and Navami. No onion or garlic.'], ['clock', 'Sandhi Puja', 'Very early on Friday 8 October. 108 lamps. Please be seated by six.'], ['transport', 'Coming by metro', 'Netaji Bhavan station, then five minutes on foot.'], ['accessible', 'Elders', 'Chairs near the front. One step at the gate, and hands to help.']],
    rsvp: 'Tell us the day in your message, so the bhog is enough for all.', deadline: '2027-10-02', closing: ['Bolo Durga Mai ki, jai!', 'May Ma keep your home safe and full of noise. See you in the thakurdalan.', 'The Lahiris']
  }
});
export default config;
