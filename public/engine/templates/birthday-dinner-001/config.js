import { design } from '../../kit.js';
// Birthday dinner: the guest unfolds a napkin and sits down at a long table lit by one candle that can be moved (own.js). Small guest list, so the reply and the food
// notes matter most. Demo date: Friday 22 October 2027.
export const config = design({
  id: 'birthday-dinner-001', name: 'Table for Twelve', occasion: 'birthday', for: ['birthday-dinner'], titleSuffix: 'birthday dinner invitation',
  words: { name: 'Birthday person’s name', sub: 'Line below the name (e.g. a fortieth birthday dinner)', date: 'Dinner date', time: 'Table time' },
  card: { opens: 'Unfold the napkin', style: 'Luxury', palette: 'royal',
    summary: 'A birthday dinner invitation laid out as the table itself: guests unfold a napkin, move the candle to see the cloth, lift a cover from every course and take the empty chair.',
    features: ['A napkin to unfold', 'One candle you can move', 'Courses under brass covers', 'A portrait in a spoon that turns', 'Candles that melt as time passes', 'Pictures passed down the table', 'A thread sewn to the door', 'A spice box that holds the notes', 'An empty chair with your name', 'Two glasses to clink'] },
  fonts: ['Gloock', 'Karla:wght@400;500;600;700'],
  palette: { oxblood: '#4A0C18', linen: '#FBF3E6', brass: '#E3B565', coral: '#F0826B', leaf: '#6E8B57' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Your table is ready', word: 'Sit down, you are home', prompt: 'Unfold the napkin', label: 'Invitation: a birthday dinner' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Dinner is served in', events: 'The menu', venue: 'The restaurant', info: 'Before you arrive', rsvp: 'Shall we keep your chair?', closing: 'Come hungry' },
  demo: {
    cover: { partnerA: 'Ananya', subtitle: 'turns forty over a long dinner', heading: 'A place is laid for you', message: 'One long table, twelve favourite people and no phones between courses.', date: '2027-10-22', time: '20:00', city: 'Ballygunge, Kolkata' },
    invite: { blessing: '', greeting: 'Dear friend', hosts: 'Arko & Mishti Basu (demo)', request: 'invite you to a fortieth birthday dinner for', message: 'She has chosen the food, the music and the people. All you need to bring is a good story.' },
    events: [['To begin', '20:00', '20:30', 'Gondhoraj lime coolers, beetroot chops and hellos.', 'Dress up a little'], ['The long course', '20:30', '22:00', 'Kosha mangsho or chhanar dalna, with luchi and pulao.'], ['Something sweet', '22:00', '23:00', 'Mishti doi, a fruit tart and one candle. Off-key singing is expected.']],
    venue: ['The Garden Room (demo)', 'Ballygunge Place, Kolkata', 'Booking under “Basu”, first floor (demo)'],
    info: [['diet', 'Tell us what you do not eat', 'Vegan, Jain, no nuts: write it in your reply.'], ['clock', 'We sit down at half past eight', 'The kitchen cooks once, for everybody.'], ['gift', 'No presents', 'Bring a story from the year you met her.'], ['parking', 'Parking', 'Valet at the restaurant door.']],
    rsvp: 'There are only twelve chairs, so a firm yes or no helps.', deadline: '2027-10-15', closing: ['Come hungry', 'The candles will be lit at eight. We cannot wait to see you all at one table.', 'Arko and Mishti']
  }
});
Object.assign(config.demo, {
  star: { show: true, title: 'The host', photo: 'asset:ananya', line: 'She will ask twice if you have eaten.', text: '', facts: [{ k: 'Cooks', v: 'For six when there are two' }, { k: 'Seats people by', v: 'Who has not met yet' }, { k: 'Always serves', v: 'One more luchi' }] },
  gallery: { show: true, title: 'Seconds, please', items: [{ photo: 'asset:table', caption: 'The table, before you all' }, { photo: 'asset:selfie', caption: 'Nobody waited for dessert' }, { photo: 'asset:cake', caption: 'Thirty-nine, and the knife was a spoon' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  ananya: { src: `${LIB}04-adults/woman-maroon-saree-b.webp`, alt: 'A sample portrait' },
  table: { src: `${LIB}17-party-scenes/scene-banquet.webp`, alt: 'A long table set for dinner' },
  selfie: { src: `${LIB}23-birthday-moments/moment-group-selfie.webp`, alt: 'Friends taking a picture together' },
  cake: { src: `${LIB}23-birthday-moments/moment-cake-cutting.webp`, alt: 'A cake being cut' }
};
export default config;
