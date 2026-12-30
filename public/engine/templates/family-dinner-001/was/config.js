// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Family dinner: a Mysuru oota on a brass thali, on a red-oxide floor. The guest taps five waiting katoris; each hops to its place,
// then rice, happala, holige and pickle land and the thali fills the screen. Art: scripts/art/d_family_dinner.py.
// Demo date: Saturday 12 June 2027 (free choice). Dishes are Kannada home food: sambar (huli), beans palya, kosambari, majjige huli, payasa.
// ಊಟಕ್ಕೆ ಬನ್ನಿ (ootakke banni) = come and eat.
export const config = design({
  id: 'family-dinner-001', name: 'Oota at Eight', occasion: 'parties', for: ['family-dinner'], titleSuffix: 'Family dinner invitation', single: true,
  words: { name: 'Dinner name or family name', sub: 'Line below the name', date: 'Dinner date', time: 'Dinner time' },
  card: { opens: 'Fill the brass thali', style: 'Playful', palette: 'festive',
    summary: 'A family dinner invitation: guests tap five katoris onto a brass thali, the rice and holige land, and the plate is ready.',
    features: ['Fill-the-thali opening', 'Original brass and banana-leaf artwork', 'Dinner served in courses', 'Countdown to dinner', 'Home address with map', 'Food notes and allergies', 'Guest RSVP'] },
  fonts: ['Caprasimo', 'Anek Kannada:wght@400;500;600;700'],
  palette: { oxide: '#8A2519', brass: '#F3C65B', leaf: '#2F7D34', rice: '#FFFBEF', ink: '#34130D' },
  look: { foot: 'wide', cover: 'full', cards: 'panel', count: 'round', info: 'list' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 400, 2.4], rsvp: { cam: [200, 400, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'Come and eat', sayKick: 'Your plate is ready', prompt: 'Tap the five katoris', label: 'Invitation: a family dinner', eachWait: 650,
    steps: [[60, 'serve'], [900, 'near']], nameAt: 1700, leaveAt: 5200 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'The rice goes on in', events: 'What comes when', venue: 'Our kitchen', info: 'Before we cook', rsvp: 'How many plates?' },
  demo: {
    cover: { partnerA: 'Dinner at Ajji’s', subtitle: 'all of us, one Saturday night', heading: 'ಊಟಕ್ಕೆ ಬನ್ನಿ · Come and eat', message: 'Ajji is making her huli. Nobody gets away with one helping.', date: '2027-06-12', time: '19:30', city: 'Jayalakshmipuram, Mysuru' },
    invite: { blessing: 'ಊಟಕ್ಕೆ ಬನ್ನಿ', greeting: 'Dear all of you', hosts: 'Ajji, Suma & Raghavendra Bhat (demo)', request: 'want everyone at the same table for', message: 'It has been four months since we all ate together. Come early, sit on the floor or at the table, and let us serve you twice.' },
    events: [['Something hot first', '19:30', '20:00', 'Maddur vade, coconut chutney and lemon sherbet in the verandah.', 'Come in home clothes'], ['Oota on the brass plates', '20:00', '21:30', 'Kosambari, palya, huli, majjige huli, hot rice and as much ghee as Ajji decides.'], ['Holige, then stories', '21:30', '22:30', 'Holige with warm milk, filter coffee, and the old photo albums.']],
    venue: ['Bhat home, Ajji’s kitchen (demo)', 'Jayalakshmipuram, Mysuru, Karnataka', 'Green gate, brass bell. Ring it twice (demo)'],
    blessingLang: 'kn',
    info: [['food', 'All vegetarian', 'Tell us if you want no onion or garlic, or if someone cannot eat nuts.'], ['kids', 'Little ones', 'Curd rice will be ready by half past seven.'], ['accessible', 'Sitting', 'Mats on the floor, and chairs for every knee that asks.'], ['gift', 'Please bring', 'Only empty steel boxes. There will be extra.']],
    rsvp: 'Count the children too. Ajji cooks by the number.', deadline: '2027-06-09', closing: ['Come hungry', 'If you are late we will keep your plate covered.', 'Ajji, Suma & Raghavendra']
  }
});
export default config;
