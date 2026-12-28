import { design } from '../../kit.js';
// Sangeet: colour powder on the skin of a dholak. Every beat throws it up and it lands as something new (own.js; art: scripts/art/dholak3d). Nothing
// sounds until it is touched. Demo date: Friday 19 February 2027, the evening before the wedding (a sangeet has no fixed calendar date).
export const config = design({
  id: 'sangeet-001', name: 'Dholak & Peacock', occasion: 'engagement', for: ['sangeet'], titleSuffix: 'Sangeet invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Sangeet date', time: 'Start time' },
  card: { opens: 'Beat the dholak three times', style: 'Luxury', palette: 'royal',
    summary: 'A sangeet invitation in colour powder: guests beat a dholak, the powder leaps and lands as a peacock, and every part of the evening has a rhythm they can play.',
    features: ['Play-the-dholak opening', 'Colour powder that leaps to every beat', 'A rhythm for every part of the evening', 'The days left, thrown on a drum', 'Two families, two noise meters', 'Photographs in a peacock fan', 'Ankle bells that ring for the notes', 'The way there on a plucked string', 'Song requests with the reply', 'A dance floor full of colour'] },
  fonts: ['Rozha One', 'Hind:wght@400;600;700'],
  palette: { plum: '#4B0B3A', magenta: '#D81E72', peacock: '#0A5A62', bulb: '#FFD166', saffron: '#FF7A3A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Beat the drum three times', prompt: 'Tap the dholak', label: 'Invitation: a sangeet evening' },
  music: { mood: 'festive', optIn: true },
  order: ['cover', 'events', 'invite', 'countdown', 'gallery', 'family', 'couple', 'story', 'info', 'venue', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Until the first beat', events: 'The running order', venue: 'Find the stage', info: 'Before you dance', rsvp: 'Will you take the floor?' },
  demo: {
    cover: { partnerA: 'Simran', partnerB: 'Kunal', subtitle: 'are having their sangeet', heading: 'An evening of song and dance', message: 'Both families have been rehearsing in secret. Come and see who remembers the steps.', date: '2027-02-19', time: '19:00', city: 'Chandigarh' },
    invite: { greeting: 'Dear family and friends', hosts: 'The Ahluwalias & the Mehras', request: 'invite you to the sangeet of', message: 'We begin the old way, with a dholak, a steel spoon and our aunties’ wedding songs. The dance floor opens after dinner.', connector: '&' },
    events: [['Dholak & family songs', '19:00', '20:00', 'Suhaag for the bride and ghodiyan for the groom, led by both grandmothers. Song sheets on every chair.', 'Peacock blue, magenta or gold'], ['The family performances', '20:00', '21:15', 'Six dances, one duet and a surprise from the cousins.'], ['Dinner & open floor', '21:15', '23:30', 'Live counters and kulfi. From ten the DJ plays indoors, in the garden hall.']],
    venue: ['Mor Bagh Lawns', 'Sector 26, Chandigarh', 'Opposite the plant nursery'],
    info: [['dress', 'What to wear', 'Anything you can spin in. Bring flat shoes for later.'], ['food', 'Dinner', 'Vegetarian and non-vegetarian counters are separate.'], ['kids', 'Children', 'A mehendi corner and quiet room are open all evening.'], ['transport', 'Going home', 'Shared cabs leave the main gate every half hour from 10 PM.']],
    rsvp: 'Tell us you are coming, and name the one song that gets you dancing.', deadline: '2027-02-10', closing: ['See you on the dance floor', 'No perfect steps needed. Only you, and a little noise.', 'Simran & Kunal']
  }
});
Object.assign(config.demo, {
  family: { show: true, title: 'Whose side is louder?', brideTitle: 'Simran’s side', brideFamily: 'The Ahluwalias of Chandigarh', groomTitle: 'Kunal’s side', groomFamily: 'The Mehras of Ludhiana', message: '', members: [{ name: 'Nani ji', relation: 'opens with a suhaag', side: 'bride' }, { name: 'Jasmine', relation: 'has the playlist', side: 'bride' }, { name: 'Dadi ji', relation: 'sings a ghodi', side: 'groom' }, { name: 'Veer', relation: 'cannot dance, will dance', side: 'groom' }] },
  gallery: { show: true, title: 'Rehearsals', items: [{ photo: 'asset:photo-dhol', caption: 'Nani ji’s own dholak' }, { photo: 'asset:photo-bells', caption: 'A hundred bells, two ankles' }, { photo: 'asset:photo-floor', caption: 'For the end of the evening' }] },
  faq: { title: 'Before you ask', search: false, items: [{ category: '', q: 'I cannot dance. May I still come?', a: 'Yes. We need people to clap, loudly.' }, { category: '', q: 'Can we surprise them with a song?', a: 'Please do. Tell Jasmine before the 15th and she will find you a slot.' }] },
  contacts: { show: true, title: 'Ask us', items: [{ name: 'Jasmine', role: 'Songs and performances', phone: '+91 98765 43210' }] }
});
config.assets = { 'photo-dhol': { alt: 'A dholak and marigolds on pink silk', w: 1200, h: 1200 }, 'photo-bells': { alt: 'Rows of brass ankle bells', w: 1200, h: 1200 }, 'photo-floor': { alt: 'Brass bowls of colour powder', w: 1200, h: 1200 } };
export default config;
