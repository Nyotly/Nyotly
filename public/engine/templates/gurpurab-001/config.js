import { design } from '../../kit.js';
// Gurpurab (Parkash Purab of Sri Guru Nanak Dev Ji): the guest lights the diyas along the parikrama with a finger; each one brightens a golden
// gurdwara and its reflection in the sarovar (own.js). No Guru is pictured. The Nishan Sahib is basanti (SGPC, 2024).
// Art: scripts/art/d_gurpurab.py and puja_pieces.py. 2027: Sunday 14 November, Kartik Purnima (Drik Panchang, Prokerala). 558th Parkash Purab (1469).
export const config = design({
  id: 'gurpurab-001', name: 'Sarovar Deepmala', occasion: 'puja', for: ['gurpurab'], titleSuffix: 'Gurpurab invitation',
  words: { name: 'Gurdwara, sangat or family name', sub: 'Line below (e.g. invites the whole sangat)', date: 'Gurpurab date', time: 'Bhog or kirtan time' },
  card: { opens: 'Walk the light round the sarovar', style: 'Luxury', palette: 'royal',
    summary: 'A Gurpurab invitation: your guest walks a finger along the edge of the sarovar, every diya it passes takes light, and the golden gurdwara brightens in the water.',
    features: ['Diyas lit along the parikrama', 'A gurdwara that glows in the water', 'Letter in inlaid marble', 'Days on a langar phulka', 'Four arches for the programme', 'Photos in beaten gold', 'A bus for the sangat', 'Guest’s name on a marble tile', 'A pangat to serve'] },
  fonts: ['Vesper Libre:wght@700', 'Mukta Mahee:wght@400;600;700', 'Noto Serif Gurmukhi:wght@500;600'],
  palette: { midnight: '#17265E', basanti: '#F7B916', gold: '#D9920C', marble: '#FFF8E3', dusk: '#7A5A8E' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T01:26:00Z',
  opening: { kickerHi: 'ਗੁਰਪੁਰਬ', kickerLang: 'pa', kicker: 'Sri Guru Nanak Dev Ji', sayKick: 'Celebrate Gurpurab with', prompt: 'Walk the light along the water', label: 'Invitation: Gurpurab' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Gurpurab in', events: 'Three days of seva', venue: 'Gurdwara Sahib', info: 'For the sangat', rsvp: 'Will you join the sangat?' },
  demo: {
    cover: { partnerA: 'Gurdwara Singh Sabha, Mohali', subtitle: 'invites the whole sangat', heading: '558th Parkash Purab', message: 'Join us for Akhand Path, kirtan and Guru ka Langar on the Gurpurab of Sri Guru Nanak Dev Ji.', date: '2027-11-14', time: '09:30', city: 'Mohali, Punjab' },
    invite: { blessing: 'ੴ ਸਤਿਗੁਰ ਪ੍ਰਸਾਦਿ ॥', greeting: 'Sat Sri Akal', hosts: 'Harpreet Kaur, Balwinder Singh & the sewadars (demo)', request: 'with folded hands invite you and your family to', message: 'Come to listen, to do seva, or to sit in the pangat and eat together. The doors are open to everyone.' },
    events: [['Akhand Path begins', '09:30', '', 'The unbroken reading of Sri Guru Granth Sahib Ji, about forty-eight hours.', '', '2027-11-12'], ['Nagar kirtan', '12:00', '16:00', 'Led by the Panj Pyare, from the gurdwara through Phase 7 and back.', '', '2027-11-13'], ['Bhog, kirtan & langar', '09:30', '14:30', 'Bhog of the Akhand Path, kirtan darbar and katha, then Guru ka Langar.', 'Head covered', '2027-11-14'], ['Deepmala', '18:00', '20:30', 'We light the parikrama with diyas. Bring the children.', '', '2027-11-14']],
    venue: ['Gurdwara Singh Sabha (demo)', 'Phase 7, Sahibzada Ajit Singh Nagar (Mohali), Punjab', 'Near the community park (demo)'],
    info: [['food', 'Langar', 'Simple vegetarian food, served to all through the day.'], ['etiquette', 'In the gurdwara', 'Cover your head, leave your shoes at the joda ghar and wash your hands.'], ['clock', 'Seva', 'Help is welcome in the langar hall from five in the morning.'], ['parking', 'Parking', 'School ground across the road.']],
    rsvp: 'Tell us how many are coming, and if you would like to help in the langar.', deadline: '2027-11-10', closing: ['Waheguru Ji Ka Khalsa, Waheguru Ji Ki Fateh', 'Gurpurab diyan lakh lakh vadhaiyan to you and your family.', 'The sewadars']
  }
});
config.demo.gallery = { show: true, title: 'Last Gurpurab', items: [{ photo: 'asset:elder', caption: 'After the bhog' }, { photo: 'asset:photo', caption: 'Seva, all morning' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' },
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' }
};
export default config;
