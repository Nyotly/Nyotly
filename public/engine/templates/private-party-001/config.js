import { design } from '../../kit.js';
// Private listening party: a turntable on oxblood leather, a record going round in silence. The guest brings the arm across and lets it down; it crackles, and the evening has a name (own.js).
// Artwork: lit pieces made by scripts/art/lit/private.py. Demo date: Saturday 3 April 2027 (free choice, after Ramzan).
export const config = design({
  id: 'private-party-001', name: 'On the List', occasion: 'parties', for: ['private-party'], titleSuffix: 'Private party invitation', single: true,
  words: { name: 'Party name or host', sub: 'Line below the name', date: 'Party date', time: 'Doors open at' },
  card: { opens: 'Lower the needle', style: 'Luxury', palette: 'dark',
    summary: 'A private party invitation for a listening night: a record already going round, in silence. Your guest brings the arm across, lowers the needle, and after the first crackle the evening begins.',
    features: ['A needle to lower by hand', 'A crate of sleeves to flip through', 'Letter in an inner sleeve', 'Days in the red on a VU meter', 'A cassette for every hour', 'Photos in gatefold sleeves', 'A friend with a record under one arm', 'Coasters to turn for your notes', 'The guest’s name on the door list', 'A record with a side B'] },
  fonts: ['Bodoni Moda:ital,opsz,wght@1,6..96,600;1,6..96,700', 'Instrument Sans:wght@400;500;600;700'],
  palette: { black: '#17060A', oxblood: '#7A1526', ember: '#F0503A', peach: '#FFB27A', brass: '#D9A45B' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T04:21:00Z',
  opening: { kicker: 'Guests by name only', sayKick: 'You are on the list for', prompt: 'Bring the arm across', label: 'Invitation: a private party' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The door opens in', events: 'Order of the night', venue: 'Which door to knock on', info: 'House rules', rsvp: 'Shall we add your name?' },
  demo: {
    cover: { partnerA: 'Side B', subtitle: 'a private listening party for thirty', heading: 'You are on the list', message: 'Old records, new cocktails and only people we really like. Please keep this link to yourself.', date: '2027-04-03', time: '20:30', city: 'Lower Parel, Mumbai' },
    invite: { greeting: 'Dear friend', hosts: 'Zoya & Kabir Merchant (demo)', request: 'have kept a chair for you at', message: 'Kabir has finally sorted his father’s record collection. We would like to hear it properly, loud and with company.' },
    events: [['Doors', '20:30', '21:15', 'Give your name, leave your bag and choose a chair.', 'Black, with one red thing'], ['First side', '21:15', '22:30', 'Four records, played from start to end. Small plates come to you.'], ['Your side', '22:30', '00:30', 'Guests pick the music. The carpet is rolled up for dancing.']],
    venue: ['The Back Room (demo)', 'Old Mill Lane, Lower Parel, Mumbai', 'Red door behind the bakery, ring once (demo)'],
    info: [['etiquette', 'Please do not forward', 'The room holds thirty. If you would like to bring someone, ask us first.'], ['camera', 'Phones away', 'No photos or posts until the last record, please.'], ['food', 'Food and drinks', 'Vegetarian small plates all evening. Good drinks without alcohol too; cocktails are for guests of legal age.'], ['transport', 'Going home', 'Please do not drink and drive. We will call you a cab, and cars can stay overnight.']],
    rsvp: 'The door has a list, so please reply with your full name.', deadline: '2027-03-29', closing: ['Knock once', 'We will be listening for you. Bring one record or one song you love.', 'Zoya & Kabir']
  }
});
config.demo.gallery = { show: true, title: 'Gatefold', items: [{ photo: 'asset:zoya', caption: 'Zoya, who chose the first side' }, { photo: 'asset:kabir', caption: 'Kabir, who alphabetised everything' }] };
config.assets = {
  zoya: { src: '/assets/nyotly-birthday/04-adults/woman-gold-lace-b.webp', alt: 'A sample photograph of a woman smiling' },
  kabir: { src: '/assets/nyotly-birthday/04-adults/man-navy-waistcoat-d.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
