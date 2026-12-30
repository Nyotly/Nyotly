import { design } from '../../kit.js';
// Dandiya: raas is danced with two sticks (Garba is danced with the hands, round a lamp). The guest swings one
// ribbon-wrapped dandiya against the other; on the third strike the plot is lit and the circle dances (own.js).
// Art: scripts/art/d_dandiya.py and puja_pieces.py. Sharad Navratri 2027: Thursday 30 September to Friday 8 October; Dussehra 9 October (Drik Panchang).
// The demo is the Saturday inside it, 2 October 2027 (third night).
export const config = design({
  id: 'dandiya-001', name: 'Dandiya Beats', occasion: 'festivals', for: ['dandiya'], titleSuffix: 'Dandiya Night invitation',
  words: { name: 'Host, family or club name', sub: 'Line below (e.g. invites you to dandiya raas)', date: 'Date of the dandiya night', time: 'Gates open at' },
  card: { opens: 'Strike three times', style: 'Playful', palette: 'dark',
    summary: 'A Dandiya Night invitation: your guest swings one stick against the other. Sparks fly, the lights come on, and on the third strike the whole circle is dancing.',
    features: ['Sticks that strike and spark', 'A circle that turns at a touch', 'Neon round the letter', 'Days on a stack of speakers', 'The night as records', 'Photos hung from the sticks', 'Auto through the city lights', 'Guest’s name in neon', 'A game to keep the beat'] },
  fonts: ['Shrikhand', 'Hind Vadodara:wght@400;500;600;700'],
  palette: { night: '#170A38', pink: '#FF3D9A', lime: '#C6F432', cyan: '#2FD9E8', sun: '#FFC22E' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'દાંડિયા રાસ', kickerLang: 'gu', kicker: 'Swing it, strike it', sayKick: 'Come and play dandiya with', prompt: 'Pull the stick across', label: 'Invitation: Dandiya Night' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'First beat in', events: 'The night', venue: 'Find the plot', info: 'Before you dance', rsvp: 'Are you in the circle?' },
  demo: {
    cover: { partnerA: 'Nupur & Jigar Trivedi', subtitle: 'invite you to a night of dandiya raas', heading: 'Navratri 2027 · third night', message: 'Two sticks, one big circle and a live dhol. Come dressed up and stay till the last taal.', date: '2027-10-02', time: '19:30', city: 'Vadodara, Gujarat' },
    invite: { blessing: 'જય માતાજી', greeting: 'Dear friends and neighbours', hosts: 'Nupur & Jigar Trivedi (demo)', request: 'are booking one whole circle for the people they love', message: 'Bring your partner, your cousins or only yourself. In raas you change partners all night, so nobody stands alone.' },
    events: [['Mataji’s aarti', '19:30', '20:00', 'We begin together with the aarti and prasad.', 'Chaniya choli, kediyu or anything bright'], ['Learn the steps', '20:00', '20:45', 'A short, slow class for first-timers and children.'], ['Dandiya raas', '21:00', '23:45', 'Live dhol and singers. The best-dressed pair wins a silver-tipped set of sticks.']],
    venue: ['Navrang Party Plot (demo)', 'Gotri Road, Vadodara, Gujarat', 'Enter from the side lane (demo)'],
    info: [['gift', 'Sticks', 'We have extra pairs at the gate. Your own are welcome.'], ['dress', 'Shoes', 'Flat shoes or bare feet. The ground is swept and carpeted.'], ['food', 'Food', 'Fafda, dabeli and fasting food with sabudana.'], ['parking', 'Parking', 'Open ground behind the plot, free till midnight.']],
    rsvp: 'Tell us how many pairs of sticks to keep ready.', deadline: '2027-09-28', closing: ['See you in the circle', 'Rest your feet this week. You will need them on Saturday.', 'Nupur & Jigar']
  }
});
config.demo.gallery = { show: true, title: 'Last year’s circle', items: [{ photo: 'asset:photo', caption: 'Before the first taal' }, { photo: 'asset:kids', caption: 'They danced till midnight' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' }
};
export default config;
