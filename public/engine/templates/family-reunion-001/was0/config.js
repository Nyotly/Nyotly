// The look this design had until 2026-12-30T02:51:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Family reunion: a patchwork tree with five little houses, one for each branch of the family. The guest lights every window;
// then one string of lights joins the houses and the door in the trunk opens. The cover is the finished family quilt.
// Art: scripts/art/d_family_reunion.py. Demo dates: Saturday 18 and Sunday 19 December 2027 (chosen freely).
export const config = design({
  id: 'family-reunion-001', name: 'Every Window Lit', occasion: 'baby-shower', for: ['family-reunion'], titleSuffix: 'Family reunion invitation',
  words: { name: 'Family name', sub: 'Line below (e.g. four generations, one roof)', date: 'Reunion date', time: 'Arrival time' },
  card: { opens: 'Light all five windows', style: 'Playful', palette: 'dark',
    summary: 'A family reunion invitation: guests light five little houses in a patchwork tree, a string of lights joins them, and the weekend plan opens.',
    features: ['Five-windows opening', 'Original patchwork tree and family quilt', 'Two-day programme', 'Countdown to the reunion', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Grandstander:wght@600;700', 'Hind:wght@400;600;700'],
  palette: { forest: '#1D3B2F', brick: '#B5482E', mustard: '#EDB548', leaf: '#6FA355', linen: '#FBF0D9' },
  look: { foot: 'scene', cover: 'poster', cards: 'tag', count: 'big', info: 'notes' },
  live: true, acts: { leave: [200, 460, 2.4], rsvp: { cam: [200, 520, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'One tree, many branches', sayKick: 'Coming home', prompt: 'Light every window', label: 'Invitation: a family reunion',
    steps: [[100, 'one'], [450, 'two'], [800, 'three'], [1200, 'door']], nameAt: 1500, bits: { n: 18, cls: 'fr-bits' } },
  music: { mood: 'cheerful' },
  blessingLang: 'en',
  titles: { countdown: 'Until we are all home', events: 'The weekend', venue: 'The old house', info: 'Before you pack', rsvp: 'How many from your branch?' },
  demo: {
    cover: { partnerA: 'The Borthakur Family', subtitle: 'Four generations, one roof', heading: 'The family reunion', message: 'It has been six years since we all sat on one veranda. Come home for a weekend, and stay as long as the food lasts.', date: '2027-12-18', time: '11:00', city: 'Jorhat, Assam' },
    invite: { blessing: 'Every branch, one tree', greeting: 'Dear brothers, sisters, cousins and children', hosts: 'Labanya & Dipen Borthakur (demo)', request: 'call you all home for the reunion of', message: 'Five branches of us now live in nine cities. The old house has aired its rooms, and the badminton net is up.' },
    events: [['Arrive and settle in', '11:00', '13:30', 'Tea on the veranda, then a long lunch with masor tenga (sour fish curry), joha rice and vegetarian dishes.'], ['Stories by the fire', '18:00', '21:00', 'Aita tells how the house was built. Bring one old photograph and its story.', 'Something warm'], ['The big family photo', '10:00', '11:00', 'All four generations on the front steps, tallest at the back.', 'A bit of brick red', '2027-12-19']],
    venue: ['Borthakur house (demo)', 'Near the tea garden road, Jorhat, Assam', 'The green gate after the pond (demo)'],
    info: [['stay', 'Beds for all', 'Rooms in the house and next door. Tell us who snores.'], ['transport', 'Getting here', 'We will meet flights and trains in Jorhat.'], ['weather', 'Pack warm', 'December evenings are cold. Bring a shawl.'], ['essentials', 'Bring along', 'Old photographs, letters and family recipes.']],
    rsvp: 'Add everyone in your household, including the smallest ones.', deadline: '2027-11-30', closing: ['The lights are on for you', 'If you remember a cousin we have missed, please pass this on.', 'Labanya & Dipen']
  }
});
export default config;
