// The look this design had until 2026-12-29T22:57:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Independence Day: the guest pulls the string and a paper kite climbs over the rooftops, as it does on terraces every 15 August; doves lift off.
// By design no National Flag, Ashoka chakra or State Emblem is drawn (paid product). The hosts hoist their own flag; the page only gives the time.
// Art: scripts/art/d_independence_day.py. 15 August 2027 is a Sunday: the 81st Independence Day, 80 years after 1947.
export const config = design({
  id: 'independence-day-001', name: 'Pandrah August', occasion: 'festivals', for: ['independence-day'], titleSuffix: 'Independence Day invitation',
  words: { name: 'Society, school or host name', sub: 'Line below (e.g. invites you to the flag hoisting)', date: 'Independence Day date', time: 'Flag hoisting time' },
  card: { opens: 'Pull the string, fly the kite', style: 'Modern', palette: 'light',
    summary: 'Guests pull the string and a paper kite climbs over the rooftops. Doves lift off, petals fall, and the invitation to the morning opens.',
    features: ['Kite-flying opening', 'Original print-poster artwork', 'Hoisting, programme and breakfast timings', 'Countdown to 15 August', 'Venue with Google Maps', 'Guest RSVP', 'Uplifting music'] },
  fonts: ['Big Shoulders Display:wght@700;800', 'Work Sans:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { paper: '#FBF8F1', saffron: '#FF8A3D', green: '#1F7A4A', navy: '#0A0A7A', sky: '#7C89C9' },
  look: { foot: 'scene', cover: 'split', cards: 'list', count: 'line', info: 'list', head: 'left', side: 'right' },
  live: true, acts: { leave: [200, 420, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 230, dir: 1 }, kickerHi: 'स्वतंत्रता दिवस', kicker: '15 August 2027', sayKick: 'Independence Day at', prompt: 'Pull the string down', label: 'Invitation: Independence Day flag hoisting',
    steps: [[40, 'open'], [250, 'petals']], nameAt: 1400, leaveAt: 5000, bits: { n: 26, cls: 'id-pet' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'Until 8 in the morning', events: 'The morning', venue: 'The courtyard', info: 'Please note', rsvp: 'Will you stand with us?', closing: 'Jai Hind' },
  demo: {
    cover: { partnerA: 'Sunrise Enclave', subtitle: 'invites every home to the flag hoisting', heading: '81st Independence Day', message: 'Eighty years of a free India. One anthem, one morning, and breakfast together in the courtyard.', date: '2027-08-15', time: '08:00', city: 'Vaishali, Ghaziabad' },
    invite: { blessing: 'वन्दे मातरम्', greeting: 'Dear neighbours', hosts: 'Residents’ Welfare Association, Sunrise Enclave (demo)', request: 'invites you to Independence Day in the society courtyard', message: 'The flag will be hoisted by Smt. Kamla Rawat (demo), 84, our eldest resident. She was four years old in August 1947.' },
    events: [['Assembly', '07:40', '07:55', 'Please find your place by five to eight.', 'White, or anything simple'], ['Flag hoisting', '08:00', '08:15', 'The flag, the National Anthem and a minute of silence for those who gave their lives.'], ['Children’s programme', '08:20', '09:15', 'Songs in seven languages and a short play by the Block C children.'], ['Breakfast & kites', '09:15', '11:00', 'Poha, idli, laddus and hot chai. Then the terrace opens for kites.']],
    venue: ['Courtyard, Sunrise Enclave (demo)', 'Sector 4, Vaishali, Ghaziabad, Uttar Pradesh', 'Enter by Gate 2 (demo)'],
    info: [['etiquette', 'During the anthem', 'We all stand still, facing the flag.'], ['kids', 'Kites', 'Cotton thread only, no glass-coated manjha. It hurts birds and people.'], ['weather', 'If it rains', 'The programme moves to the club house at the same time.'], ['accessible', 'Seating', 'Chairs in front for elders. The path is step free.']],
    rsvp: 'Tell us how many are coming, so there is breakfast for everyone.', deadline: '2027-08-12', closing: ['Jai Hind', 'See you in the courtyard at twenty to eight.', 'Sunrise Enclave RWA']
  }
});
export default config;
