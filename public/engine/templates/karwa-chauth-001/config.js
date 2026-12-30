import { design } from '../../kit.js';
// Karwa Chauth: on a rooftop, the guest lifts the chhanni with both hands (mehndi, red and white chooda). The clouds part and the moon
// sits in the mesh, then the diya in the thali is lit. Art: scripts/art/d_karwa_chauth.py.
// Karwa Chauth 2027: Monday 18 October (Drik Panchang, New Delhi: puja 5:49 to 7:04 PM, moonrise 7:35 PM). Moon drawn as Krishna Chaturthi, a waning gibbous.
export const config = design({
  id: 'karwa-chauth-001', name: 'Chaand Raat ki Chhat', occasion: 'festivals', for: ['karwa-chauth'], titleSuffix: 'Karwa Chauth invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you for the puja and moonrise)', date: 'Karwa Chauth date', time: 'Puja time' },
  card: { opens: 'Pour the arghya, find the moon', style: 'Luxury', palette: 'royal',
    summary: 'Guests tip the karwa and pour the arghya into the thali; the water settles and the moon lies in it with your names. Inside, they lift the chhanni to the moon and the mehndi darkens round your letter.',
    features: ['Arghya poured by hand', 'Moon seen through the chhanni', 'Letter in darkening mehndi', 'Days on a turning moon', 'The evening on sets of bangles', 'Photos behind the mesh', 'A scooter across the city', 'Guest’s name in gota on velvet', 'The first sip of water'] },
  fonts: ['Yeseva One', 'Figtree:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { midnight: '#0B0C26', crimson: '#B3122F', wine: '#4A0C1F', silver: '#E4E6F2', moon: '#FFF6DA' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T09:00:00Z', first: '2026-12-25T22:16:00Z',
  opening: { kickerHi: 'शुभ करवा चौथ', kicker: 'The water is ready', sayKick: 'Moonrise with', prompt: 'Tip the karwa to the left', label: 'Invitation: Karwa Chauth puja and moonrise' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the puja', events: 'From mehndi to moonrise', venue: 'The rooftop', info: 'For the evening', rsvp: 'Will you watch the moon with us?', closing: 'See you under the moon' },
  demo: {
    cover: { partnerA: 'The Khurana Family', subtitle: 'invites you for the puja and the moonrise', heading: 'Karwa Chauth on the terrace', message: 'Come in your reds. We sit for the katha at sunset and climb up together when the moon is near.', date: '2027-10-18', time: '17:50', city: 'Rajouri Garden, New Delhi' },
    invite: { blessing: 'करवा चौथ की हार्दिक शुभकामनाएँ', greeting: 'Dear friends and neighbours', hosts: 'Poonam & Harish Khurana (demo)', request: 'invite you to keep Karwa Chauth with us', message: 'New brides are welcome to their first puja here. Husbands, please be on the terrace by half past seven, with water and something sweet.' },
    events: [['Mehndi & songs', '15:30', '17:15', 'A quiet afternoon with mehndi, bangles and old songs.', 'Red, maroon or pink'], ['Puja & katha', '17:50', '19:00', 'We sit in a circle, pass the thalis and hear the katha.'], ['Moonrise & arghya', '19:35', '20:15', 'Delhi moonrise is expected at 7:35 PM. We offer water from the karwa and open the fast.'], ['Dinner', '20:15', '22:30', 'Chole, paneer, puri, kheer and hot jalebi.']],
    venue: ['Khurana terrace (demo)', 'Rajouri Garden, New Delhi', 'Fourth floor, lift available (demo)'],
    info: [['gift', 'Your thali', 'Bring your own karwa and chhanni. We keep a few spare sets.'], ['weather', 'If it is cloudy', 'We will follow the time announced for Delhi and pray facing the moon.'], ['food', 'Food', 'Everything is vegetarian. Tell us about any allergy.'], ['parking', 'Parking', 'Please use the market parking, two minutes away.']],
    rsvp: 'Tell us how many are coming, so there is a thali place and a plate for everyone.', deadline: '2027-10-14', closing: ['See you under the moon', 'May your home be full of love and good health.', 'The Khuranas']
  }
});
config.demo.gallery = { show: true, title: 'Last year on the terrace', items: [{ photo: 'asset:mother', caption: 'Mehndi first' }, { photo: 'asset:photo', caption: 'After the moon came' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  mother: { src: `${LIB}family-mother-hug.webp`, alt: 'A sample photograph of a mother and child' },
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' }
};
export default config;
