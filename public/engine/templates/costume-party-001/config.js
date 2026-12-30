import { design } from '../../kit.js';
// Costume party in an old garden in Panjim: a full moon with a serious face. The guest sticks a moustache on it; one eyebrow goes up and everybody arrives as somebody else (own.js). People are invented.
// Artwork: lit masks, hats, candles and puppets from scripts/art/lit; the moon and the statue are drawn in own.js. Sample date: Saturday, 11 December 2027.
export const config = design({
  id: 'costume-party-001', name: 'Moonlit Masks', occasion: 'parties', for: ['costume-party'], titleSuffix: 'Costume party invitation', single: true,
  words: { name: 'Party name or host', sub: 'Line below the name', date: 'Party date', time: 'Start time' },
  card: { opens: 'Give the moon a moustache', style: 'Playful', palette: 'dark',
    summary: 'A costume party invitation: a full moon with a very serious face. Your guest sticks a moustache on it, one eyebrow goes up, and the whole garden arrives as somebody else.',
    features: ['A moustache for the moon', 'A garden statue to dress up', 'Your words on the ace of moons', 'Days on the moon’s own face', 'Footprints, a disguised fish, a parade and masks off', 'Photos in gilt frames', 'A star lantern to the orange house', 'Painted fans for your notes', 'The guest’s name in disguise', 'A clock to push to midnight'] },
  fonts: ['Grenze Gotisch:wght@500;600;700;800', 'Figtree:wght@400;500;600;700'],
  palette: { night: '#23082F', plum: '#5C1A63', magenta: '#B52C6E', orange: '#FF8A3A', moon: '#FFDFAE' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Far too serious', sayKick: 'You are wanted, in disguise, at', prompt: 'Stick the moustache on', label: 'Invitation: a costume party' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Masks on in', events: 'By moonlight', venue: 'Find the garden', info: 'In disguise', rsvp: 'Who are you coming as?' },
  demo: {
    cover: { partnerA: 'The Moonlit Mask', subtitle: 'a costume party for grown-ups', heading: 'Lara and Neil invite you, or somebody like you', message: 'Come as a queen, a pirate or a very serious teapot. Tell no one until midnight.', date: '2027-12-11', time: '20:00', city: 'Panjim, Goa' },
    invite: { greeting: 'Dear mysterious stranger', hosts: 'Lara D’Souza & Neil Kamat', request: 'request the pleasure of not recognising you at', message: 'We open the old garden, hang the star lanterns and lock up our real names for one night.' },
    events: [['Arrivals in disguise', '20:00', '21:00', 'A welcome drink and one guess each. Do not answer to your own name.', 'Any costume, any century'], ['The long table', '21:00', '22:15', 'Prawn rissóis, mushroom xacuti, pão and warm bebinca.'], ['Parade and dance', '22:15', '23:45', 'One walk around the fountain, three prizes, and a live band. No loudspeakers after ten.'], ['Unmasking', '23:45', '00:15', 'Masks off together, under the moon.']],
    venue: ['Casa Kamat garden', 'Fontainhas, Panjim, Goa', 'The orange house with oyster-shell windows'],
    info: [['dress', 'Costume', 'Homemade beats hired. A mask alone is enough.'], ['gift', 'Spare masks', 'There is a basket at the gate if you come without one.'], ['etiquette', 'Kind costumes', 'Please do not dress up as someone’s faith or community.'], ['transport', 'Getting home', 'Cabs are booked from half past eleven. Tell us if you need one.']],
    rsvp: 'Tell us how many are coming. Keep the costume a secret.', deadline: '2027-12-05', closing: ['We will not know you', 'Follow the star lanterns to the garden gate. The moon will be nearly full.', 'Lara & Neil']
  }
});
config.demo.gallery = { show: true, title: 'Do you know them?', items: [{ photo: 'asset:lara', caption: 'Lara, last seen as a teapot' }, { photo: 'asset:neil', caption: 'Neil, who always comes as a pirate' }] };
config.assets = {
  lara: { src: '/assets/nyotly-birthday/04-adults/woman-maroon-saree-b.webp', alt: 'A sample photograph of a woman in a maroon saree' },
  neil: { src: '/assets/nyotly-birthday/04-adults/man-maroon-suit-b.webp', alt: 'A sample photograph of a man in a maroon suit' }
};
export default config;
