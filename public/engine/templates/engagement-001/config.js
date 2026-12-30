import { design } from '../../kit.js';
// Two Ribbons: an engagement tied shut with two satin ribbons, drawn as real cloth (own.js, ribbon.js). Demo date: Sunday 14 February 2027 (a weekend and
// Valentine's Day; not tied to a ritual date).
export const config = design({
  id: 'engagement-001', name: 'Two Ribbons', occasion: 'engagement', for: ['engagement'], titleSuffix: 'Engagement invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Engagement date', time: 'Welcome time' },
  card: { opens: 'Undo the bow', style: 'Modern', palette: 'pastel',
    summary: 'An engagement invitation tied shut with two satin ribbons, one for each family. Guests undo the bow, and later cut a ribbon to say yes.',
    features: ['A satin bow that really comes undone', 'Ribbons that curl in the wind over your names', 'The evening wound on spools', 'A tape that measures the days', 'Two rosettes to spin', 'Photographs under a ribbon board', 'Notes behind press studs', 'The way there on a folded ribbon', 'Scissors that cut the ribbon on a yes', 'Romantic music'] },
  fonts: ['Syne:wght@600;700;800', 'Outfit:wght@400;500;600;700'],
  palette: { tomato: '#E63C29', lilac: '#BC99F4', butter: '#FFF0B5', plum: '#35183F', paper: '#FFFBEC' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T02:59:00Z',
  live: true,
  opening: { type: 'own', kicker: 'It only takes one pull', prompt: 'Pull an end of the bow', label: 'Invitation: an engagement' },
  music: { mood: 'romantic', optIn: true },
  order: ['cover', 'invite', 'events', 'couple', 'countdown', 'gallery', 'story', 'info', 'family', 'venue', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Not long now', events: 'The evening', venue: 'The way there', info: 'Before you come', rsvp: 'Will you be with us?' },
  demo: {
    cover: { partnerA: 'Tanvi', partnerB: 'Nikhil', subtitle: 'are getting engaged', heading: 'With love from both our families', message: 'Two families, two ribbons, one knot. Come and see us tie it.', date: '2027-02-14', time: '17:30', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'Dear family and friends', hosts: 'The Kulkarnis & the Hegdes', request: 'invite you to the engagement of', message: 'They met over a wrong coffee order and have shared one table since. Please join us as they exchange rings.', connector: '&' },
    events: [['Welcome drinks', '17:30', '18:30', 'Kokum coolers, filter coffee and time to find your cousins.', 'Soft pastels or linen'], ['Ring exchange', '18:45', '19:15', 'A short blessing from our grandparents, then the rings.'], ['Dinner in the garden', '19:30', '22:30', 'Long tables, acoustic songs and dishes from both homes.']],
    venue: ['The Olive Courtyard', 'Whitefield, Bengaluru, Karnataka', 'Second gate after the lake'],
    info: [['dress', 'What to wear', 'Soft colours suit the garden. Flat shoes are kinder on the grass.'], ['food', 'Food', 'Vegetarian and non-vegetarian counters are kept apart. Tell us about allergies.'], ['gift', 'Gifts', 'Your blessings are enough. Please bring yourselves.'], ['parking', 'Parking', 'Free valet parking at the main gate from 5 PM.']],
    rsvp: 'We are setting the long tables, so a quick reply helps us.', deadline: '2027-02-05', closing: ['See you in the garden', 'Thank you for being part of our story so far. We cannot wait to hug you.', 'Tanvi & Nikhil']
  }
});
Object.assign(config.demo, {
  couple: { show: true, title: 'Pull one, get both', nameA: 'Tanvi', bioA: 'Keeps every receipt, every ticket and every grudge.', workA: 'Museum curator', nameB: 'Nikhil', bioB: 'Will drive two hours for a good dosa.', workB: 'Sound engineer' },
  story: { show: true, title: 'How it got tied', milestones: [{ date: 'August 2023', title: 'The wrong coffee', text: 'Hers had sugar. His had her name on it.' }, { date: '2024', title: 'The right one', text: 'He learnt the order. She pretended not to notice.' }, { date: 'October 2026', title: 'A box on the table', text: 'She undid the bow very, very slowly.' }] },
  gallery: { show: true, title: 'Bow practice', items: [{ photo: 'asset:photo-bow', caption: 'Attempt nineteen' }, { photo: 'asset:photo-twist', caption: 'Attempt four' }, { photo: 'asset:photo-curl', caption: 'Attempt one' }] },
  faq: { title: 'You may ask', search: false, items: [{ category: '', q: 'Is this the wedding?', a: 'Not yet. This is the promise. The wedding is in winter.' }, { category: '', q: 'May we bring the children?', a: 'Yes. There is a lawn, and an uncle who does magic.' }] },
  contacts: { show: true, title: 'Ask us', items: [{ name: 'Shruti', role: 'Guests and travel', phone: '+91 98765 43210' }] }
});
config.assets = { 'photo-bow': { alt: 'A bow in red and lilac satin', w: 1200, h: 1500 }, 'photo-twist': { alt: 'Two satin ribbons twisted together', w: 1200, h: 1500 }, 'photo-curl': { alt: 'Curled ends of red and lilac ribbon', w: 1200, h: 1500 } };
export default config;
