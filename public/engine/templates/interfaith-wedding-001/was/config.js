// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Interfaith wedding: rust warp and teal weft on a small hand loom. The guest draws the shuttle across and two family cloths
// become one; the cover shows two rivers meeting. No religious symbol is drawn, and no ritual is assumed: the programme names a
// register, promises and family blessings, and each couple writes its own. Demo date: Saturday 20 November 2027 (outside Lent,
// Ramzan and Chaturmas, so it is easy for most families). Art: scripts/art/d_interfaith_wedding.py.
export const config = design({
  id: 'interfaith-wedding-001', name: 'Two Rivers, One Cloth', occasion: 'wedding', wedding: true, price: 999, for: ['interfaith-wedding'], titleSuffix: 'Interfaith wedding invitation',
  card: { opens: 'Weave two cloths into one', style: 'Luxury', palette: 'royal',
    summary: 'An interfaith wedding invitation with no religious symbols: guests draw a shuttle across a loom, two family cloths weave into one, and two rivers meet.',
    features: ['Pull-the-shuttle weaving opening', 'Original handloom and two-rivers artwork', 'Both families shown as equals', 'Your own ceremony, in your own words', 'Questions and answers for guests', 'Venue with Google Maps', 'Guest RSVP', 'Romantic music'] },
  fonts: ['Gloock', 'Instrument Sans:ital,wght@0,400;0,500;0,600;0,700;1,500'],
  palette: { mist: '#F4F6F1', teal: '#145B5C', rust: '#A8452A', sea: '#8CC7C0', apricot: '#E9A06C' },
  look: { foot: 'scene', cover: 'split', cards: 'path', count: 'big', info: 'grid', side: 'right' },
  live: true, acts: { leave: [200, 460, 2.6], rsvp: { cam: [200, 460, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 220, dir: 1 }, kicker: 'Two families, one cloth', sayKick: 'The wedding of', prompt: 'Pull the shuttle right', label: 'Invitation: a wedding of two families',
    steps: [[150, 'woven'], [500, 'ring']], nameAt: 1300, leaveAt: 5000, bits: { n: 18, cls: 'wvPet' } },
  music: { mood: 'romantic' },
  order: ['cover', 'invite', 'family', 'countdown', 'events', 'venue', 'info', 'faq', 'rsvp', 'closing', 'gallery', 'stay', 'contacts', 'custom'],
  titles: { countdown: 'Until the rivers meet', events: 'One afternoon together', family: 'Two families, side by side', venue: 'By the water', info: 'Good to know', faq: 'You may be wondering', rsvp: 'Will you be with us?', closing: 'Come as you are' },
  demo: {
    cover: { partnerA: 'Naina', partnerB: 'Joel', heading: 'Together with both our families', message: 'Two homes, two ways of giving thanks, and one table from now on.', date: '2027-11-20', time: '16:00', city: 'Kochi, Kerala' },
    invite: { greeting: 'Dear family and friends', hosts: 'The Menon and Kurian families (demo)', request: 'invite you, together, to the wedding of', message: 'We grew up with different festivals and the same rain. We are keeping what we love from both homes, and we would like you beside us.', connector: 'and' },
    family: { brideTitle: 'Naina’s family', brideFamily: 'Sudha & Ravi Menon\nThrissur', groomTitle: 'Joel’s family', groomFamily: 'Annie & Thomas Kurian\nKottayam', message: 'Both families are hosts. Say hello to all four parents.' },
    events: [['Tea by the river', '15:00', '15:45', 'Find a seat, meet the other side and try both grandmothers’ snacks.', 'Handloom, in any colour you love'], ['Our promises', '16:00', '16:45', 'We read our vows and sign the marriage register. One elder from each family gives a short blessing in their own words.'], ['Dinner and dancing', '17:30', '22:00', 'Sunset by the water first. Then family recipes from both homes, then songs from both playlists.']],
    venue: ['The River House (demo)', 'Fort Kochi, Kochi, Kerala', 'Beside the old boat jetty (demo)'],
    info: [['food', 'Food', 'Vegetarian and non-vegetarian food is cooked and served apart.'], ['transport', 'Getting there', 'Shuttles leave Ernakulam at 2 PM and 2:30 PM.'], ['accessible', 'Easy access', 'Ramps, front-row chairs and a quiet room are ready.'], ['kids', 'Children', 'Very welcome. There is a play corner until 8 PM.']],
    faq: { title: 'You may be wondering', search: false, items: [{ category: '', q: 'Whose ceremony will it be?', a: 'Ours. It is a simple ceremony of vows, a signed register and a blessing from each family.' }, { category: '', q: 'Do I need to take part in any prayer?', a: 'No. Please join in, or simply sit with us. Both are lovely.' }, { category: '', q: 'What about gifts?', a: 'Nothing is needed. If you wish, write us a recipe from your home.' }] },
    rsvp: 'Tell us how many of you are coming, and about any food needs.', deadline: '2027-11-06', closing: ['Come as you are', 'You have each loved one of us. Now please meet the other. We cannot wait to see you all in one room.', 'Naina & Joel']
  }
});
export default config;
