import { design } from '../../kit.js';
// Mahashivratri: one night from dusk to sunrise (own.js). Pots are brass, since many families never put milk in copper.
// Art: scripts/art/d_mahashivratri.py and puja_pieces.py. Mahashivratri 2027: Saturday 6 March, Nishita puja just after midnight (7 March).
export const config = design({
  id: 'mahashivratri-001', name: 'Night of Kailash', occasion: 'puja', for: ['mahashivratri'], titleSuffix: 'Mahashivratri invitation',
  words: { name: 'Temple, group or family name', sub: 'Line below (e.g. invites you to keep the night)', date: 'Mahashivratri date', time: 'First puja time' },
  card: { opens: 'Ring the temple bell', style: 'Traditional', palette: 'dark',
    summary: 'A Mahashivratri invitation: guests ring the temple bell and each ring brings light to Kailash and the Shivling. Then they pour water and keep the four prahars.',
    features: ['Ring-the-bell opening', 'Pour water over the Shivling', 'Mala of 108 beads', 'The four prahar pujas of the night', 'Damaru countdown', 'Photos by lamplight', 'Temple directions with Google Maps', 'Guest RSVP with Nandi', 'Sunrise on Kailash'] },
  fonts: ['Marcellus', 'Alegreya Sans:wght@400;500;700;800', 'Tiro Devanagari Hindi'],
  palette: { night: '#0A1F27', teal: '#1D5663', silver: '#D3E4E8', ash: '#E9EEEC', copper: '#E59A62' },
  look: { foot: 'scene', cover: 'full', cards: 'list', count: 'line', info: 'list', head: 'center' },
  live: true, acts: { leave: [200, 420, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-29T13:10:00Z',
  opening: { kickerHi: 'ॐ नमः शिवाय', kicker: 'The great night of Shiva', sayKick: 'Mahashivratri at', prompt: 'Ring the bell three times', label: 'Invitation: Mahashivratri' },
  titles: { countdown: 'Until the first prahar', events: 'Four prahars, one night', venue: 'The temple', info: 'For the vigil', rsvp: 'Will you keep the night with us?' },
  demo: {
    cover: { partnerA: 'Neelkanth Mandir', subtitle: 'invites you to stay awake with Shiva', heading: 'Mahashivratri 2027', message: 'One night, four pujas, and the sound of water falling on stone. Come for one prahar or stay until sunrise.', date: '2027-03-06', time: '18:30', city: 'Almora, Uttarakhand' },
    invite: { blessing: 'ॐ नमः शिवाय', greeting: 'Dear devotees and neighbours', hosts: 'Kamala Pant & Girish Joshi, for the temple samiti (demo)', request: 'invite you and your family to the night-long abhishek at', message: 'Everyone may pour water, milk and bilva at the Shivling. The queue is short after midnight, and the bhajans are at their best.' },
    events: [['First prahar', '18:30', '20:00', 'Abhishek with milk, then the evening aarti.'], ['Second prahar', '21:30', '23:00', 'Abhishek with curd, and bhajans by the village mandali.'], ['Nishita puja & third prahar', '00:05', '01:30', 'The midnight puja, the heart of the night. Abhishek with ghee.', '', '2027-03-07'], ['Fourth prahar', '03:40', '06:30', 'Abhishek with honey, Rudram path, and prasad after sunrise.', '', '2027-03-07']],
    venue: ['Neelkanth Mandir (demo)', 'Ridge Road, Almora, Uttarakhand', 'Two hundred steps above the bus stand (demo)'],
    info: [['gift', 'Bring', 'Bilva leaves, a small lota of water and white flowers. Milk is ready at the temple.'], ['weather', 'It will be cold', 'Carry a shawl and warm socks. March nights are near freezing here.'], ['food', 'For the fast', 'Kuttu puri, potatoes, fruit and hot milk from nine at night.'], ['accessible', 'Elders', 'A road reaches the back gate. Call us and we will meet the car.']],
    rsvp: 'It helps us plan blankets, tea and seating for the night.', deadline: '2027-03-03', closing: ['Har Har Mahadev', 'May the quiet of this night stay with you through the year.', 'Neelkanth Mandir Samiti']
  }
});
Object.assign(config.demo, {
  gallery: { show: true, title: 'From last year’s vigil', items: [{ photo: 'asset:elders', caption: 'Dada and Dadi’s blessing, before the first prahar' }, { photo: 'asset:mother', caption: 'A quiet minute between two pujas' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  elders: { src: `${LIB}32-family-moments/family-grandparents-blessing.webp`, alt: 'A sample photograph of grandparents blessing a child' },
  mother: { src: `${LIB}32-family-moments/family-mother-blessing.webp`, alt: 'A sample photograph of a mother blessing her daughter' }
};
export default config;
