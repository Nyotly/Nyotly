import { design } from '../../kit.js';
// Roka: a phulkari that the guest sews (own.js, stitch.js), with a shagun thaal, motichoor ladoos and a coin (scripts/art/thaal3d). The coin is not legal
// tender and shows no emblem. Demo date: Sunday 28 February 2027 (a weekend; not a claim about a muhurat).
export const config = design({
  id: 'roka-001', name: 'Shagun Da Thaal', occasion: 'engagement', for: ['roka'], titleSuffix: 'Roka invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Roka date', time: 'Welcome time' },
  card: { opens: 'Sew the phulkari', style: 'Traditional', palette: 'festive',
    summary: 'A Punjabi roka invitation on a phulkari that guests sew with a finger. The silk catches the light as they scroll, and a yes drops a coin on the shagun thaal.',
    features: ['A phulkari sewn by the guest', 'Silk that changes with the light', 'The day in three embroidered pictures', 'Your initials filled in silk', 'A heap of ladoos, one for each day', 'Photographs in embroidery hoops', 'Notes in shagun envelopes', 'A needle that sews the way to the house', 'A coin on the thaal for every yes', 'Cheerful music'] },
  fonts: ['Paytone One', 'Mukta Mahee:wght@500;700'],
  palette: { maroon: '#8B0F35', khaddar: '#FBF1DC', mustard: '#F6B733', leaf: '#0F5B3E', ink: '#4A0A24' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z', blessingLang: 'pa',
  live: true,
  opening: { type: 'own', kickerHi: 'ਰੋਕਾ', kickerLang: 'pa', kicker: 'Lay the first stitch', prompt: 'Sew with your finger', label: 'Invitation: a roka ceremony' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'events', 'couple', 'countdown', 'gallery', 'info', 'story', 'family', 'venue', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Till the dhol starts', events: 'The day', venue: 'Come home', info: 'Good to know', rsvp: 'Tussi aa rahe ho?' },
  demo: {
    cover: { partnerA: 'Kritika', partnerB: 'Sahil', subtitle: 'are officially taken', heading: 'Our families have said yes', message: 'The rishta is fixed and the ladoos are ordered. Come and give them your blessings.', date: '2027-02-28', time: '11:00', city: 'Amritsar, Punjab' },
    invite: { blessing: 'ਵਧਾਈਆਂ', greeting: 'Dear family and friends', hosts: 'The Khannas & the Malhotras', request: 'invite you to the roka of', message: 'It is a small ceremony at home with a big lunch after it. Elders will do the tilak and give the shagun, and the rest of us will dance.', connector: 'te' },
    events: [['Chai and welcome', '11:00', '11:45', 'Kulcha, chana and hot chai in the front garden, with a dholi at the gate.', 'Bright Indian wear'], ['Tilak and shagun', '11:45', '12:45', 'Both families give the shagun, and Kritika receives her phulkari chunni.'], ['Lunch and dhol', '13:00', '16:00', 'Sarson da saag, makki di roti, and dhol until the last guest sits down.']],
    venue: ['Khanna home', 'Ranjit Avenue, Amritsar, Punjab', 'White gate opposite the park'],
    info: [['dress', 'Dress', 'Phulkari, bandhani, anything with colour.'], ['gift', 'Shagun', 'Your blessings are enough for us.'], ['food', 'Food', 'The full lunch is vegetarian.'], ['parking', 'Parking', 'Use the park side of the road.']],
    rsvp: 'Tell us how many plates of kulcha to keep for you.', deadline: '2027-02-22', closing: ['Vadhaiyan ji vadhaiyan', 'Bring your blessings and your dancing shoes. We will keep the ladoos ready.', 'The Khannas & the Malhotras']
  }
});
Object.assign(config.demo, {
  couple: { show: true, title: 'Rishta pakka', nameA: 'Kritika', bioA: 'Says she is not hungry. Finishes your plate.', workA: 'Physiotherapist', nameB: 'Sahil', bioB: 'Has told the whole colony already.', workB: 'Runs the family dairy' },
  gallery: { show: true, title: 'Nearly ready', items: [{ photo: 'asset:photo-thaal', caption: 'Nani checked it twice' }, { photo: 'asset:photo-ladoo', caption: 'There were more' }, { photo: 'asset:photo-near', caption: 'Mauli, eleven rounds' }] },
  faq: { title: 'You may ask', search: false, items: [{ category: '', q: 'What happens at a roka?', a: 'Both families say yes in front of everyone, give the shagun and then eat.' }, { category: '', q: 'Should I bring something?', a: 'An appetite.' }] },
  contacts: { show: true, title: 'Ask us', items: [{ name: 'Parul', role: 'Guests and travel', phone: '+91 98765 43210' }] }
});
config.assets = { 'photo-thaal': { alt: 'A brass thaal with a coconut, ladoos and dry fruit', w: 1200, h: 1200 }, 'photo-ladoo': { alt: 'Motichoor ladoos in a brass bowl', w: 1200, h: 1200 }, 'photo-near': { alt: 'A coconut tied with red and yellow thread', w: 1200, h: 1200 } };
export default config;
