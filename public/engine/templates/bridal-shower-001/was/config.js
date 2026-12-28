// The look this design had until 2026-12-28T03:45:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Bridal shower: a white cane chair under a lace veil in a sage garden. The guest lifts the veil and finds the bride's peonies.
// A daytime tea and brunch, no alcohol. Art: scripts/art/d_bridal_shower.py.
// Demo date: Saturday 6 February 2027, two weeks before the wedding (a shower has no fixed calendar date).
export const config = design({
  id: 'bridal-shower-001', name: 'Lace & Peonies', occasion: 'engagement', for: ['bridal-shower'], titleSuffix: 'Bridal shower invitation',
  words: { name: 'Bride’s first name', sub: 'Line below the name', date: 'Shower date', time: 'Start time' },
  card: { opens: 'Lift the lace veil', style: 'Floral', palette: 'pastel',
    summary: 'A garden bridal shower invitation: guests lift a lace veil from a white cane chair and find a bouquet of peonies waiting for the bride.',
    features: ['Lift-the-veil opening', 'Original peony, lace and cane artwork', 'Brunch and games programme', 'Notes for the bridesmaids’ surprises', 'Venue with Google Maps', 'Guest RSVP', 'Romantic music'] },
  fonts: ['Instrument Serif:ital@0;1', 'Karla:wght@400;600;700'],
  palette: { lace: '#FCF3F1', peony: '#A32A57', blush: '#F7B9C6', sage: '#93B08A', leaf: '#2F4A35' },
  look: { foot: 'scene', cover: 'card', cards: 'tag', count: 'round', info: 'notes' },
  live: true, acts: { leave: [200, 520, 2.6], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 220, dir: -1 }, kicker: 'A seat for the bride to be', sayKick: 'A bridal shower for', prompt: 'Lift the veil upwards', label: 'Invitation: a bridal shower',
    steps: [[100, 'lift'], [500, 'bloom']], nameAt: 1300, leaveAt: 4600, bits: { n: 20, cls: 'bsPetals' } },
  music: { mood: 'romantic' },
  titles: { countdown: 'Tea is poured in', events: 'The morning', venue: 'The garden', info: 'Little notes', rsvp: 'Shall we save you a chair?', closing: 'See you among the peonies' },
  demo: {
    cover: { partnerA: 'Naina', subtitle: 'is getting married, and we are celebrating her', heading: 'A garden bridal shower', message: 'Tea, small cakes and all the people who knew her before the ring.', date: '2027-02-06', time: '10:30', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'Dear friends, sisters and aunties', hosts: 'Ritika, Zara & Meghna, her bridesmaids (demo)', request: 'invite you to a brunch in honour of', message: 'She thinks we are meeting for coffee. Please be seated at half past ten, and keep it our secret until she walks in.' },
    events: [['Naina walks in', '10:45', '11:15', 'We hide, she finds us, everyone cries a little.', 'Blush, sage or anything floral'], ['Garden brunch', '11:15', '12:30', 'Appam and stew, finger sandwiches, macarons and rose lemonade.'], ['Games & bouquets', '12:30', '13:30', 'Tie a small bouquet to take home and guess who told which story.']],
    venue: ['The Glasshouse Garden (demo)', 'Indiranagar, Bengaluru, Karnataka', 'Green gate behind the bookshop (demo)'],
    info: [['gift', 'A page for her', 'Bring one old photograph of you two for her scrapbook.'], ['food', 'At the table', 'Eggless and vegetarian plates have a sage ribbon. Tell us about any allergy.'], ['camera', 'Photographs', 'Post them only after eleven. She checks her phone.'], ['parking', 'Parking', 'Leave cars on 12th Main so she does not spot them.']],
    rsvp: 'We are tying one bouquet for each guest, so please tell us soon.', deadline: '2027-01-30', closing: ['See you among the peonies', 'Come with a story. We have the cake and the tissues.', 'Ritika, Zara & Meghna']
  }
});
export default config;
