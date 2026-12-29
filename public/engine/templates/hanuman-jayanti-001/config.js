import { design } from '../../kit.js';
// Hanuman Jayanti: he was born at sunrise and leapt at the sun, thinking it a ripe fruit. The guest leaps with him, past the forest
// and the clouds, until the red fruit fills the sky and the gada comes down before it (own.js). He is not drawn.
// Art: scripts/art/d_hanuman_jayanti.py and puja_pieces.py. Hanuman Jayanti (Chaitra Purnima) 2027: Tuesday 20 April. Telugu and Tamil dates differ.
export const config = design({
  id: 'hanuman-jayanti-001', name: 'Sun Like a Fruit', occasion: 'puja', for: ['hanuman-jayanti'], titleSuffix: 'Hanuman Jayanti invitation',
  words: { name: 'Temple, group or family name', sub: 'Line below (e.g. invites you for the sunrise janma)', date: 'Hanuman Jayanti date', time: 'First kirtan or aarti time' },
  card: { opens: 'Leap at the sun', style: 'Traditional', palette: 'festive',
    summary: 'A Hanuman Jayanti invitation: guests leap past the forest and the clouds to a sun like a ripe fruit, and the gada comes down before it with your name.',
    features: ['Three leaps to the sun', 'A gada that shakes the hill', 'Invitation on a shendur wall', 'Wrestlers’ stone countdown', 'The day on a lamp tower', 'Photos in a wall calendar', 'One leap to the mandir', 'Notes on the mountain of herbs', 'The guest’s name on rui leaves', 'A langur at the laddoos'] },
  fonts: ['Rozha One', 'Mukta:wght@400;500;600;700;800'],
  palette: { peach: '#FFF1E3', sindoor: '#C4210F', kesari: '#FF8A1E', plum: '#4E0F35', forest: '#2F5A3C' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'जय बजरंगबली', kicker: 'He saw a ripe fruit in the sky', sayKick: 'Hanuman Jayanti at', prompt: 'Swipe up to leap', label: 'Invitation: Hanuman Jayanti' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Days to sunrise', events: 'From dawn to the palkhi', venue: 'The temple', info: 'Good to know', rsvp: 'Will you come at dawn?' },
  demo: {
    cover: { partnerA: 'Shri Maruti Mandir', subtitle: 'invites you for the sunrise janma', heading: 'Hanuman Jayanti 2027', message: 'Come in the dark, sing the kirtan, and be there when the first sun touches the gada.', date: '2027-04-20', time: '05:00', city: 'Satara, Maharashtra' },
    invite: { blessing: '॥ श्री हनुमते नमः ॥', greeting: 'Dear devotees and neighbours', hosts: 'Vasant Jagtap & Meera Shinde, for the temple trust (demo)', request: 'invite you to celebrate the birth of Hanuman at', message: 'He was born as the sun came up, so we start early. The kirtankar will finish the story just as the light arrives.' },
    events: [['Kirtan', '05:00', '06:10', 'The story of Anjani and her son, told and sung.'], ['Janma at sunrise', '06:15', '07:30', 'Flowers, shankh and aarti. Sunthavda prasad for everyone.', 'Saffron or white'], ['Shendur & Hanuman Chalisa', '08:00', '10:00', 'Shendur and oil are offered. We read the Chalisa eleven times.'], ['Mahaprasad & palkhi', '12:00', '19:30', 'Lunch from noon. The palkhi leaves the temple at half past five.']],
    venue: ['Shri Maruti Mandir (demo)', 'Below Ajinkyatara, Satara, Maharashtra', 'Beside the old wrestling ground (demo)'],
    info: [['gift', 'Offerings', 'Rui leaf garlands, coconut or a little oil. Nothing else is needed.'], ['clock', 'Come early', 'Sunrise is near a quarter past six. The gates open at half past four.'], ['food', 'Mahaprasad', 'Simple vegetarian lunch, no onion or garlic.'], ['parking', 'Parking', 'On the wrestling ground, until noon.']],
    rsvp: 'Tell us how many are coming, so the kitchen can cook for all.', deadline: '2027-04-17', closing: ['Jai Bajrangbali', 'May he give you strength, courage and a light heart. See you before the sun.', 'Shri Maruti Mandir Trust']
  }
});
config.demo.gallery = { show: true, title: 'Before the sun, last year', items: [{ photo: 'asset:kids', caption: 'First in the prasad line' }, { photo: 'asset:three', caption: 'Aaji and Ajoba, up at four with him' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' },
  three: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of grandparents giving a blessing' }
};
export default config;
