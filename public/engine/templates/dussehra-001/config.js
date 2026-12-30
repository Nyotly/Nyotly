import { design } from '../../kit.js';
// Dussehra (Vijayadashami): the evening of Ravan Dahan. Ravan, Kumbhkaran and Meghnad stand on the maidan as paper effigies.
// The guest draws the bow and aims; where the arrow strikes, the effigy catches fire and fireworks open over the crowd
// (own.js). Ten heads: one large, four on one side, five on the other, as effigy makers build them.
// Art: scripts/art/d_dussehra.py and puja_pieces.py. Dussehra 2027: Saturday 9 October (Drik Panchang, Prokerala).
export const config = design({
  id: 'dussehra-001', name: 'The Tenth Evening', occasion: 'festivals', for: ['dussehra'], titleSuffix: 'Dussehra invitation',
  words: { name: 'Family, society or committee name', sub: 'Line below (e.g. invites you to Ravan Dahan)', date: 'Dussehra date', time: 'Gathering starts at' },
  card: { opens: 'Aim the arrow and let go', style: 'Traditional', palette: 'dark',
    summary: 'A Dussehra invitation: your guest pulls the bow, aims and lets go. Where the arrow strikes, the paper Ravan catches fire, and fireworks go up over the crowd.',
    features: ['A bow that really aims', 'Fire that spreads from the arrow', 'Fireworks to send up', 'Letter pinned by an arrow', 'Days on Ravan’s shield', 'Programme as mela stalls', 'Photos in a big wheel', 'Guest’s name in sparkler light', 'Ten faults to knock down'] },
  fonts: ['Yatra One', 'Hind:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { sand: '#FFE8D0', flame: '#B53A0C', black: '#1A0A10', sun: '#FFC24A', red: '#C4211F' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T00:36:00Z',
  opening: { kickerHi: 'विजयादशमी', kicker: 'One arrow, ten heads', sayKick: 'Watch good win with', prompt: 'Pull the string down, let go', label: 'Invitation: Dussehra and Ravan Dahan' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until Ravan falls', events: 'Order of the evening', venue: 'The maidan', info: 'Before you come', rsvp: 'Shall we save you a place?' },
  demo: {
    cover: { partnerA: 'Gomti Vihar Residents', subtitle: 'invite you to Ravan Dahan on the maidan', heading: 'Vijayadashami 2027', message: 'Our own Ramlila, a forty-foot Ravan made by the colony’s children, and one very loud minute after sunset.', date: '2027-10-09', time: '17:00', city: 'Lucknow, Uttar Pradesh' },
    invite: { blessing: '॥ जय श्री राम ॥', greeting: 'Dear families of the colony', hosts: 'The Ramlila Committee, Gomti Vihar (demo)', request: 'invite you to celebrate the victory of Shri Ram', message: 'For three weeks our children have cut, pasted and painted ten heads. Come and clap for them before the arrow flies.' },
    events: [['The fair opens', '17:00', '18:00', 'Swings, chaat, bows and gadas for the little ones.'], ['Last scene of the Ramlila', '18:00', '19:00', 'Ram and Ravan meet. Our actors are your neighbours.', 'Anything festive, cotton is best'], ['Ravan Dahan', '19:00', '19:30', 'The arrow, the fire and ten minutes of fireworks.'], ['Aarti & prasad', '19:30', '20:30', 'Ram ji’s aarti, then hot jalebi and kachori.']],
    venue: ['Gomti Vihar Maidan (demo)', 'Gomti Nagar, Lucknow, Uttar Pradesh', 'Gate 2, beside the water tank (demo)'],
    info: [['info', 'Stand safe', 'Please stay behind the rope. The effigy falls to the north.'], ['etiquette', 'Little ones', 'It gets loud. Carry cotton for small ears.'], ['weather', 'Clean air', 'We use green crackers only, for ten minutes.'], ['parking', 'Parking', 'School ground, two minutes on foot.']],
    rsvp: 'Tell us how many are coming, so there is jalebi for all.', deadline: '2027-10-06', closing: ['Happy Dussehra', 'May the good in your home win every day, not only today.', 'Gomti Vihar Residents']
  }
});
config.demo.gallery = { show: true, title: 'Last year on the maidan', items: [{ photo: 'asset:kids', caption: 'Our youngest archers' }, { photo: 'asset:photo', caption: 'Before the last scene' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' },
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' }
};
export default config;
