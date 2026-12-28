import { design } from '../../kit.js';
// Buddhist wedding: a Navayana (Ambedkarite) wedding in Maharashtra. One white thread runs through the whole invitation and bends itself into every
// drawing (own.js; art: scripts/art/bodhi3d). It ends as the Dhamma wheel with eight spokes. No image of the Buddha is drawn. Order used: Buddha
// Vandana with Trisharan and Panchsheel, the couple's vows and garlands, Mangal Sutta, then lunch. Families change it to their own vidhi.
// Demo date: Sunday 28 November 2027 (keeps clear of 6 December, Mahaparinirvan Din).
export const config = design({
  id: 'buddhist-wedding-001', name: 'Two Bodhi Leaves', occasion: 'wedding', wedding: true, price: 999, for: ['buddhist-wedding'], titleSuffix: 'Buddhist wedding invitation',
  card: { opens: 'Pull the white thread', style: 'Luxury', palette: 'light',
    summary: 'A Buddhist wedding invitation drawn with one white thread: guests pull it, two bodhi leaves unfold, and the same thread becomes a candle, a garland, a book, a train and the eight-spoked wheel.',
    features: ['Pull the white thread opening', 'Two bodhi leaves that swing on a real string', 'One thread redraws itself for every part of the day', 'Days, hours and seconds in the thread’s handwriting', 'Your story, bent out of the same line', 'Family names as knots you can pluck', 'Photographs in parcels that come undone', 'The way there, drawn stop by stop', 'A reply that ties the knot', 'Calm, romantic music'] },
  fonts: ['Forum', 'Mukta:wght@500;600;700', 'Tiro Devanagari Marathi'],
  palette: { white: '#F6FAFD', sky: '#BFD9EC', blue: '#27517F', leaf: '#2C5F4B', saffron: '#F39A2E' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T01:08:00Z', blessingLang: 'mr',
  live: true,
  opening: { type: 'own', kickerHi: 'नमो बुद्धाय', kicker: 'One thread, two lives', prompt: 'Pull the thread', label: 'Invitation: a Buddhist wedding' },
  music: { mood: 'romantic', optIn: true },
  order: ['cover', 'invite', 'couple', 'story', 'events', 'countdown', 'family', 'gallery', 'venue', 'stay', 'info', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Until the vandana', events: 'The morning', family: 'Our two families', venue: 'Where we gather', info: 'Before you come', rsvp: 'Will you be with us?', closing: 'Bhavatu Sabba Mangalam' },
  demo: {
    cover: { partnerA: 'Pradnya', partnerB: 'Siddhant', heading: 'With both our families', message: 'We begin our life together with the Trisharan, the Panchsheel and all of you around us.', date: '2027-11-28', time: '10:30', city: 'Nagpur, Maharashtra' },
    invite: { blessing: 'नमो बुद्धाय · जय भीम', greeting: 'Dear family and friends', hosts: 'Sangita & Milind Meshram · Vaishali & Anand Gajbhiye', request: 'invite you to the mangal parinay of', message: 'They met in a library queue, both holding the same book. Come and sit with us while they make their promises to each other.', connector: 'and' },
    events: [['Buddha Vandana', '10:30', '11:00', 'Candles and flowers are offered. Then we recite the Trisharan and the Panchsheel together.', 'White or soft colours'], ['Vows and garlands', '11:00', '11:45', 'The couple speak their vows as equals and exchange garlands. The Mangal Sutta follows, and you shower them with flowers.'], ['Lunch with the families', '12:00', '15:00', 'A Vidarbha vegetarian lunch, served at long tables.']],
    family: { brideTitle: 'Pradnya’s family', brideFamily: 'Sangita & Milind Meshram, Nagpur', groomTitle: 'Siddhant’s family', groomFamily: 'Vaishali & Anand Gajbhiye, Amravati' },
    venue: ['Bodhivan Hall', 'Laxmi Nagar, Nagpur, Maharashtra', 'Opposite the public library'],
    info: [['gift', 'Instead of gifts', 'Please bring a book. All of them go to a village library.'], ['etiquette', 'During the vandana', 'Please sit quietly and keep phones on silent.'], ['food', 'Food', 'Lunch is vegetarian. Mild food is ready for children.'], ['parking', 'Parking', 'In the school ground next door, from 9:30 AM.']],
    rsvp: 'Tell us how many of you will sit down to lunch.', deadline: '2027-11-18', closing: ['Bhavatu Sabba Mangalam', 'May all be well and happy. Thank you for beginning this life with us.', 'Pradnya & Siddhant']
  }
});
// the parts of a wedding that the short form above has no words for
Object.assign(config.demo, {
  couple: { show: true, title: 'Two leaves', nameA: 'Pradnya', bioA: 'Reads the last page first. Denies it.', workA: 'Librarian', nameB: 'Siddhant', bioB: 'Has renewed one book eleven times.', workB: 'Civil rights lawyer' },
  story: { show: true, title: 'One line', intro: '', milestones: [
    { title: 'The same book', when: 'October 2022', text: 'One copy, two hands, and a very patient library queue.', photo: '' },
    { title: 'The first rain', when: 'June 2023', text: 'He had an umbrella. He pretended it was large enough.', photo: '' },
    { title: 'The night train', when: '2025', text: 'Nagpur to Amravati, to meet his mother. She brought mangoes.', photo: '' },
    { title: 'A promise', when: 'April 2027', text: 'No speech. They asked each other at the same time.', photo: '' } ], coupleMessage: 'The same thread, all the way.' },
  gallery: { show: true, title: 'Parcels', items: [{ photo: 'asset:photo-leaf', caption: 'From the tree by the hall' }, { photo: 'asset:photo-books', caption: 'The book gifts have begun' }, { photo: 'asset:photo-lamps', caption: 'Practising for the vandana' }] },
  faq: { title: 'You may ask', search: false, items: [{ category: '', q: 'I am not Buddhist. May I join the vandana?', a: 'Yes. You may join in, or sit quietly with us. Both are welcome.' }, { category: '', q: 'What should I wear?', a: 'White or soft colours, and shoes that come off easily.' }] },
  contacts: { show: true, title: 'Ask us', items: [{ name: 'Kabir', role: 'Travel and stay', phone: '+91 98765 43210' }] }
});
config.demo.family.members = [{ name: 'Shantabai', relation: 'Pradnya’s grandmother', side: 'bride' }, { name: 'Kabir', relation: 'Pradnya’s brother', side: 'bride' }, { name: 'Yashwant', relation: 'Siddhant’s grandfather', side: 'groom' }, { name: 'Maitri', relation: 'Siddhant’s sister', side: 'groom' }];
config.assets = { 'photo-leaf': { alt: 'Two bodhi leaves on a white thread', w: 1200, h: 900 }, 'photo-books': { alt: 'A stack of books tied with white thread', w: 1200, h: 900 }, 'photo-lamps': { alt: 'White candles and white flowers', w: 1200, h: 900 } };
export default config;
