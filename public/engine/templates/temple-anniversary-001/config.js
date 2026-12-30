import { design } from '../../kit.js';
// Temple anniversary (Patotsav): the yearly remembrance of the day the murti was consecrated. The guest takes a rubbing, as
// scholars do with old carvings: colour rubbed on blank paper brings out the temple; the sheet lifts and the dhwaja climbs (own.js). Art: scripts/art/d_temple_anniversary.py and puja_pieces.py.
// Each temple has its own date (the tithi of its pran pratishtha). Demo: Akshaya Tritiya, Sunday 9 May 2027 (drikpanchang.com).
export const config = design({
  id: 'temple-anniversary-001', name: 'Dhwaja over the Shikhara', occasion: 'puja', for: ['temple-anniversary'], titleSuffix: 'Temple anniversary invitation',
  words: { name: 'Temple or committee name', sub: 'Line below (e.g. invites you to the 25th Patotsav)', date: 'Patotsav date', time: 'Start time' },
  card: { opens: 'Rub the paper, find the temple', style: 'Luxury', palette: 'pastel',
    summary: 'A temple anniversary (Patotsav) invitation: your guest rubs colour over a blank sheet laid on the stone, and the whole carved temple comes through before the dhwaja climbs.',
    features: ['A stone rubbing by the guest', 'A new dhwaja at every touch', 'Inscription in raking light', 'Days on a bronze gong', 'Programme between carved pillars', 'Photos from grey to colour', 'A cart for elders', 'Brass seva tokens to turn', 'Guest’s name on a temple slip', 'One hundred and eight dishes'] },
  fonts: ['Forum', 'Anek Latin:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { stone: '#EFAE94', paper: '#FCEBDF', saffron: '#F0701C', line: '#9A4636', deep: '#6E2219' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: '॥ पाटोत्सव ॥', kicker: 'There is a temple under this paper', sayKick: 'You are invited by', prompt: 'Rub the paper all over', label: 'Invitation: temple anniversary, Patotsav' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the dhwaja rises', events: 'The day of the Patotsav', venue: 'The temple', info: 'For all devotees', rsvp: 'Will you be with us?' },
  demo: {
    cover: { partnerA: 'Shri Laxminarayan Mandir', subtitle: 'invites you to its 25th Patotsav', heading: 'Twenty-five years of darshan', message: 'On Akshaya Tritiya in 2002 the doors of this temple opened for the first time. Come and raise the new dhwaja with us.', date: '2027-05-09', time: '06:30', city: 'Nadiad, Gujarat' },
    invite: { blessing: '॥ श्री लक्ष्मीनारायणाभ्यां नमः ॥', greeting: 'Jai Shri Krishna to all devotees', hosts: 'The trustees and seva mandal (demo)', request: 'invite you and your family to the 25th Patotsav', message: 'Masons, cooks, flower sellers, children who are parents now: this temple stands because of you. Please come for the abhishek and stay for prasad.' },
    events: [['Maha abhishek', '06:30', '08:30', 'Panchamrut and water from the kalashes, then new vastra and shringar.'], ['Dhwaja arohan', '09:30', '10:30', 'The new dhwaja goes round the temple with dhol and kirtan, then up to the shikhara.', 'Traditional'], ['Annakut darshan & maha aarti', '11:30', '12:30', 'One hundred and eight dishes cooked by families of the town.'], ['Maha prasad', '12:30', '15:00', 'Seated meal in the temple hall. Everyone is welcome.']],
    venue: ['Shri Laxminarayan Mandir (demo)', 'Station Road, Nadiad, Gujarat', 'Beside the old stepwell (demo)'],
    info: [['gift', 'Annakut seva', 'Bring one home-cooked dish by 10 am. No onion or garlic.'], ['info', 'Kalash seva', 'Families can carry a kalash. Ask at the office.'], ['parking', 'Parking', 'School ground, five minutes on foot. Carts for elders.'], ['food', 'Prasad', 'Vegetarian. No onion or garlic.']],
    rsvp: 'Tell us how many will take prasad, and if you wish to do seva.', deadline: '2027-05-02', closing: ['Jai Shri Laxminarayan', 'May the dhwaja be seen from your home, and may it always bring you back.', 'The trustees and seva mandal']
  }
});
config.demo.gallery = { show: true, title: 'Then and now', items: [{ photo: 'asset:elder', caption: 'They carried the first bricks' }, { photo: 'asset:photo', caption: 'Their children run it today' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' },
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' }
};
export default config;
