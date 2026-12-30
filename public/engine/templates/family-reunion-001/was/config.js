// The look this design had until 2026-12-30T11:09:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Family reunion: a patchwork tree with five little houses, one for each branch of the family. The guest lights every window;
// then one string of lights joins the houses and the door in the trunk opens. The cover is the finished family quilt.
// Art: scripts/art/d_family_reunion.py. Demo dates: Saturday 18 and Sunday 19 December 2027 (chosen freely).
export const config = design({
  id: 'family-reunion-001', name: 'Every Window Lit', occasion: 'baby-shower', for: ['family-reunion'], titleSuffix: 'Family reunion invitation',
  words: { name: 'Family name', sub: 'Line below (e.g. four generations, one roof)', date: 'Reunion date', time: 'Arrival time' },
  card: { opens: 'Push everyone into the frame', style: 'Playful', palette: 'dark',
    summary: 'A family reunion invitation: nobody fits in the photograph. Your guest pushes the relatives together from both sides until the last cousin is in, and the flash goes.',
    features: ['A family photograph to squeeze into', 'Somebody always blinks', 'An inland letter that unfolds', 'A badminton rally over the days', 'Tea poured for every hour', 'An old album with tissue paper', 'A car with everybody in it', 'Suitcases to open', 'A bed on the floor with the guest’s name', 'Feet under one quilt'] },
  fonts: ['Grandstander:wght@600;700', 'Hind:wght@400;600;700'],
  palette: { forest: '#1D3B2F', brick: '#B5482E', mustard: '#EDB548', leaf: '#6FA355', linen: '#FBF0D9' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T02:51:00Z',
  opening: { kickerHi: '', kicker: 'Nobody fits in the frame', sayKick: 'Coming home', prompt: 'Push them closer', label: 'Invitation: a family reunion' },
  blessingLang: 'en',
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until we are all home', events: 'The weekend', venue: 'The old house', info: 'Before you pack', rsvp: 'How many from your branch?' },
  demo: {
    cover: { partnerA: 'The Borthakur Family', subtitle: 'Four generations, one roof', heading: 'The family reunion', message: 'It has been six years since we all sat on one veranda. Come home for a weekend, and stay as long as the food lasts.', date: '2027-12-18', time: '11:00', city: 'Jorhat, Assam' },
    invite: { blessing: 'Every branch, one tree', greeting: 'Dear brothers, sisters, cousins and children', hosts: 'Labanya & Dipen Borthakur', request: 'call you all home for the reunion of', message: 'Five branches of us now live in nine cities. The old house has aired its rooms, and the badminton net is up.' },
    events: [['Arrive and settle in', '11:00', '13:30', 'Tea on the veranda, then a long lunch with masor tenga (sour fish curry), joha rice and vegetarian dishes.'], ['Stories by the fire', '18:00', '21:00', 'Aita tells how the house was built. Bring one old photograph and its story.', 'Something warm'], ['The big family photo', '10:00', '11:00', 'All four generations on the front steps, tallest at the back.', 'A bit of brick red', '2027-12-19']],
    venue: ['Borthakur house', 'Near the tea garden road, Jorhat, Assam', 'The green gate after the pond'],
    info: [['stay', 'Beds for all', 'Rooms in the house and next door. Tell us who snores.'], ['transport', 'Getting here', 'We will meet flights and trains in Jorhat.'], ['weather', 'Pack warm', 'December evenings are cold. Bring a shawl.'], ['essentials', 'Bring along', 'Old photographs, letters and family recipes.']],
    rsvp: 'Add everyone in your household, including the smallest ones.', deadline: '2027-11-30', closing: ['The lights are on for you', 'If you remember a cousin we have missed, please pass this on.', 'Labanya & Dipen']
  }
});
config.demo.gallery = { show: true, title: 'From the old album', items: [{ photo: 'asset:elder', caption: 'Where it all began' }, { photo: 'asset:photo', caption: 'The branch that is always late' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' },
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' }
};
export default config;
