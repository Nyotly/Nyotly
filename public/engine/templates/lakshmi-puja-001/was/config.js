// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Lakshmi Puja: small alpona footprints lead from the doorstep over lotus leaves on a night pond. The guest lights them one by one,
// always walking inward; at the end the great lotus opens around the puja ghot. No moon in the sky, so the same picture suits
// both Kojagari (full moon) and Diwali (new moon). Art: scripts/art/d_lakshmi_puja.py.
// Demo: Kojagari Lakshmi Puja 2027, night of Thursday 14 October (drikpanchang.com, officeholidays.com). Diwali Lakshmi Puja 2027: 29 October.
export const config = design({
  id: 'lakshmi-puja-001', name: 'Padma Path', occasion: 'puja', for: ['lakshmi-puja'], titleSuffix: 'Lakshmi Puja invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. welcomes Maa Lakshmi home)', date: 'Lakshmi Puja date', time: 'Puja time' },
  card: { opens: 'Light the footprints one by one', style: 'Luxury', palette: 'dark',
    summary: 'A Lakshmi Puja invitation: guests light small alpona footprints across a night pond, and a great pink lotus opens with your family’s name.',
    features: ['Footprint path opening', 'Original lotus, alpona and paddy art', 'Suits Kojagari and Diwali', 'Puja, bhog and aarti timings', 'Venue with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Yeseva One', 'Alegreya Sans:wght@400;500;700', 'Tiro Bangla', 'Tiro Devanagari Hindi'],
  palette: { night: '#072A2B', leaf: '#3E8F62', rose: '#F28BAE', deeprose: '#7E1645', gold: '#EBC257' },
  look: { foot: 'scene', cover: 'full', cards: 'path', count: 'round', info: 'list' },
  live: true, acts: { leave: [200, 360, 2.6], rsvp: { cam: [200, 420, 400], ar: 1 } },
  opening: { act: 'each', kickerHi: '॥ श्री महालक्ष्म्यै नमः ॥', kicker: 'The door is open for Maa', sayKick: 'Lakshmi Puja at home with', prompt: 'Light the footprints inward', label: 'Invitation: Lakshmi Puja at home',
    steps: [[150, 'open'], [900, 'gold']], nameAt: 1700, leaveAt: 5000, bits: { n: 18, cls: 'lkglow' } },
  music: { mood: 'devotional' },
  titles: { countdown: 'Until the lamps are lit', events: 'The evening of the puja', venue: 'Our door is open', info: 'For your visit', rsvp: 'May we expect you?' },
  demo: {
    cover: { partnerA: 'The Sanyal Family', subtitle: 'invites you for Lakshmi Puja', heading: 'Kojagari Lakshmi Puja', message: 'The alpona is drawn, the narus are rolled and the door stays open. Come and sit with us on the full moon night.', date: '2027-10-14', time: '19:00', city: 'Kolkata, West Bengal' },
    invite: { blessing: 'শুভ লক্ষ্মীপূজা', greeting: 'Dear relatives & neighbours', hosts: 'Ruma & Debashis Sanyal (demo)', request: 'invite you to the Lakshmi Puja at our home', message: 'My mother drew these footprints from the gate to the thakurghar every year. Now her granddaughters do it. Please step beside them, not on them.' },
    events: [['Puja begins', '19:00', '20:15', 'We place the ghot and the new paddy, and read the Lakshmi panchali together.'], ['Anjali & aarti', '20:15', '20:45', 'Flowers for everyone. The conch and ululu for those who know how.'], ['Bhog', '20:45', '22:30', 'Khichuri, labra, five kinds of bhaja, chutney, payesh and coconut naru.']],
    venue: ['Sanyal home (demo)', 'Jodhpur Park, Kolkata, West Bengal', 'The lane beside the lake (demo)'],
    info: [['info', 'Shoes', 'Leave them at the gate, before the alpona begins.'], ['food', 'Bhog', 'Niramish: no meat, fish, onion or garlic.'], ['gift', 'Bring', 'Only a lotus or a few flowers, if you wish.'], ['parking', 'Parking', 'Along the lake road, two minutes on foot.']],
    rsvp: 'A yes helps us cook enough khichuri.', deadline: '2027-10-11', closing: ['Come in with the light', 'May your home always have rice in the pot, a lamp at the door and people to share them with.', 'Ruma, Debashis & the girls']
  }
});
export default config;
