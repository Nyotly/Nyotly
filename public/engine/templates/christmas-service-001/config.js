import { design } from '../../kit.js';
// Christmas service: a dark stone church on Christmas Eve. The guest pulls the bell rope; with each ring a part of the star
// window takes light, until it colours the floor behind the Advent wreath (own.js). A church invitation, so no Santa, no gifts.
// Art: scripts/art/d_christmas_service.py and puja_pieces.py. Christmas Eve 2027 is Friday 24 December (fixed date).
export const config = design({
  id: 'christmas-service-001', name: 'Star Window', occasion: 'puja', for: ['christmas-service'], titleSuffix: 'Christmas service invitation',
  words: { name: 'Church or parish name', sub: 'Line below (e.g. invites you to the Christmas Eve service)', date: 'Service date', time: 'Doors or carols from' },
  card: { opens: 'Pull the bell rope three times', style: 'Traditional', palette: 'royal',
    summary: 'A Christmas church service invitation: your guest pulls the bell rope, and with each ring a part of the star window takes light, until its colours lie on the stone floor.',
    features: ['A bell rope to pull', 'Star window that lights ring by ring', 'Letter in a hymn book', 'Days on the hymn board', 'A candle for each part of the evening', 'Photos behind leaded glass', 'A star that leads the way', 'Guest’s name on the pew', 'A light passed hand to hand'] },
  fonts: ['IM Fell Double Pica', 'Alegreya Sans:wght@400;700;800'],
  palette: { purple: '#4E2A8C', rose: '#A8386A', glass: '#2B62C6', star: '#F2B84B', lilac: '#F1EEF8' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T01:17:00Z',
  opening: { kickerHi: 'O come, let us adore Him', kickerLang: 'en', kicker: 'Christmas Eve in church', sayKick: 'Keep Christmas Eve with', prompt: 'Pull the bell rope', label: 'Invitation: Christmas Eve service' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the first carol', events: 'Order of the evening', venue: 'The church', info: 'Before you come', rsvp: 'Shall we keep a seat?' },
  demo: {
    cover: { partnerA: 'St Thomas Parish Church', subtitle: 'invites you to our Christmas Eve service', heading: 'The Nativity of the Lord', message: 'Come in from the busy street. Sit in candlelight, sing the carols you know, and hear the story again.', date: '2027-12-24', time: '21:45', city: 'Fort Kochi, Kerala' },
    invite: { blessing: 'Glory to God in the highest', greeting: 'Dear neighbours and friends', hosts: 'Fr. Joseph Kurian and the parish council (demo)', request: 'invite you to pray and sing with us on Christmas Eve', message: 'You do not have to be a member of our church. Everyone who wants to come is welcome.' },
    events: [['Carols by candlelight', '21:45', '22:20', 'The choir sings in English and Malayalam. Carol sheets are on every pew.'], ['Christmas Eve Mass', '22:30', '', 'Children lay the infant Jesus in the crib before the first reading.', 'Church dress'], ['Plum cake & coffee', '00:15', '01:00', 'In the parish hall, baked by the women’s fellowship.', '', '2027-12-25'], ['Christmas morning Mass', '08:30', '09:30', 'A shorter service in Malayalam, good for grandparents and small children.', '', '2027-12-25']],
    venue: ['St Thomas Parish Church (demo)', 'Church Road, Fort Kochi, Kerala', 'Two lanes from the beach walk (demo)'],
    info: [['clock', 'Seating', 'Doors open at nine. The side aisles fill last.'], ['kids', 'Children', 'The room behind the choir has mats and a speaker.'], ['gift', 'Offering', 'This year it goes to the parish medical fund.'], ['parking', 'Parking', 'The school ground is open from eight at night.']],
    rsvp: 'It helps us set out enough chairs and cut enough cake.', deadline: '2027-12-20', closing: ['Peace be with you', 'We will leave a candle burning by the door. Happy Christmas.', 'St Thomas Parish']
  }
});
config.demo.gallery = { show: true, title: 'Last Christmas', items: [{ photo: 'asset:photo', caption: 'After the midnight Mass' }, { photo: 'asset:kids', caption: 'Angels, second row' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' }
};
export default config;
