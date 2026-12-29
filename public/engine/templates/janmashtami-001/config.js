import { design } from '../../kit.js';
// Janmashtami: a night of rain. The guest takes the basket across the Yamuna under the serpent's hoods (crown and feather stand for
// the child); the river rises, then makes way, the half moon of Ashtami comes out and Gokul lights its lamps (own.js).
// Art: scripts/art/d_janmashtami.py and puja_pieces.py. Krishna Janmashtami 2027: Wednesday 25 August, midnight puja on the night of 25 to 26 August.
export const config = design({
  id: 'janmashtami-001', name: 'Midnight in Mathura', occasion: 'puja', for: ['janmashtami'], titleSuffix: 'Janmashtami invitation',
  words: { name: 'Family, temple or group name', sub: 'Line below (e.g. invites you for the midnight janm)', date: 'Janmashtami date', time: 'Bhajan start time' },
  card: { opens: 'Take him across the river', style: 'Traditional', palette: 'royal',
    summary: 'A Janmashtami invitation: your guest takes the basket across the Yamuna on a night of rain. The river rises, then makes way, and Gokul lights its lamps.',
    features: ['River crossing that guests lead', 'Cradle to rock', 'Days in the eye of a feather', 'A flute to play', 'Doors that unbolt hour by hour', 'Butter over the photos', 'Small footprints that show the way', 'Notes in hanging pots', 'A feather writes the guest’s name', 'Peacock that dances in the rain'] },
  fonts: ['Yatra One', 'Hind:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { mist: '#E6F4EF', peacock: '#0B5C66', night: '#06303E', pitambar: '#F6B92B', gulabi: '#B0243C' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'जय कन्हैया लाल की', kicker: 'It is almost midnight', sayKick: 'Janmashtami with', prompt: 'Take him across the river', label: 'Invitation: Krishna Janmashtami' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the bhajan begins', events: 'The night, hour by hour', venue: 'Where the cradle hangs', info: 'Before you come', rsvp: 'Will you rock the cradle?' },
  demo: {
    cover: { partnerA: 'The Chaturvedi Family', subtitle: 'invites you for the midnight janm', heading: 'Shri Krishna Janmashtami', message: 'Sing with us through the evening, keep the fast if you wish, and take a turn at the cradle when the clock strikes twelve.', date: '2027-08-25', time: '21:00', city: 'Mathura, Uttar Pradesh' },
    invite: { blessing: '॥ श्री कृष्णाय नमः ॥', greeting: 'Dear family, friends and neighbours', hosts: 'Rekha & Brijmohan Chaturvedi (demo)', request: 'invite you to celebrate the birth of Laddu Gopal', message: 'Our jhula is out, the makhan is churned, and every child in the lane wants to be Kanha. Come early and stay past midnight.' },
    events: [['Bhajan & jhanki', '21:00', '23:30', 'Children show scenes from Gokul. Bring a dholak or manjira if you play.', 'Yellow or peacock blue'], ['Janm, abhishek & aarti', '23:45', '00:45', 'Panchamrit abhishek at midnight. Then everyone rocks the cradle in turn.'], ['Nandotsav', '09:00', '11:00', 'Makhan mishri, sweets and small gifts for the children.', '', '2027-08-26']],
    venue: ['Chaturvedi Haveli (demo)', 'Near Vishram Ghat, Mathura, Uttar Pradesh', 'Blue door beside the flower seller (demo)'],
    info: [['food', 'For the fast', 'Phalahar until midnight, then dhania panjiri and makhan mishri.'], ['kids', 'Little Kanhas', 'Come dressed up. We have spare flutes and mukuts.'], ['stay', 'Too late to go home?', 'Mattresses are laid out on the first floor.'], ['parking', 'Parking', 'Lanes are narrow. Leave cars at the ghat road.']],
    rsvp: 'Tell us how many of you will stay for midnight, so there is prasad for all.', deadline: '2027-08-22', closing: ['Nand ke anand bhayo!', 'May Kanha bring music, mischief and butter to your home. See you before twelve.', 'The Chaturvedis']
  }
});
config.demo.gallery = { show: true, title: 'Last year’s Kanhas', items: [{ photo: 'asset:kids', caption: 'Who took the butter?' }, { photo: 'asset:bless', caption: 'Ready by nine' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' },
  bless: { src: `${LIB}family-mother-blessing.webp`, alt: 'A sample photograph of a mother and child' }
};
export default config;
