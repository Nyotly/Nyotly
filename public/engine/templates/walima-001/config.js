import { design } from '../../kit.js';
// Walima: a table laid at night in Lucknow, modelled in 3D (scripts/art/dawat3d). The guest lifts the lid of the deg and the steam opens the invitation;
// every part of the page after it is a part of the meal. "Dawat-e-Walima" is written in Urdu. No figures.
// Demo date: Sunday 5 December 2027, the evening after a nikah on Saturday 4 December (Rajab 1449; clear of Ramzan and Muharram).
export const config = design({
  id: 'walima-001', name: 'Dastarkhwan', occasion: 'wedding', wedding: true, price: 999, for: ['walima'], titleSuffix: 'Walima invitation',
  card: { opens: 'Lift the lid of the deg', style: 'Traditional', palette: 'royal',
    summary: 'A walima invitation served like a dinner. Guests lift the lid off a copper deg of biryani, pour two glasses of sherbet and take your programme out of a tandoor.',
    features: ['A 3D deg of biryani guests open by hand', 'A dastarkhwan that unrolls with your words', 'Two glasses of sherbet for the couple', 'Your programme on naan from the tandoor', 'A jar with a pistachio for every day', 'Your story in the layers of a biryani', 'Both families at their own round tables', 'A lantern-lit lane to the venue', 'Guest RSVP that lays a plate for everyone', 'Dawat-e-Walima in Urdu', 'Elegant music'] },
  fonts: ['Forum', 'Figtree:wght@400;500;600;700', 'Noto Nastaliq Urdu:wght@400;600'],
  palette: { aubergine: '#2B1230', plum: '#5D2A61', pistachio: '#D5E2B4', brass: '#E3B55E', rose: '#D3607A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T00:40:00Z', blessingLang: 'ur',
  live: true,
  order: ['cover', 'invite', 'couple', 'events', 'countdown', 'story', 'gallery', 'family', 'venue', 'stay', 'info', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  opening: { type: 'own', kickerHi: 'دعوتِ ولیمہ', kicker: 'Dinner is ready', prompt: 'Lift the lid', label: 'Invitation: a walima' },
  music: { mood: 'elegant', optIn: true },
  titles: { countdown: 'The deg opens in', events: 'Fresh from the tandoor', family: 'Two tables', venue: 'The lane to the haveli', info: 'The spice box', rsvp: 'How many plates?', closing: 'We will keep it warm' },
  demo: {
    cover: { partnerA: 'Areeba', partnerB: 'Danish', heading: 'The walima of', message: '', date: '2027-12-05', time: '19:30', city: 'Lucknow, Uttar Pradesh' },
    invite: { blessing: 'دعوتِ ولیمہ', greeting: 'Assalamu alaikum', hosts: 'Rubina & Khalid Mirza', request: 'request the pleasure of your company at the walima of their son and daughter-in-law', message: 'Bring your family and a good appetite. We will sit together at the dastarkhwan, the old way, with tables for anyone who prefers a chair.', connector: 'and' },
    events: [['Sherbet & welcome', '19:30', '20:15', 'Meet the couple in the courtyard. Rose sherbet and Kashmiri chai are poured.', 'Festive, with warm layers'], ['The dastarkhwan', '20:15', '22:00', 'Dum biryani, galouti kabab, korma and sheermal. A full vegetarian spread is laid too.'], ['Kheer & paan', '22:00', '22:45', 'Something sweet, and a dua for the couple before you go.']],
    family: { brideTitle: 'Areeba’s family', brideFamily: 'Shabana & Waseem Khan, Kanpur', groomTitle: 'Danish’s family', groomFamily: 'Rubina & Khalid Mirza, Lucknow', message: '' },
    venue: ['Mirza Haveli', 'Kaiserbagh, Lucknow, Uttar Pradesh', 'Lane beside the old clock shop'],
    info: [['food', 'Food', 'All meat is halal. Vegetarian dishes are cooked separately.'], ['accessible', 'Seating', 'Floor seating and tables. Family and ladies’ areas are marked.'], ['weather', 'The evening', 'The courtyard is cool in December. Please bring a shawl.'], ['parking', 'Parking', 'At the school ground, two minutes away.'], ['gift', 'Gifts', 'Your duas are our gift.']],
    rsvp: 'The cooks begin on Friday, so please reply by Wednesday.', deadline: '2027-12-01', closing: ['We will keep it warm', 'Come hungry and stay for the chai.', 'The Mirza family']
  }
});
// the parts of an evening that the short form above has no words for
Object.assign(config.demo, {
  couple: { show: true, title: 'Rose and saffron', nameA: 'Areeba', bioA: 'Tastes everything twice, for science.', workA: 'Pharmacist', nameB: 'Danish', bioB: 'Will drive an hour for the right kabab.', workB: 'Civil engineer' },
  story: { show: true, title: 'A slow recipe', intro: 'It took four years on a low flame.', milestones: [
    { title: 'First, the masala', when: 'Eid, 2023', text: 'Two families, one table, and a long argument about cloves.', photo: '' },
    { title: 'Then the rice', when: '2024', text: 'He sent her the last packet from his nani’s kitchen, with instructions.', photo: '' },
    { title: 'Mint and onions', when: '2025', text: 'She changed the recipe. He told nobody, and asked for more.', photo: '' },
    { title: 'Saffron, and the seal', when: 'Spring 2027', text: 'Both mothers tasted it, and said yes.', photo: '' } ], coupleMessage: 'Now it only needs guests.' },
  gallery: { show: true, title: 'Before dinner', items: [{ photo: 'asset:photo-lane', caption: 'The old lane' }, { photo: 'asset:photo-table', caption: 'The table, just before eight' }, { photo: 'asset:photo-spice', caption: 'Nani’s spice box' }] },
  contacts: { show: true, title: 'Ask us', items: [{ name: 'Faisal', role: 'Travel and rooms', phone: '+91 98765 43210' }] },
  faq: { show: true, title: 'Questions', items: [{ q: 'Is there vegetarian food?', a: 'A whole spread of it, cooked in its own kitchen.' }, { q: 'Can we bring the children?', a: 'Please do. Kheer is served early for them.' }] }
});
config.demo.family.members = [{ name: 'Zubaida', relation: 'Areeba’s nani', side: 'bride' }, { name: 'Faisal', relation: 'Areeba’s brother', side: 'bride' }, { name: 'Sana', relation: 'Areeba’s sister', side: 'bride' }, { name: 'Iqbal', relation: 'Danish’s dada', side: 'groom' }, { name: 'Hina', relation: 'Danish’s sister', side: 'groom' }, { name: 'Omar', relation: 'Danish’s brother', side: 'groom' }];
config.assets = { 'photo-lane': { alt: 'Old houses in a lane at night', w: 1400, h: 868 }, 'photo-table': { alt: 'Lanterns, a copper deg and plates of food', w: 1600, h: 900 }, 'photo-spice': { alt: 'A round spice box with seven bowls', w: 1100, h: 1100 } };
export default config;
