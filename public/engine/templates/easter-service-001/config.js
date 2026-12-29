import { design } from '../../kit.js';
// Easter service: the garden before sunrise. The guest rolls the round stone from the empty tomb; light comes out, the folded
// linen is seen inside (John 20), the day breaks and the lilies open (own.js). No figures. No eggs or rabbits: this is a church invitation.
// Art: scripts/art/d_easter_service.py and puja_pieces.py. Easter Sunday 2027 (Western churches): 28 March 2027. Orthodox Easter is 2 May 2027.
export const config = design({
  id: 'easter-service-001', name: 'The Third Morning', occasion: 'puja', for: ['easter-service'], titleSuffix: 'Easter service invitation',
  words: { name: 'Church or parish name', sub: 'Line below (e.g. invites you to the sunrise service)', date: 'Easter date', time: 'Gather from' },
  card: { opens: 'Roll the stone away', style: 'Floral', palette: 'pastel',
    summary: 'An Easter service invitation: guests roll the round stone from the empty tomb, light pours over the garden, and your church’s name appears.',
    features: ['Stone that rolls under your hand', 'Easter greeting the hill answers', 'Invitation on folded linen', 'Hymn-board countdown', 'Each service under its own sky', 'Photos behind chapel shutters', 'Hill train to the church', 'Easter buns that break open', 'A flower cross with the guest’s name', 'Three bells to ring'] },
  fonts: ['Bellota:wght@700', 'Nunito:wght@400;600;700', 'Noto Serif Tamil:wght@600'],
  palette: { dawn: '#FFFAF2', peach: '#FFD9BD', green: '#2F6B3C', stone: '#A47964', plum: '#4A2A35' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'கிறிஸ்து உயிர்த்தெழுந்தார்', kickerLang: 'ta', kicker: 'Early on the first day of the week', sayKick: 'Easter morning with', prompt: 'Roll the stone away', label: 'Invitation: Easter service' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until Easter morning', events: 'Easter morning', venue: 'Where we meet', info: 'Good to know', rsvp: 'Will you be with us?' },
  demo: {
    cover: { partnerA: 'Hillside Church, Coonoor', subtitle: 'invites you to the Easter sunrise service', heading: 'Christ is risen', message: 'We begin in the dark garden and sing the sun up over the tea hills.', date: '2027-03-28', time: '05:45', city: 'Coonoor, Tamil Nadu' },
    invite: { blessing: 'Christ is risen. He\u00a0is\u00a0risen\u00a0indeed.', greeting: 'Dear friends', hosts: 'Rev. Priscilla Samuel and the congregation (demo)', request: 'invite you to celebrate the resurrection of Jesus with us', message: 'Come as you are, with family or alone. Visitors are always welcome at our church.' },
    events: [['Sunrise service', '05:45', '06:45', 'We gather in the garden by candlelight. The sun comes over the ridge at about twenty past six.', 'Warm layers'], ['Easter breakfast', '07:00', '08:30', 'Idli, vada, Easter buns and Nilgiri tea in the church hall.'], ['Easter Holy Communion', '09:30', '11:00', 'In English and Tamil, with the choir and the children’s flower cross.']],
    venue: ['Hillside Church garden (demo)', 'Church Hill, Coonoor, The Nilgiris, Tamil Nadu', 'Above the railway station (demo)'],
    info: [['dress', 'Keep warm', 'It is about 14 degrees before sunrise. Bring a shawl.'], ['gift', 'Bring a flower', 'Any garden flower, for the children’s flower cross.'], ['transport', 'Church van', 'Leaves the bus stand at quarter past five.'], ['accessible', 'Easy access', 'Chairs and a level path are on the left side.']],
    rsvp: 'Tell us who is coming so we can put out chairs and make breakfast.', deadline: '2027-03-24', closing: ['He is risen indeed', 'If you wake up late, come at half past nine. There will be tea.', 'Hillside Church']
  }
});
config.demo.gallery = { show: true, title: 'Last Easter', items: [{ photo: 'asset:child', caption: 'The first flower on the cross' }, { photo: 'asset:three', caption: 'Three generations, up before the sun' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  child: { src: `${LIB}family-flowers-girl.webp`, alt: 'A sample photograph of a girl with flowers' },
  three: { src: `${LIB}family-three-generations.webp`, alt: 'A sample photograph of three generations of a family' }
};
export default config;
