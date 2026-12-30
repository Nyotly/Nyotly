import { design } from '../../kit.js';
// Talent show: a lemon in a white glove. The guest throws it up, four more join in, and one of them comes down as a star (own.js). The school and its children are invented.
// Artwork: lit lemon, glove, hat, rabbit and star made by scripts/art/lit/kala.py. Demo date: Saturday, 18 September 2027.
export const config = design({
  id: 'talent-show-001', name: 'Three Buzzers', occasion: 'education', for: ['talent-show'], titleSuffix: 'Talent Show invitation',
  words: { name: 'Show or school name', sub: 'Line below (e.g. your school’s name)', date: 'Show date', time: 'Show time' },
  card: { opens: 'Throw the lemon up', style: 'Playful', palette: 'festive',
    summary: 'A talent show invitation: a lemon in a white glove. Your guest throws it up, four more join in, they go round and round, and one comes down as a star with the name of the show.',
    features: ['A lemon that starts a juggle', 'One more lemon at every touch', 'A puppet booth for your words', 'Days on a drum', 'Hat, tabla and a voting star', 'Photos on the judges’ paddles', 'A unicycle to the stage', 'Falling stars for your notes', 'The guest’s name on a dressing-room door', 'A hat that has not finished'] },
  fonts: ['Bowlby One', 'Outfit:wght@400;500;600;700'],
  palette: { magenta: '#B5106F', pink: '#F0308F', yellow: '#FFD21F', cyan: '#12B8C6', purple: '#3E1570' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Somebody has to start', sayKick: 'It is a yes for', prompt: 'Throw the lemon up', label: 'Invitation: school talent show' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Lights on in', events: 'Running order', venue: 'Find the stage', info: 'For the audience', rsvp: 'Is it a yes?' },
  demo: {
    cover: { partnerA: 'Star Turn 2027', subtitle: 'Talent Show, Keteki Hill School (demo)', heading: 'Eighteen acts, one stage', message: 'Singers, dancers, a magician and a girl who can juggle five lemons. All from Classes 4 to 10.', date: '2027-09-18', time: '16:00', city: 'Guwahati, Assam' },
    invite: { greeting: 'Dear families', hosts: 'Rituparna Saikia, Activities Head (demo)', request: 'invites you to the school talent show', message: 'Every act was chosen in class auditions and lasts three minutes. There are judges, but the loudest vote belongs to you.' },
    events: [['Junior acts', '16:00', '16:50', 'Classes 4 to 6. Songs, a puppet story and a very serious magician.'], ['Senior acts', '17:00', '18:00', 'Classes 7 to 10. Bihu dance, beatboxing, tabla and stand-up.'], ['Your vote and results', '18:00', '18:30', 'Each family gets one yellow star to give. The judges count, then we clap for everyone.']],
    venue: ['Keteki Hill School, Main Hall (demo)', 'Zoo Road, Guwahati, Assam', 'Enter from the basketball court (demo)'],
    info: [['clock', 'Be early', 'Doors open at 3:30 PM. Latecomers sit upstairs.'], ['kids', 'Performers', 'Report to the music room by 3 PM, in costume.'], ['camera', 'Filming', 'Film your own child, please. We send the full video to parents only.'], ['food', 'Interval', 'Tea, juice and pitha for ten minutes at 4:50 PM.']],
    rsvp: 'Tell us how many seats to keep. Each family gets one voting star.', deadline: '2027-09-12', closing: ['Bring your loudest clap', 'It takes courage to stand under that star. Come and cheer for all eighteen acts.', 'The Star Turn crew']
  }
});
config.demo.gallery = { show: true, title: 'Marks out of ten', items: [{ photo: 'asset:mrinmoy', caption: 'Mrinmoy, three chords and a hat' }, { photo: 'asset:jonaki', caption: 'Jonaki, real magic, she says' }] };
config.assets = {
  mrinmoy: { src: '/assets/nyotly-birthday/02-children/boy-guitar-c.webp', alt: 'A sample photograph of a boy with a guitar' },
  jonaki: { src: '/assets/nyotly-birthday/02-children/girl-fairy-wand-d.webp', alt: 'A sample photograph of a girl with a wand' }
};
export default config;
