// The look this design had until 2026-12-30T10:37:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Silver jubilee: a peacock brooch in Cuttack tarkasi, the silver filigree of Odisha (GI tag, March 2024). One tap and the tail
// opens from the middle outwards, twenty-five feathers for twenty-five years. Art: scripts/art/d_silver_jubilee.py.
// Odia line: ରଜତ ଜୟନ୍ତୀ (Rajata Jayanti, silver jubilee). Demo date: Saturday 11 December 2027 (free choice).
export const config = design({
  id: 'silver-jubilee-001', name: 'Tarkasi Peacock', occasion: 'anniversary', for: ['silver-jubilee'], titleSuffix: 'Silver jubilee invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Celebration date', time: 'Start time' },
  card: { opens: 'Tap to open the tail', style: 'Luxury', palette: 'dark',
    summary: 'A silver jubilee invitation in Cuttack filigree: guests tap and a silver peacock opens its tail, twenty-five feathers for twenty-five years.',
    features: ['Peacock tail opening, 25 feathers', 'Original tarkasi silver artwork', 'Evening programme', 'Countdown to the celebration', 'Venue with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Bellefair', 'Mulish:wght@400;600;700', 'Noto Serif Oriya:wght@500'],
  palette: { aubergine: '#2B1A33', silver: '#DDE4EE', steel: '#7C95BF', plum: '#4A3358', white: '#F4F6FA' },
  look: { foot: 'wide', cover: 'frame', cards: 'list', count: 'line', info: 'grid' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'tap', kickerHi: 'ରଜତ ଜୟନ୍ତୀ', kickerLang: 'or', kicker: 'Silver jubilee', sayKick: 'Twenty-five years of', prompt: 'Tap the silver peacock', label: 'Invitation: a silver jubilee',
    steps: [[80, 'fan'], [1500, 'shine']], nameAt: 1800, leaveAt: 5200, bits: { n: 18, cls: 'sjDust' } },
  music: { mood: 'elegant' }, blessingLang: 'or',
  titles: { countdown: 'The evening begins in', events: 'The evening', venue: 'Where we meet', info: 'Good to know', rsvp: 'Will you join us?' },
  demo: {
    cover: { partnerA: 'Sasmita', partnerB: 'Debashish', subtitle: 'celebrate twenty-five years of marriage', heading: 'Silver jubilee', message: 'Married in Cuttack in 2002. Still sharing one newspaper and one umbrella.', date: '2027-12-11', time: '18:30', city: 'Cuttack, Odisha' },
    invite: { blessing: 'ରଜତ ଜୟନ୍ତୀ', greeting: 'Dear family and friends', hosts: 'Ankita & Soumya Mohanty', request: 'invite you to the silver jubilee of our parents', message: 'They will tell you not to make a fuss. Please come and help us make one.', connector: '&' },
    events: [['Welcome & photographs', '18:30', '19:15', 'Their wedding album is on the first table. Find yourself in it.', 'Silver, grey or deep blue'], ['Odissi recital', '19:30', '20:10', 'Three short pieces by Bou’s own students.'], ['Garlands & dinner', '20:15', '22:30', 'They exchange garlands once more, then dinner: dahi bara, dalma, chhena poda and more.']],
    venue: ['Mahanadi Hall', 'Ring Road, Cuttack, Odisha', 'Facing the river, near the old fort gate'],
    info: [['gift', 'Gifts', 'Your blessings are enough. No boxed gifts, please.'], ['food', 'Food', 'Separate vegetarian counters without onion and garlic.'], ['parking', 'Parking', 'Inside the compound, from the river side gate.'], ['accessible', 'Elders', 'A ramp and front seats are kept for grandparents.']],
    rsvp: 'Please tell us how many of you will come, so that nobody eats late.', deadline: '2027-12-01', closing: ['Come, sit with us', 'You have been part of these twenty-five years. The evening is for you too.', 'Ankita & Soumya']
  }
});
export default config;
