import { design } from '../../kit.js';
// Wedding cocktail: a coupe tower on a roof (own.js; renders: scripts/art/tower3d; ice: scripts/art/tower3d/ice.py). No drink or brand is named, a zero-proof bar is offered, and nobody drives home after a drink.
// Demo date: Saturday 4 December 2027, the evening before the wedding (a cocktail party has no fixed calendar date).
export const config = design({
  id: 'wedding-cocktail-001', name: 'Coupe Tower', occasion: 'engagement', for: ['wedding-cocktail'], titleSuffix: 'Wedding cocktail invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Cocktail date', time: 'Start time' },
  card: { opens: 'Hold to pour', style: 'Luxury', palette: 'dark',
    summary: 'A wedding cocktail invitation: guests hold to pour, a tower of twenty glasses fills storey by storey, and the evening waits inside frozen in clear ice.',
    features: ['A coupe tower your guests pour', 'Your evening frozen in clear ice', 'Two names, one jigger to turn', 'The days left, made of bubbles', 'Photographs that slide down the bar', 'A shaker full of notes', 'A street that lights up on the way', 'A glass set for every guest', 'Zero-proof friendly wording', 'Elegant music'] },
  fonts: ['Federo', 'Red Hat Display:wght@500;600;700;800;900'],
  palette: { bottle: '#063832', velvet: '#0B4A3B', brass: '#F3C878', poured: '#EDB04E', cream: '#FBF3E0' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'The roof is open', prompt: 'Hold to pour', label: 'Invitation: a wedding cocktail evening' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'events', 'couple', 'countdown', 'gallery', 'info', 'story', 'venue', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Still chilling for', events: 'The evening', venue: 'Take the lift up', info: 'Before you arrive', rsvp: 'Shall we set your glass?', closing: 'Until the toast' },
  demo: {
    cover: { partnerA: 'Rohini', partnerB: 'Zubin', subtitle: 'invite you to cocktails before the wedding', heading: 'One rooftop, one evening', message: 'Good music, small plates and a tower of glasses.', date: '2027-12-04', time: '19:30', city: 'Mumbai, Maharashtra' },
    invite: { greeting: 'Dear friends', hosts: 'The Nairs & the Batliwalas', request: 'would love your company at the cocktail evening of', message: 'The ceremonies begin the next morning. This evening is for old friends, slow songs and stories that only you can tell.', connector: '&' },
    events: [['Arrival & first pour', '19:30', '20:30', 'A live jazz trio, small plates and the coupe tower at eight.', 'Black tie with a touch of emerald'], ['Toasts', '20:30', '21:00', 'Two short speeches. Two, we promise.'], ['Supper & dancing', '21:00', '23:45', 'Parsi and Malabar plates, then dancing indoors in the terrace lounge.']],
    venue: ['The Meridian Terrace', 'Marine Lines, Mumbai, Maharashtra', 'Lift to the 21st floor'],
    info: [['info', 'Zero-proof bar', 'Every drink has a version without alcohol. Just ask.'], ['etiquette', 'Adults only', 'This evening is for grown-ups. We will see the little ones at the wedding.'], ['transport', 'Getting home', 'If you drink, please do not drive. Cabs and drivers wait at the lift lobby.'], ['weather', 'Outdoors', 'The terrace is breezy after ten. Carry a wrap.']],
    rsvp: 'We are counting glasses. Please let us know by the end of November.', deadline: '2027-11-28', closing: ['Until the toast', 'Come thirsty for good company. We will keep a glass for you.', 'Rohini & Zubin']
  }
});
Object.assign(config.demo, {
  couple: { show: true, title: 'Equal measures', nameA: 'Rohini', bioA: 'Sour first, sweet once you know her.', workA: 'Marine biologist', hobbiesA: 'Winning at rummy, denying it', nameB: 'Zubin', bioB: 'Smooth. Slightly nutty. Keeps very well.', workB: 'Restores old gramophones', hobbiesB: 'Dancing before the music starts' },
  gallery: { show: true, title: 'On the bar', items: [{ photo: 'asset:photo-pour', caption: 'Rehearsal, third attempt' }, { photo: 'asset:photo-cherry', caption: 'Hers has the cherry' }, { photo: 'asset:photo-bar', caption: 'Zubin counted five. There were five.' }] },
  faq: { title: 'You may ask', search: false, items: [{ category: '', q: 'I do not drink. Will I be bored?', a: 'Not for a minute. The zero-proof list is longer than the other one.' }, { category: '', q: 'Must I wear emerald?', a: 'No. One small green thing makes Rohini happy.' }] },
  contacts: { show: true, title: 'Ask us', items: [{ name: 'Freny', role: 'Tables and cabs', phone: '+91 98765 43210' }] }
});
config.assets = { 'photo-pour': { alt: 'A golden drink poured into the top glass of a tower', w: 1000, h: 1000 }, 'photo-cherry': { alt: 'A coupe with a cherry on a marble bar', w: 1000, h: 1000 }, 'photo-bar': { alt: 'Five coupes in a row on a marble bar', w: 1000, h: 1000 } };
export default config;
