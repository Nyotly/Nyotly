import { design } from '../../kit.js';
// Friends reunion: an auto meter with its flag up. The guest pulls the flag down, the meter counts eleven years in a second and the auto drives in with everybody in it (own.js). The friends are invented.
// Artwork: lit auto, tea, lunch, guitar and friends made by scripts/art/lit. Demo date: Saturday, 20 November 2027.
export const config = design({
  id: 'friends-reunion-001', name: 'One Auto, All of Us', occasion: 'parties', for: ['friends-reunion'], titleSuffix: 'Friends reunion invitation',
  words: { name: 'Name of your group', sub: 'Line below (e.g. back in one city after ten years)', date: 'Reunion date', time: 'Meeting time' },
  card: { opens: 'Pull the meter down', style: 'Playful', palette: 'festive',
    summary: 'A friends reunion invitation: an old auto meter with its flag up. Your guest pulls the flag down, eleven years go by in a second, and the auto drives in with everybody in it.',
    features: ['A meter flag to pull down', 'Four friends in the back window', 'Your words on a quilted seat', 'Days on the meter', 'Tea, a long lunch and a guitar', 'Photos in side mirrors', 'An auto to the green gate', 'Wheels to spin for your notes', 'The guest’s name across the windscreen', 'A back seat with room for one more'] },
  fonts: ['Lilita One', 'Hind:wght@400;500;600;700'],
  palette: { hood: '#FFC91F', green: '#0A5A32', tar: '#1B1A17', cream: '#FFF7DC', chilli: '#E4452E' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T08:11:00Z',
  opening: { kicker: 'Same auto, same argument', sayKick: 'Get in, it is', prompt: 'Pull the flag down', label: 'Invitation to a friends reunion' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The meter is running', events: 'The route', venue: 'Last stop', info: 'Before you get in', rsvp: 'Shall we keep you a seat?' },
  demo: {
    cover: { partnerA: 'The Back Seat Four', subtitle: 'in one city again, after eleven years', heading: 'Friends reunion', message: 'Same auto, same argument about who sits in the middle.', date: '2027-11-20', time: '11:00', city: 'Lajpat Nagar, New Delhi' },
    invite: { greeting: 'Oye, you too', hosts: 'Sukhmani, Tarun, Wasim & Nidhi (demo)', request: 'want you at the reunion of', message: 'Hostel friends, flatmates, and everyone who ever paid our share and never got it back. Come and collect.' },
    events: [['Tea, old stall style', '11:00', '12:30', 'Matka chai, bun maska, matthi and four kinds of gossip. Wasim is paying, he has been told.'], ['Long lunch', '13:00', '16:00', 'Chole bhature, kebabs from the lane behind, and a paneer table.'], ['One round of the city', '16:30', '18:30', 'Eight autos, three to each, leave from the green gate. One playlist, and a stop for photos.', 'Shoes you can walk in'], ['Carrom and singing', '19:00', '23:00', 'Tarun has tuned the guitar. We have asked him to stop at two songs.']],
    venue: ['Nidhi\'s terrace, 3rd floor (demo)', 'Lajpat Nagar, New Delhi', 'The green gate opposite the sabzi stall'],
    info: [['stay', 'Coming from outside', 'Three spare rooms and many mattresses. Tell Nidhi.'], ['transport', 'Metro', 'Five minutes on foot from the station.'], ['camera', 'Old photos', 'Send them by 10 November. The bad ones too.'], ['weather', 'November evenings', 'The terrace gets cold after seven. Bring a shawl.']],
    rsvp: 'Tell us how many are coming, so we can call enough autos.', deadline: '2027-11-10', closing: ['Get in, move over', 'If we have missed someone from the old gang, please pass this on.', 'The Back Seat Four']
  }
});
config.demo.gallery = { show: true, title: 'In the mirror', items: [{ photo: 'asset:nidhi', caption: 'Nidhi, always the middle seat' }, { photo: 'asset:wasim', caption: 'Wasim, still owes for the tea' }] };
config.assets = {
  nidhi: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  wasim: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
