import { design } from '../../kit.js';
// Wedding functions: one invitation for the whole wedding. A white lake palace in Udaipur (an imagined façade, not a real hotel)
// has five jharokhas; the guest opens each one: haldi, mehendi, sangeet, pheras and reception, each in its own colour, and the
// windows shine on the lake. Art: scripts/art/d_wedding_functions.py.
// Demo dates: Friday 19 to Sunday 21 November 2027, after Dev Uthani Ekadashi (10 November); 21 November is on published 2027 vivah lists.
const ev = (name, date, start, end, venue, description, dressCode, tone) => ({ name, date, start, end, venue, description, dressCode, tone, style: 'classic' });
export const config = design({
  id: 'wedding-functions-001', name: 'Paanch Jharokhe', occasion: 'wedding', wedding: true, price: 999, for: ['wedding-functions'], titleSuffix: 'Wedding functions invitation',
  card: { opens: 'Open the five palace windows', style: 'Luxury', palette: 'royal',
    summary: 'A lake palace carved in 3D. Guests walk along it, and the shutters open on every function in its own light.',
    features: ['A 3D palace guests walk past', 'Shutters that open on every function', 'A story in coloured glass', 'The true moon of tonight and of the wedding night', 'Bamboo blinds over the couple', 'Curtains in the colours to wear', 'Photographs through a carved screen', 'A compass for the way there', 'A reply lights a window with the guest’s name'] },
  fonts: ['El Messiri:wght@400;500;600', 'Nunito Sans:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { dusk: '#4A3C82', lake: '#2F3268', peach: '#F2A28A', marble: '#F6F3FA', gold: '#C99A4A' },
  look: { foot: 'wide', cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-27T23:59:00Z',
  live: true,
  order: ['cover', 'events', 'invite', 'countdown', 'couple', 'story', 'family', 'gallery', 'venue', 'stay', 'info', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  opening: { type: 'own', kicker: 'Five windows, five functions', prompt: 'Open the shutters', label: 'Invitation: five palace windows' },
  music: { mood: 'elegant', optIn: true },
  titles: { countdown: 'Until the pheras', events: 'Five functions', venue: 'Two addresses', family: 'With our families', info: 'For your trip', rsvp: 'Which functions will you join?' },
  demo: {
    cover: { partnerA: 'Devika', partnerB: 'Samar', heading: 'Together with their families', message: 'Three days by the lake. Come for one function or stay for all five.', date: '2027-11-21', time: '17:15', city: 'Udaipur, Rajasthan' },
    invite: { blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family and friends', hosts: 'Rekha & Mahendra Bhandari', request: 'invite you to the wedding celebrations of their daughter', message: 'Every function has its own colour, its own place and its own menu. All the details are below.', connector: 'weds' },
    events: { show: true, title: 'Five functions', layout: 'spotlight', timer: 'none', items: [
      ev('Haldi', '2027-11-19', '10:00', '12:00', 'Bhandari Bagh', 'Fresh haldi, flower petals and a nashta of kachori and jalebi.', 'Yellow, and nothing precious', 'haldi'),
      ev('Mehendi', '2027-11-19', '16:00', '19:00', 'Bhandari Bagh', 'Four mehendi artists, chaat counters and folk songs in the garden.', 'Shades of green', 'mehendi'),
      ev('Sangeet', '2027-11-20', '19:30', '23:30', 'Lake terrace', 'Both families dance first. Then the floor is yours.', 'Violet, mirror work, dancing shoes', 'sangeet'),
      ev('Pheras', '2027-11-21', '17:15', '19:15', 'Lake terrace', 'The baraat arrives by boat at quarter past four, and the varmala follows. The pheras begin at dusk.', 'Red, pink and safas', 'wedding'),
      ev('Reception', '2027-11-21', '20:30', '23:30', 'Durbar lawn', 'Dinner under the chandeliers, and a toast with warm kesar doodh.', 'Formal, midnight blue or silver', 'reception')] },
    venue: { show: true, title: 'Two addresses', showMap: true, locations: [{ label: 'Haldi and mehendi', name: 'Bhandari Bagh', address: 'Fatehpura, Udaipur, Rajasthan', landmark: 'Near the Fateh Sagar gate', mapsUrl: '' }, { label: 'Other functions', name: 'Paanch Jharokha Palace', address: 'Lake Pichola, Udaipur, Rajasthan', landmark: 'Boats leave from our own jetty', mapsUrl: '' }], note: '' },
    gallery: { show: true, title: 'Through the screen', items: [{ photo: 'asset:photo-palace', caption: 'The house, finished' }, { photo: 'asset:photo-candle', caption: 'Table twelve' }, { photo: 'asset:photo-laughing', caption: 'After the ladder' }, { photo: 'asset:photo-courtyard', caption: 'Any Sunday' }] },
    contacts: { show: true, title: 'Ask us', items: [{ name: 'Nikhil', role: 'Boats and rooms', phone: '+91 98765 43210' }] },
    faq: { show: true, title: 'Questions', items: [{ q: 'Can I come for one function only?', a: 'Of course. Choose the ones you can make when you reply.' }, { q: 'Is there a boat late at night?', a: 'Yes, until the last guest has left.' }] },
    family: { title: 'With our families', brideTitle: 'Devika’s family', brideFamily: 'Rekha & Mahendra Bhandari, Udaipur', groomTitle: 'Samar’s family', groomFamily: 'Alka & Sunil Kothari, Indore', members: [{ name: 'Hansa Bhandari', relation: 'Grandmother of the bride', side: 'bride' }, { name: 'Nikhil', relation: 'Brother of the bride', side: 'bride' }, { name: 'Ratan Kothari', relation: 'Grandfather of the groom', side: 'groom' }, { name: 'Pari', relation: 'Sister of the groom', side: 'groom' }] },
    info: [['stay', 'Stay', 'Rooms are kept for you from 18 to 22 November.'], ['transport', 'Boats and cars', 'Boats leave the jetty every twenty minutes.'], ['weather', 'November nights', 'Days are warm. Bring a shawl for the lake after sunset.'], ['food', 'Food', 'All meals are vegetarian, with a Jain counter.']],
    rsvp: 'Tell us how many of you are coming, so that nobody misses a boat.', deadline: '2027-10-25', closing: ['See you by the lake', 'Five windows are open and there is a place for you at every one.', 'The Bhandaris & the Kotharis']
  }
});
// the parts of a wedding that the short form above has no words for
Object.assign(config.demo, {
    couple: { show: true, title: 'Behind the blinds', nameA: 'Devika', bioA: 'She restores old houses and cannot pass a door without knocking on it.', workA: 'Conservation architect', messageA: 'Come early. The light is best at five.', nameB: 'Samar', bioB: 'He cooks for twelve when four are coming.', workB: 'Chef', messageB: 'Come hungry. Stay late.' },
    story: { show: true, title: 'Our colours', intro: '', milestones: [
      { title: 'A leaking roof', when: 'Monsoon 2022', text: 'His restaurant, her ladder. She fixed it for one lunch.', photo: '' },
      { title: 'The long lunch', when: '2022 to 2024', text: 'It turned into every Sunday.', photo: '' },
      { title: 'A house with five windows', when: 'Winter 2025', text: 'They found it together, by the lake, with no roof at all.', photo: '' },
      { title: 'A key in the dal', when: 'May 2027', text: 'He hid it there. She nearly swallowed it.', photo: '' } ], coupleMessage: 'Every window is open now.' }
});
const P = (alt) => ({ alt, w: 1400, h: 933 });
config.assets = { 'photo-candle': P('The couple by candlelight'), 'photo-courtyard': P('In the courtyard'), 'photo-laughing': P('Laughing together'), 'photo-palace': P('In the old hall') };
export default config;
