import { design } from '../../kit.js';
// Rang Panchami: Nashik fills its rahads, old square stone tanks, with flower colour only for this day. The guest bends, lets go and jumps in (own.js).
// Art: scripts/art/d_rang_panchami.py and puja_pieces.py. Rang Panchami 2027: Saturday 27 March (prokerala.com, bhaktibharat.com, hindu-blog.com);
// Phalgun Krishna Panchami, 26 March midday to 27 March midday.
export const config = design({
  id: 'rang-panchami-001', name: 'Jump In', occasion: 'festivals', for: ['rang-panchami'], titleSuffix: 'Rang Panchami invitation',
  words: { name: 'Host, family or group name', sub: 'Line below (e.g. invites you to play Rang Panchami)', date: 'Rang Panchami date', time: 'Colours start at' },
  card: { opens: 'Jump into the colour tank', style: 'Playful', palette: 'festive',
    summary: 'A Rang Panchami invitation: guests bend, let go and jump into a wada’s stone colour tank. The splash fills the screen and your name is under it.',
    features: ['Jump-in opening', 'Pichkari that hits where you touch', 'Countdown in a brass barrel', 'Wet footprints between events', 'Photos afloat in the tank', 'Five colours that run to your gate', 'Water balloons with notes inside', 'A bucket with the guest’s name', 'Halgi to beat at the end'] },
  fonts: ['Shrikhand', 'Karla:wght@400;500;600;700', 'Baloo 2:wght@700'],
  palette: { sun: '#FFDC52', gulabi: '#E5106F', kesari: '#F4601A', jambhala: '#7A3EC8', hirva: '#159C5B', nila: '#1E6FD9' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerLang: 'mr', kickerHi: 'रंगपंचमी', kicker: 'The tank is full. Shoes off', sayKick: 'Rang Panchami with', prompt: 'Hold to bend, let go to jump', label: 'Invitation: Rang Panchami' },
  blessingLang: 'mr', order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The barrel is filling', events: 'A morning in the wada', venue: 'Find our gate', info: 'Good to know', rsvp: 'Shall we fill one for you?' },
  demo: {
    cover: { partnerA: 'The Gaidhani Family', subtitle: 'invites you to play Rang Panchami', heading: 'Five days after Holi', message: 'In Nashik the real day of colours is Rang Panchami. Come to our wada and jump in with us.', date: '2027-03-27', time: '09:30', city: 'Nashik, Maharashtra' },
    invite: { blessing: 'रंगपंचमीच्या हार्दिक शुभेच्छा', greeting: 'Dear friends', hosts: 'Ashwini & Kedar Gaidhani (demo)', request: 'invite you to a morning of water and colour with', message: 'Our city still opens its old rahads on this day. We have a smaller tank in our court, warm water, and colour made from flowers.' },
    events: [['Misal & chaha', '09:30', '10:15', 'Eat first. Nashik misal, pav and hot tea on the front steps.'], ['Rang Panchami', '10:15', '12:30', 'Pichkaris, the colour tank and a halgi to dance to.', 'Old white cotton'], ['Bath & lunch', '13:00', '15:00', 'Hot water for everyone, then puran poli, katachi amti and rice.']],
    venue: ['Gaidhani Wada (demo)', 'Panchavati, Nashik, Maharashtra', 'The blue door near the old banyan (demo)'],
    info: [['info', 'New to this?', 'Rang Panchami is the fifth day after the Holi full moon. Here it is the main day to play.'], ['gift', 'Colours', 'We make them from flowers. Please bring no dyes or oil paints.'], ['kids', 'Children', 'A small tub and small pichkaris are kept apart for them.'], ['parking', 'Parking', 'By the river road. The old lanes close by ten.']],
    rsvp: 'Tell us how many pichkaris to keep ready.', deadline: '2027-03-23', closing: ['Bring a spare set of clothes', 'You will need it. We will keep the poli warm.', 'The Gaidhanis']
  }
});
config.demo.gallery = { show: true, title: 'Fished out from last year', items: [{ photo: 'asset:friends', caption: 'Before anyone got wet' }, { photo: 'asset:kids', caption: 'The two who would not come out' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  friends: { src: `${LIB}family-friends-surprise.webp`, alt: 'A sample photograph of friends together' },
  kids: { src: `${LIB}family-children-bubbles.webp`, alt: 'A sample photograph of children playing' }
};
export default config;
