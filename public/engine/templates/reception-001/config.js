import { design } from '../../kit.js';
// Wedding reception: crystal, sapphire and silver. The chandelier is a 3D model lit one ring at a time (scripts/art/chandelier3d).
// Demo date: Sunday 21 November 2027, two evenings after the wedding (a reception has no ritual muhurat).
export const config = design({
  id: 'reception-001', name: 'Orchid Palace', occasion: 'wedding', wedding: true, price: 999, for: ['reception'], titleSuffix: 'Wedding reception invitation',
  card: { opens: 'Slide the chandelier alight', style: 'Luxury', palette: 'royal',
    summary: 'A wedding reception in crystal: your guest lights a 3D chandelier ring by ring, plays the programme on a piano, and finds their own name on a card at the table.',
    features: ['A 3D crystal chandelier guests light by hand', 'The couple in a revolving door', 'Your programme on piano keys', 'Your story as a dinner of four courses', 'A fountain that writes the days', 'Photographs through a cut glass', 'A split-flap board for the way there', 'A place card with every guest’s name', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Poiret One', 'Jost:wght@400;500;600', 'Tiro Devanagari Hindi'],
  palette: { ink: '#0B1636', royal: '#1F3D86', silver: '#DCE6F5', pearl: '#F1F5FB', orchid: '#7C6BC4' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-27T23:10:00Z', first: '2026-12-25T21:08:00Z',
  live: true,
  order: ['cover', 'invite', 'couple', 'events', 'countdown', 'story', 'gallery', 'family', 'venue', 'stay', 'info', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  opening: { type: 'own', kicker: 'Turn up the lights', prompt: 'Slide the lights up', label: 'Invitation: a wedding reception' },
  music: { mood: 'elegant', optIn: true },
  titles: { countdown: 'The evening begins in', events: 'The evening', family: 'With our families', venue: 'The palace', info: 'For our guests', rsvp: 'May we expect you?', closing: 'With love and thanks' },
  demo: {
    cover: { partnerA: 'Sravani', partnerB: 'Karthik', heading: 'The wedding reception of', message: '', date: '2027-11-21', time: '19:00', city: 'Hyderabad, Telangana' },
    invite: { greeting: 'Dear family and friends', hosts: 'Smt. Padma & Sri Raghava Rao', request: 'request the pleasure of your company at the reception of', message: 'They marry on Friday, 19 November, with our elders beside them. Please join us on Sunday to bless them and share dinner.', connector: 'and' },
    events: [['Arrival of the couple', '19:00', '19:30', 'Doors open at half past six; please be seated by seven. The nadaswaram will tell you they are here.', 'Silk, bandhgala or evening formals'], ['Blessings & photographs', '19:30', '21:00', 'Come up to the stage at any time. A string quartet plays in the gallery.'], ['Dinner in the long hall', '20:00', '22:30', 'Hyderabadi, Telangana and Andhra dishes, with a separate vegetarian hall.']],
    family: { brideTitle: 'Daughter of', brideFamily: 'Smt. Lakshmi & Sri Venkat Reddy, Warangal', groomTitle: 'Son of', groomFamily: 'Smt. Padma & Sri Raghava Rao, Hyderabad', message: '' },
    venue: ['Neelam Mahal', 'Banjara Hills, Hyderabad, Telangana', 'Main gate beside the clock tower'],
    info: [['parking', 'Arriving by car', 'Valets meet you at the porch from 6:30 PM.'], ['accessible', 'Step-free entry', 'The east door has a ramp and a lift. Wheelchairs are ready.'], ['camera', 'Photographs', 'Take as many as you like. We will share the album link later.'], ['gift', 'Gifts', 'Your presence is our gift. We request no boxed gifts.']],
    rsvp: 'Kindly reply so that we can seat your family together.', deadline: '2027-11-12', closing: ['With love and thanks', 'Your blessings brought us here. We look forward to greeting you at the door.', 'Sravani & Karthik']
  }
});
// the parts of an evening that the short form above has no words for
Object.assign(config.demo, {
  couple: { show: true, title: 'Making an entrance', nameA: 'Sravani', bioA: 'Plays the veena, and knows every waiter by name.', workA: 'Cardiologist', nameB: 'Karthik', bioB: 'Has practised one dance step since August.', workB: 'Bridge engineer' },
  story: { show: true, title: 'Four courses', intro: 'Dinner took them five years. Lift a cover.', milestones: [
    { title: 'Two spoons', when: 'To begin, 2022', text: 'One dessert, one crowded café in Jubilee Hills, and no other table.', photo: '' },
    { title: 'Too much salt', when: 'Then, 2023', text: 'He cooked. She finished the plate anyway.', photo: '' },
    { title: 'Biryani, twice', when: 'The main, 2025', text: 'Her mother served him a second helping. That was the answer.', photo: '' },
    { title: 'Something sweet', when: 'And last, March 2027', text: 'The ring came with the qubani ka meetha.', photo: '' } ], coupleMessage: 'Now we would like to feed you.' },
  gallery: { show: true, title: 'Through crystal', items: [{ photo: 'asset:photo-candle', caption: 'By candlelight' }, { photo: 'asset:photo-palace', caption: 'The long hall' }, { photo: 'asset:photo-laughing', caption: 'That dance step' }, { photo: 'asset:photo-courtyard', caption: 'Before the lamps' }] },
  contacts: { show: true, title: 'Ask us', items: [{ name: 'Aditya', role: 'Cars and rooms', phone: '+91 98765 43210' }] },
  faq: { show: true, title: 'Questions', items: [{ q: 'Can I come only for dinner?', a: 'Yes. Dinner is served from eight, and we would still love a photograph with you.' }, { q: 'Are children welcome?', a: 'Very. There is a small hall with games, and someone to watch over it.' }] }
});
config.demo.family.members = [{ name: 'Smt. Annapurna', relation: 'Grandmother of the bride', side: 'bride' }, { name: 'Aditya', relation: 'Brother of the bride', side: 'bride' }, { name: 'Sri Narayana', relation: 'Grandfather of the groom', side: 'groom' }, { name: 'Harika', relation: 'Sister of the groom', side: 'groom' }];
const P = (alt) => ({ alt, w: 1400, h: 933 });
config.assets = { 'photo-candle': P('The couple by candlelight'), 'photo-courtyard': P('In the courtyard'), 'photo-laughing': P('Laughing together'), 'photo-palace': P('In the old hall') };
export default config;
