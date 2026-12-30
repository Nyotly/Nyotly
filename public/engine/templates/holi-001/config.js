import { design } from '../../kit.js';
// Holi: a clean white chikan kurta on the line, and four bowls of gulal. Every touch throws one colour; after the fourth the name
// stands in white where the colour is thickest. The page below is own.js. Art: scripts/art/d_holi.py.
// Holi (day of colours) 2027: Monday 22 March, the morning after Holika Dahan on Sunday 21 March (drikpanchang.com, bhaktibharat.com).
export const config = design({
  id: 'holi-001', name: 'Last Clean Kurta', occasion: 'festivals', for: ['holi'], titleSuffix: 'Holi invitation',
  words: { name: 'Host, family or party name', sub: 'Line below (e.g. invites you to play Holi)', date: 'Holi date', time: 'Colours start at' },
  card: { opens: 'Throw colour with your finger', style: 'Playful', palette: 'festive',
    summary: 'A Holi invitation: your name is stitched in white on white, and guests throw gulal with a finger until they can read it. Then one clean kurta hangs on the line, and it does not stay clean.',
    features: ['A name that only colour reveals', 'A white kurta to ruin', 'Letter dipped in three dyes', 'Days on a full water balloon', 'A pichkari for every hour', 'Photos that got hit', 'A dog of five colours finds the way', 'Notes on the washing line', 'Guest’s name on the last gujiya', 'Pink that will not wash off'] },
  fonts: ['Modak', 'Quicksand:wght@500;600;700', 'Tiro Devanagari Hindi'],
  palette: { white: '#FFFFFF', gulal: '#E5106F', neel: '#5A35D6', haldi: '#FFB800', hara: '#06AE90' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T02:12:00Z', first: '2026-12-25T21:35:00Z',
  opening: { kicker: 'This kurta is far too clean', sayKick: 'Come play Holi with', prompt: 'Throw some colour', label: 'Invitation: Holi party' },
  music: { mood: 'cheerful' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Your kurta stays white for', events: 'How the day goes', venue: 'Come to this lawn', info: 'Read this first', rsvp: 'Are you in?' },
  demo: {
    cover: { partnerA: 'The Rastogi Family', subtitle: 'invites you to play Holi', heading: 'Holi 2027', message: 'Gulal, a dhol, one garden hose and more gujiya than we can eat. Bring the children and the grandparents.', date: '2027-03-22', time: '10:00', city: 'Lucknow, Uttar Pradesh' },
    invite: { blessing: 'होली है!', greeting: 'Dear friends and neighbours', hosts: 'Kavita & Anurag Rastogi (demo)', request: 'invite you to a morning of colours with', message: 'We play on the lawn until the last bowl is empty. Then everyone washes up, sits down and eats together.' },
    events: [['Gulal & dhol', '10:00', '11:30', 'Dry colours on the lawn. Elders get a small tika first.', 'White'], ['Rain dance', '11:30', '13:00', 'Water starts now. Phones go into the box by the door.'], ['Gujiya, thandai & lunch', '13:30', '15:30', 'Puri, aloo, kanji vada, dahi bade and plenty of gujiya.']],
    venue: ['Rastogi Bagh (demo)', 'Mahanagar, Lucknow, Uttar Pradesh', 'White gate next to the park (demo)'],
    info: [['dress', 'Wear', 'Old white cotton you can say goodbye to.'], ['gift', 'Colours', 'We have herbal gulal for all. Please bring no other colours.'], ['info', 'Wash and change', 'Taps, towels and two rooms. Bring a second set of clothes.'], ['kids', 'Ask first', 'Holi is for those who want to play. Please ask before you colour anyone.']],
    rsvp: 'Tell us how many are coming, so there is a gujiya for each.', deadline: '2027-03-18', closing: ['Bura na mano, Holi hai!', 'See you in white. Go home in every other colour.', 'The Rastogis']
  }
});
config.demo.gallery = { show: true, title: 'Last year, before lunch', items: [{ photo: 'asset:kids', caption: 'They started at seven' }, { photo: 'asset:photo', caption: 'The only clean photo we have' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' },
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' }
};
export default config;
