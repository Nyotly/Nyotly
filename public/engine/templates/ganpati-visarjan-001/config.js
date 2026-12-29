import { design } from '../../kit.js';
// Ganpati Visarjan: dusk at a city beach. The guest pushes Bappa's raft of lamps out to sea and the sun goes down (own.js).
// Bappa is always whole, upright and above the water. Art: scripts/art/d_ganpati_visarjan.py and puja_pieces.py.
// Anant Chaturdashi 2027: Tuesday 14 September (Drik Panchang, Hindutone). Sunset in Mumbai that day is about 6.40 pm.
export const config = design({
  id: 'ganpati-visarjan-001', name: 'Pudhchya Varshi', occasion: 'puja', for: ['ganpati-visarjan'], titleSuffix: 'Ganpati Visarjan invitation',
  words: { name: 'Family or mandal name', sub: 'Line below (e.g. invites you to the farewell)', date: 'Visarjan date', time: 'Last aarti time' },
  card: { opens: 'Send the raft into the sunset', style: 'Modern', palette: 'dark',
    summary: 'A Ganpati Visarjan invitation: your guest strokes the water and Bappa’s raft of lamps goes out, small and bright, as the sun goes down.',
    features: ['A raft that sails into the sunset', 'Leaf lamps to send after him', 'Letter in three folds', 'Days on a setting sun', 'The walk on enamel street boards', 'Photos that float', 'A local train to the shore', 'Wrist band with the guest’s name', 'Lamps of the bay to light'] },
  fonts: ['Laila:wght@500;600;700', 'Nunito Sans:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { coral: '#E8705E', dusk: '#5A3A78', teal: '#0B5B66', sand: '#FFF1EA', gulal: '#D8286E' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'पुढच्या वर्षी लवकर या', kickerLang: 'mr', kicker: 'Until next year', sayKick: 'One last aarti with', prompt: 'Push the raft out to sea', label: 'Invitation: Ganpati Visarjan' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until we walk to the sea', events: 'How the evening goes', venue: 'Where we meet', info: 'For the walk', rsvp: 'Will you walk with us?' },
  demo: {
    cover: { partnerA: 'The Mhatre Family', subtitle: 'invites you to walk Bappa to the sea', heading: 'Ganpati Visarjan', message: 'Ten days went too fast. Come for the last aarti, then walk with us to the shore.', date: '2027-09-14', time: '16:00', city: 'Girgaon, Mumbai' },
    invite: { blessing: '॥ गणपती बाप्पा मोरया ॥', greeting: 'Dear friends of our house', hosts: 'Kavita & Nitin Mhatre (demo)', request: 'ask you to come and say goodbye to Bappa', message: 'We do the uttar puja at home, tie a little dahi-poha for his journey, and leave with the drums at five.' },
    events: [['Uttar puja & last aarti', '16:00', '16:45', 'At home. Bappa’s favourite modak for everyone.', 'Easy to wash'], ['The walk', '17:00', '18:15', 'Down our lane with lezim and dhol, slowly, the way he likes it.'], ['Visarjan', '18:15', '19:00', 'Aarti on the sand, and then the water, near sunset.'], ['Pithla-bhakri at home', '20:00', '21:30', 'Come back with us. The house is too quiet that night.']],
    venue: ['Mhatre house (demo)', 'Khadilkar Road, Girgaon, Mumbai', 'Third lane from the station (demo)'],
    info: [['essentials', 'Travel light', 'Slippers that can get wet, and no bags.'], ['kids', 'Children', 'Hold their hands. Please write your number on a wrist band.'], ['info', 'Kind to the sea', 'Our murti is shaadu clay. Flowers go to the nirmalya bin.'], ['transport', 'Getting here', 'Roads close by three. Take the train to Charni Road.']],
    rsvp: 'Tell us if you will join at home or on the way.', deadline: '2027-09-12', closing: ['Pudhchya varshi lavkar ya!', 'Come back early next year, Bappa. And you, come this year.', 'The Mhatres']
  }
});
// two of the stops are not at the house
config.demo.events.items[1].venue = 'From our door to the shore'; config.demo.events.items[2].venue = 'Girgaon Chowpatty';
config.demo.gallery = { show: true, title: 'Last year, before the walk', items: [{ photo: 'asset:photo', caption: 'On the step, ready to go' }, { photo: 'asset:elder', caption: 'One more blessing' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' }
};
export default config;
