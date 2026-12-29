import { design } from '../../kit.js';
// Ganesh Chaturthi: the guest draws Bappa in one line of chalk, from the crown round the ears and down the trunk; he appears in a flower
// makhar, the samai lamps are lit and the family's name comes in (own.js).
// Art: scripts/art/d_ganesh_chaturthi.py and puja_pieces.py. Ganesh Chaturthi 2027: 4 September.
export const config = design({
  id: 'ganesh-chaturthi-001', name: 'Bappa Morya', occasion: 'puja', for: ['ganesh-chaturthi'], titleSuffix: 'Ganesh Chaturthi invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. welcome Bappa home)', date: 'Ganesh Chaturthi date', time: 'Aarti time' },
  card: { opens: 'Draw Bappa in one line', style: 'Traditional', palette: 'festive',
    summary: 'A Ganesh Chaturthi invitation: your guest follows one chalk line from the crown, round the ears and down the trunk. When it closes, Bappa is home.',
    features: ['Bappa drawn in one line', 'Modaks to offer', 'Cymbals round the days', 'Programme as an aarti book', 'Marigolds spring up round the photos', 'His mouse runs the lanes', 'Four offerings for the notes', 'Modak steamer with the guest’s name', 'Rangoli that grows ring by ring'] },
  fonts: ['Baloo 2:wght@500;600;700', 'Mukta:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { ivory: '#FFF7E8', crimson: '#A3163A', marigold: '#F29A1C', leaf: '#2F7034', ink: '#3A0E1C' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: '॥ गणपती बाप्पा मोरया ॥', kickerLang: 'mr', kicker: 'Bappa is coming home', sayKick: 'Ganeshotsav at home with', prompt: 'Follow the chalk line', label: 'Invitation: Ganesh Chaturthi at home' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Bappa arrives in', events: 'Aarti & darshan', venue: 'Come home to us', rsvp: 'Will you join the aarti?' },
  demo: {
    cover: { partnerA: 'The Deshpande Family', subtitle: 'invites you for Bappa’s darshan', heading: 'Ganpati Bappa Morya', message: 'Bappa comes home on Ganesh Chaturthi. Join us for the aarti, the ukadiche modak and the happy noise.', date: '2027-09-04', time: '11:30', city: 'Pune, Maharashtra' },
    invite: { blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Sunita & Prakash Deshpande (demo)', request: 'invite you to welcome Ganpati Bappa at our home', message: 'The sthapana is on Saturday morning. Aarti is every evening at half past seven until the visarjan on the fifth day.' },
    events: [['Sthapana & puja', '11:30', '13:00', 'We seat Bappa, offer twenty-one durva and sing the first aarti.', 'Traditional'], ['Naivedya & lunch', '13:15', '15:00', 'Ukadiche modak, puran poli and a full Maharashtrian lunch.'], ['Evening aarti', '19:30', '20:30', 'Bring your voice, your taal and the children.', '', '2027-09-05']],
    venue: ['Deshpande home (demo)', 'Kothrud, Pune, Maharashtra', 'Near the city garden (demo)'],
    info: [['gift', 'Bring', 'Only flowers or durva, if you wish.'], ['info', 'Eco-friendly', 'Our murti is shaadu clay and is immersed at home.'], ['food', 'Prasad', 'Vegetarian food, no onion or garlic.'], ['parking', 'Parking', 'Along the lane behind the building.']],
    rsvp: 'Tell us how many modaks to steam for you.', deadline: '2027-09-01', closing: ['Ganpati Bappa Morya!', 'May he clear every obstacle from your path. See you at the aarti.', 'The Deshpandes']
  }
});
config.demo.gallery = { show: true, title: 'Aarti, last year', items: [{ photo: 'asset:photo', caption: 'After the first aarti' }, { photo: 'asset:elder', caption: 'Aaji and Ajoba, front row' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' }
};
export default config;
