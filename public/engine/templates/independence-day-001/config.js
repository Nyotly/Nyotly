import { design } from '../../kit.js';
// Independence Day: the guest rolls ink over wooden type and prints the poster (own.js); doves lift off over the rooftops.
// By design no National Flag, Ashoka chakra or State Emblem is drawn (paid product). The hosts hoist their own flag; the page only gives the time.
// Art: scripts/art/d_independence_day.py and puja_pieces.py. 15 August 2027 is a Sunday: the 81st Independence Day, 80 years after 1947.
export const config = design({
  id: 'independence-day-001', name: 'Pandrah August', occasion: 'festivals', for: ['independence-day'], titleSuffix: 'Independence Day invitation',
  words: { name: 'Society, school or host name', sub: 'Line below (e.g. invites you to the flag hoisting)', date: 'Independence Day date', time: 'Flag hoisting time' },
  card: { opens: 'Ink the type, print the poster', style: 'Modern', palette: 'light',
    summary: 'An Independence Day invitation that guests print themselves: they roll ink over wooden letters, the paper goes down, and the poster comes up with your name.',
    features: ['Poster that guests print', 'Doves over the rooftops', 'A telegram for the invitation', 'Radio tuned from 1947 to today', 'The morning, hoisted card by card', 'Photos pasted on the wall', 'A dove that shows the way', 'Morning paper with your notes', 'Guest’s name set in type', 'One word in ten scripts'] },
  fonts: ['Big Shoulders Display:wght@700;800', 'Work Sans:wght@400;600;700', 'Tiro Devanagari Hindi', 'Noto Sans Tamil:wght@700', 'Noto Sans Bengali:wght@700', 'Noto Sans Gurmukhi:wght@700', 'Noto Sans Telugu:wght@700', 'Noto Sans Gujarati:wght@700', 'Noto Sans Kannada:wght@700', 'Noto Sans Malayalam:wght@700', 'Noto Sans Oriya:wght@700', 'Noto Naskh Arabic:wght@700'],
  palette: { paper: '#FBF8F1', saffron: '#FF8A3D', green: '#1F7A4A', navy: '#0A0A7A', sky: '#7C89C9' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-29T22:57:00Z',
  opening: { kickerHi: 'स्वतंत्रता दिवस', kicker: 'The type is set', sayKick: 'Independence Day at', prompt: 'Roll the ink down', label: 'Invitation: Independence Day flag hoisting' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'Last August', items: [{ photo: 'asset:photo', caption: 'Block C, front row' }, { photo: 'asset:kids', caption: 'After the play' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' }
};
export default config;
