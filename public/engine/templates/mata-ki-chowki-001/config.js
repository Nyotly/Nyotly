import { design } from '../../kit.js';
// Mata ki Chowki: the darbar at home. A wish is tied as a knot in a chunri and untied when it comes true;
// the guest unties it and the chunris part (own.js). Kalash, chunri and mukut stand for the Devi. No face or figure is drawn. Art: scripts/art/d_mata_ki_chowki.py and puja_pieces.py.
// A chowki can be held on any chosen day. Demo date: Saturday 10 April 2027, inside Chaitra Navratri (7 to 15 April 2027; Drik Panchang, Prokerala, Hindutone).
export const config = design({
  id: 'mata-ki-chowki-001', name: 'Laal Chunariya', occasion: 'puja', for: ['mata-ki-chowki'], titleSuffix: 'Mata ki Chowki invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you to Mata ki Chowki)', date: 'Chowki date', time: 'Jyot time' },
  card: { opens: 'Untie the knot of a wish', style: 'Traditional', palette: 'royal',
    summary: 'A Mata ki Chowki invitation: a wish was tied in a red chunri and it came true. Your guest pulls the loose end, the knot gives way, and the darbar opens.',
    features: ['A knot of thanks to untie', 'A chamar to wave at the darbar', 'Letter under a veil', 'Days inside a coconut', 'The evening on covered thalis', 'Photos with a gold-edged ribbon', 'A pinwheel that finds the way', 'Notes in little boxes of colour', 'Guest’s name tied to the grille', 'Her lion at the door'] },
  fonts: ['Rozha One', 'Martel Sans:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { chunri: '#C3143F', rani: '#8A0B34', gota: '#FFD98A', sindoor: '#E4305F', deep: '#4A0618' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T02:12:00Z',
  opening: { kickerHi: 'जय माता दी', kicker: 'A wish came true', sayKick: 'Mata ki Chowki with', prompt: 'Pull the loose end down', label: 'Invitation: Mata ki Chowki' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the jyot is lit', events: 'The evening', venue: 'Come to the darbar', info: 'Good to know', rsvp: 'Will you sit with us?' },
  demo: {
    cover: { partnerA: 'The Chadha Family', subtitle: 'invites you to Mata ki Chowki', heading: 'Jai Mata Di', message: 'It is the fourth evening of Chaitra Navratri. Come and sing with us.', date: '2027-04-10', time: '18:30', city: 'Rajouri Garden, New Delhi' },
    invite: { blessing: 'जय माता दी', greeting: 'Dear family and friends', hosts: 'Simran & Vikas Chadha (demo)', request: 'invite you to an evening in Mata Rani’s name', message: 'We kept a small wish last year and it came true. This chowki is our thank you, and we would like you beside us.' },
    events: [['Jyot & Ganesh vandana', '18:30', '19:15', 'Please be seated by half past six. The jyot is lit first.', 'Something red, if you like'], ['Mata ki bhetein', '19:15', '21:00', 'Pappu ji and his group (demo) sing. Requests are welcome.'], ['Aarti & bhog', '21:00', '21:30', 'Bring your family to the front for the aarti.'], ['Prasad & dinner', '21:30', '23:00', 'Halwa, puri and kale chane. A full vrat thali too.']],
    venue: ['Community hall, J Block (demo)', 'Rajouri Garden, New Delhi', 'Beside the children’s park (demo)'],
    info: [['etiquette', 'Head cover', 'We keep dupattas and rumals at the entrance.'], ['food', 'Food', 'Pure vegetarian, no onion or garlic. Vrat food is served apart.'], ['kids', 'Children', 'Little ones are welcome. There is a quiet room to sleep.'], ['parking', 'Parking', 'Behind the hall, from the park side.']],
    rsvp: 'Tell us how many of you will come, and how many are fasting.', deadline: '2027-04-07', closing: ['Jai Mata Di', 'Come as you are, and take the prasad home.', 'The Chadhas']
  }
});
config.demo.gallery = { show: true, title: 'At her door', items: [{ photo: 'asset:elder', caption: 'Nani, before the first bhent' }, { photo: 'asset:mother', caption: 'Asleep by the aarti' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' },
  mother: { src: `${LIB}family-mother-hug.webp`, alt: 'A sample photograph of a mother and child' }
};
export default config;
