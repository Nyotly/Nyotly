import { design } from '../../kit.js';
// Bachelorette party: one mirror ball in a pink satin room. The guest pulls the heart cord, the lights come on and the ball puts on heart sunglasses
// (own.js; the ball is worked out ray by ray in a shader, the photographs are scripts/art/disco3d). Demo date: Saturday 17 April 2027.
export const config = design({
  id: 'bachelorette-party-001', name: 'Pink Mirrorball', occasion: 'engagement', for: ['bachelorette-party'], titleSuffix: 'Bachelorette party invitation', single: true,
  words: { name: 'Bride’s name', sub: 'Line below the name', date: 'Party date', time: 'Start time' },
  card: { opens: 'Pull the heart cord', style: 'Playful', palette: 'festive',
    summary: 'A bachelorette party invitation: guests pull a heart cord, a real mirror ball lights a pink satin room and puts on heart sunglasses.',
    features: ['Pull-the-cord opening', 'A mirror ball that spins when it is pushed', 'An invitation that arrives as a group chat', 'The plan of the night as karaoke', 'Days counted in mirror tiles', 'Photo booth strips', 'House rules in lipstick', 'A street with one pink door', 'A dance floor that lights under your finger', 'Cheerful music'] },
  fonts: ['Bagel Fat One', 'DM Sans:wght@400;500;600;700'],
  palette: { pink: '#FF8CBE', fuchsia: '#D01C6E', chrome: '#C8D2E6', wine: '#5B0A36', white: '#FFF6FA' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Pull the cord', prompt: 'Pull the heart down', label: 'Invitation: a bachelorette party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'gallery', 'couple', 'story', 'venue', 'stay', 'info', 'family', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Not long now', events: 'How the night goes', venue: 'Find the pink door', info: 'Girl code', rsvp: 'Are you in?' },
  demo: {
    cover: { partnerA: 'Naina', subtitle: 'is getting married soon', heading: 'The bachelorette', message: 'One pink room, one long playlist and all her favourite people. Come and dance with the bride.', date: '2027-04-17', time: '18:30', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'To the girls who know all the stories', hosts: 'Simran, Tara & Joanna', request: 'invite you to a bachelorette party for', message: 'We have been planning this since the day she called us, crying happily, from the lift. Please keep the playlist a secret.' },
    events: [['Glam hour', '18:30', '19:30', 'Mirrors, glitter, hair ties and pink mocktails. Come half ready.', 'Any shade of pink'], ['Dinner & the bride quiz', '19:45', '21:15', 'How well do you know her? The loser gives the first speech.'], ['The dance floor', '21:30', '23:45', 'Two hours of songs she knows by heart. Cake at eleven.', 'Shoes you can dance in']],
    venue: ['The Pink Room', 'Indiranagar, Bengaluru, Karnataka', 'Pink door beside the bakery'],
    info: [['gift', 'One small thing', 'Bring a printed photo of you and her for the memory wall.'], ['camera', 'Photos', 'Take many. Please ask the bride before you post.'], ['food', 'Food and drinks', 'Vegetarian and Jain plates are ready. The bar has plenty without alcohol.'], ['transport', 'Going home', 'Cabs are booked from the door until 12:30 AM.']],
    rsvp: 'We are counting sunglasses, one pair each. Tell us if you are coming.', deadline: '2027-04-09', closing: ['See you under the mirror ball', 'Wear pink, bring your best song and leave your phone in your bag for one dance.', 'Simran, Tara & Joanna']
  }
});
Object.assign(config.demo, {
  gallery: { show: true, title: 'Warming up', items: [{ photo: 'asset:photo-ball', caption: 'She arrived first' }, { photo: 'asset:photo-specs', caption: 'One pair each' }, { photo: 'asset:photo-coupe', caption: 'The pink one' }, { photo: 'asset:photo-lips', caption: 'Glam hour' }, { photo: 'asset:photo-cake', caption: 'Cake at eleven' }, { photo: 'asset:photo-hearts', caption: 'For the ceiling' }] },
  faq: { title: 'Quick questions', search: false, items: [{ category: '', q: 'Does the groom know?', a: 'He knows there is a party. He does not know about the quiz.' }, { category: '', q: 'Can I bring a friend?', a: 'If she knows the bride, yes. Tell us in your reply.' }] },
  contacts: { show: true, title: 'Text the planner', items: [{ name: 'Tara', role: 'Cabs and secrets', phone: '+91 98765 43210' }] }
});
config.assets = Object.fromEntries([['ball', 'A mirror ball on pink satin'], ['specs', 'Pink heart sunglasses'], ['coupe', 'Two pink drinks with cherries'], ['lips', 'Three lipsticks in gold cases'], ['cake', 'A pink cake with candles'], ['hearts', 'Heart balloons']].map(([k, alt]) => [`photo-${k}`, { alt, w: 900, h: 900 }]));
export default config;
