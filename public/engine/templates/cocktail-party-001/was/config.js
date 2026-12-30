// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Cocktail party: a seventies home bar in tangerine and teal. The guest shakes the steel shaker, it tips a sunset-coloured drink
// into the glass and a striped sun comes up behind it. Art: scripts/art/d_cocktail_party.py. Demo date: Saturday 24 April 2027 (free choice, clear of Ramzan, Maha Shivaratri and Chaitra Navratri; sunset in Goa is about 6:45 PM).
// Goa's legal drinking age is 21; the text only says "legal age", so hosts elsewhere need not change it.
export const config = design({
  id: 'cocktail-party-001', name: 'Shake Up a Sunset', occasion: 'parties', for: ['cocktail-party'], titleSuffix: 'Cocktail party invitation', single: true,
  words: { name: 'Party name or host', sub: 'Line below the name', date: 'Party date', time: 'First pour' },
  card: { opens: 'Shake the cocktail shaker', style: 'Playful', palette: 'festive',
    summary: 'A cocktail party invitation: guests shake a steel shaker, it pours a sunset drink, and a striped seventies sun rises behind the bar.',
    features: ['Shake-and-pour opening', 'Original seventies bar artwork', 'Evening plan with dress code', 'Countdown to the first pour', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Caprasimo', 'Outfit:wght@400;500;600;700'],
  palette: { teal: '#0E5C62', tangerine: '#F0702A', mustard: '#F9A72B', rust: '#C8401F', cream: '#FFF1D6' },
  look: { foot: 'scene', cover: 'split', cards: 'ticket', count: 'round', info: 'notes', side: 'right' },
  live: true, acts: { leave: [200, 480, 2.4], rsvp: { cam: [200, 480, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 260, dir: -1 }, kicker: 'The bar is open', sayKick: 'You are invited to', prompt: 'Drag up to shake', label: 'Invitation: a cocktail party',
    steps: [[60, 'tip'], [700, 'pour'], [2000, 'sun']], nameAt: 2500, leaveAt: 5900, bits: { n: 18, cls: 'cpFizz' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'First pour in', events: 'What we are pouring', venue: 'Find the bar', info: 'Before you sip', rsvp: 'Shall we chill a glass?' },
  demo: {
    cover: { partnerA: 'Citrus Hour', subtitle: 'cocktails, small plates and good company', heading: 'Rhea & Vikram open the bar', message: 'Come for one drink and stay for the records. The oranges are from the garden.', date: '2027-04-24', time: '18:30', city: 'Assagao, Goa' },
    invite: { greeting: 'Hello, you', hosts: 'Rhea & Vikram Lobo (demo)', request: 'are shaking drinks and would love you at', message: 'We found our parents’ old bar trolley, polished it for two days and now it needs guests around it.' },
    events: [['Golden hour', '18:30', '19:30', 'The house sunset cooler, with or without gin. Watch the sky from the steps.', 'Prints and big collars'], ['Shake your own', '19:30', '21:00', 'Pick a citrus, pick a herb, and make a drink for someone else.'], ['Last orders', '21:00', '22:30', 'Slow records, warm snacks and one final round.']],
    venue: ['The Lobo house (demo)', 'Assagao, Bardez, Goa', 'Teal gate after the bakery (demo)'],
    info: [['food', 'Light bites', 'Small plates all evening, not a full dinner. Half of them are vegetarian.'], ['essentials', 'No alcohol?', 'Every drink on the list has a version without it.'], ['transport', 'Going home', 'Please do not drink and drive. We will book cabs from the gate.'], ['info', 'At the bar', 'Cocktails are only for guests of legal age.']],
    rsvp: 'Tell us how many are coming, so we have enough ice.', deadline: '2027-04-19', closing: ['See you at the bar', 'Bring your loudest shirt. We will bring the oranges.', 'Rhea & Vikram']
  }
});
export default config;
