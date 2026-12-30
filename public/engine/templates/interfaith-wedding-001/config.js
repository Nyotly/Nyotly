import { design } from '../../kit.js';
// Interfaith wedding: a loom in the page weaves every cloth thread by thread from the family's own words (own.js). No religious symbol is drawn, and no ritual is assumed: the programme names a
// register, promises and family blessings, and each couple writes its own. Demo date: Saturday 20 November 2027 (outside Lent,
// Ramzan and Chaturmas, so it is easy for most families).
export const config = design({
  id: 'interfaith-wedding-001', name: 'Two Rivers, One Cloth', occasion: 'wedding', wedding: true, price: 999, for: ['interfaith-wedding'], titleSuffix: 'Interfaith wedding invitation',
  card: { opens: 'Weave two cloths into one', style: 'Luxury', palette: 'royal',
    summary: 'An interfaith wedding with no religious symbols. Your guest throws the shuttle, two rivers of thread meet, and your names are woven into one cloth.',
    features: ['A working loom guests weave on', 'Your names woven, thread over thread', 'A shuttle for every part of the day', 'Two photographs woven into one cloth', 'Days left, one woven row a second', 'Both families as sewn name tapes', 'Your own ceremony, in your own words', 'Questions and answers for guests', 'Guest RSVP woven into the edge', 'Romantic music'] },
  fonts: ['Gloock', 'Instrument Sans:ital,wght@0,400;0,500;0,600;0,700;1,500'],
  palette: { mist: '#F4F6F1', teal: '#145B5C', rust: '#A8452A', sea: '#8CC7C0', apricot: '#E9A06C' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T00:40:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Two families, one cloth', prompt: 'Throw the shuttle', label: 'Invitation: a wedding of two families' },
  music: { mood: 'romantic', optIn: true },
  order: ['cover', 'invite', 'couple', 'countdown', 'events', 'story', 'family', 'gallery', 'venue', 'stay', 'info', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Until the rivers meet', events: 'One afternoon together', family: 'Two families, side by side', venue: 'By the water', info: 'Handle with care', faq: 'You may be wondering', rsvp: 'Will you be with us?', closing: 'Come as you are' },
  demo: {
    cover: { partnerA: 'Naina', partnerB: 'Joel', heading: 'Together with both our families', message: '', date: '2027-11-20', time: '16:00', city: 'Kochi, Kerala' },
    invite: { greeting: 'Dear family and friends', hosts: 'The Menon and Kurian families', request: 'invite you, together, to the wedding of', message: 'We grew up with different festivals and the same rain. We are keeping what we love from both homes, and we would like you beside us.', connector: 'and' },
    family: { brideTitle: 'Naina’s family', brideFamily: 'Sudha & Ravi Menon\nThrissur', groomTitle: 'Joel’s family', groomFamily: 'Annie & Thomas Kurian\nKottayam', message: 'Both families are hosts. Say hello to all four parents.' },
    events: [['Tea by the river', '15:00', '15:45', 'Find a seat, meet the other side and try both grandmothers’ snacks.', 'Handloom, in any colour you love'], ['Our promises', '16:00', '16:45', 'We read our vows and sign the marriage register. One elder from each family gives a short blessing in their own words.'], ['Dinner and dancing', '17:30', '22:00', 'Sunset by the water first. Then family recipes from both homes, then songs from both playlists.']],
    venue: ['The River House', 'Fort Kochi, Kochi, Kerala', 'Beside the old boat jetty'],
    info: [['food', 'Food', 'Vegetarian and non-vegetarian food is cooked and served apart.'], ['transport', 'Getting there', 'Shuttles leave Ernakulam at 2 PM and 2:30 PM.'], ['accessible', 'Easy access', 'Ramps, front-row chairs and a quiet room are ready.'], ['kids', 'Children', 'Very welcome. There is a play corner until 8 PM.']],
    faq: { title: 'You may be wondering', search: false, items: [{ category: '', q: 'Whose ceremony will it be?', a: 'Ours. It is a simple ceremony of vows, a signed register and a blessing from each family.' }, { category: '', q: 'Do I need to take part in any prayer?', a: 'No. Please join in, or simply sit with us. Both are lovely.' }, { category: '', q: 'What about gifts?', a: 'Nothing is needed. If you wish, write us a recipe from your home.' }] },
    rsvp: 'Tell us how many of you are coming, and about any food needs.', deadline: '2027-11-06', closing: ['Come as you are', 'You have each loved one of us. Now please meet the other. We cannot wait to see you all in one room.', 'Naina & Joel']
  }
});
// the parts of a wedding that the short form above has no words for
Object.assign(config.demo, {
  couple: { show: true, title: 'Stripes and checks', nameA: 'Naina', bioA: 'Grew up on temple music and terrible puns.', workA: 'River ecologist', nameB: 'Joel', bioB: 'Grew up on choir practice and his aunt’s fish curry.', workB: 'Boat builder' },
  story: { show: true, title: 'How it was made', intro: '', milestones: [
    { title: 'The last ferry', when: 'June 2022', text: 'It was raining. There was one umbrella and it was hers.', photo: '' },
    { title: 'Onam, then Christmas', when: '2023', text: 'He learned to fold the banana leaf the right way. She sang bass by mistake.', photo: '' },
    { title: 'Four parents, one table', when: '2025', text: 'The first dinner was polite. By the third they were trading recipes.', photo: '' },
    { title: 'On the water', when: 'January 2027', text: 'He built the boat. She asked the question.', photo: '' } ], coupleMessage: 'We kept the best threads from both.' },
  gallery: { show: true, title: 'Woven together', items: [{ photo: 'asset:photo-laughing', caption: 'The umbrella story, again' }, { photo: 'asset:photo-courtyard', caption: 'Dressed by two aunts' }, { photo: 'asset:photo-candle', caption: 'By candlelight' }, { photo: 'asset:photo-palace', caption: 'Both sets of parents took this one' }] },
  contacts: { show: true, title: 'Ask us', items: [{ name: 'Nikhil', role: 'Shuttles and rooms', phone: '+91 98765 43210' }] }
});
config.demo.family.members = [{ name: 'Bhavani', relation: 'Naina’s grandmother', side: 'bride' }, { name: 'Nikhil', relation: 'Naina’s brother', side: 'bride' }, { name: 'Mariamma', relation: 'Joel’s grandmother', side: 'groom' }, { name: 'Anna', relation: 'Joel’s sister', side: 'groom' }];
const P = alt => ({ alt, w: 1400, h: 933 });
config.assets = { 'photo-candle': P('The couple by candlelight'), 'photo-courtyard': P('In the courtyard'), 'photo-laughing': P('Laughing together'), 'photo-palace': P('In an old hall') };
export default config;
