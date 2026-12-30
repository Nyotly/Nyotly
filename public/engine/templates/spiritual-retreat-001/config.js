import { design } from '../../kit.js';
// Spiritual retreat: morning mist on the young Ganga above Rishikesh. The guest slides a buzzing phone into the
// basket by the door, a shawl falls over it, and the mist leaves the mountains (own.js).
// Art: scripts/art/d_spiritual_retreat.py. No fixed festival: the demo uses 1–4 October 2027 (Friday to Monday, after the rains).
export const config = design({
  id: 'spiritual-retreat-001', name: 'First Breath', occasion: 'puja', for: ['spiritual-retreat'], titleSuffix: 'Spiritual retreat invitation',
  words: { name: 'Retreat, ashram or host name', sub: 'Line below (e.g. four quiet days)', date: 'First day of the retreat', time: 'Arrival time' },
  card: { opens: 'Put the phone in the basket', style: 'Minimal', palette: 'light',
    summary: 'A spiritual retreat invitation: the phone buzzes, your guest slides it into the basket by the door, a shawl falls over it, and the mist leaves the lake.',
    features: ['A phone to put away', 'A bowl that rings over the water', 'Letter on an open page', 'Days in a circle that breathes', 'Four days on river stones', 'Photos like rings on a pond', 'A walk over the footbridge', 'Notes on room keys', 'Guest’s name on a slate', 'Stones to balance'] },
  fonts: ['Tenor Sans', 'Karla:wght@400;600;700'],
  palette: { mist: '#EEF3EF', river: '#28596B', sage: '#7FA08C', dawn: '#F1C48F', ink: '#1E3A40' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T01:54:00Z',
  opening: { kickerHi: '', kicker: 'It can wait four days', sayKick: 'Come and be still at', prompt: 'Slide it into the basket', label: 'Invitation: a spiritual retreat by the river' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until we meet', events: 'The four days', venue: 'By the river', info: 'Before you come', rsvp: 'Shall we keep a place for you?' },
  demo: {
    cover: { partnerA: 'Shaantivan Ashram', subtitle: 'Four quiet days by the Ganga', heading: 'Spiritual retreat', message: 'Meditation at sunrise, silence until noon, simple food and an evening by the river.', date: '2027-10-01', time: '15:00', city: 'Near Rishikesh, Uttarakhand' },
    invite: { blessing: '', greeting: 'Dear friend', hosts: 'Meenakshi Negi & the ashram family (demo)', request: 'invite you to a small retreat for twenty people', message: 'You do not need any experience. Beginners sit beside people who have practised for years. Phones rest in a basket until evening.' },
    events: [['Arrival & river aarti', '15:00', '18:45', 'Tea, your room, a short walk to the ghat, and aarti at sunset.', '', '2027-10-01'], ['Two days of stillness', '05:45', '20:30', 'Pranayama and sitting at sunrise, silence until noon, gentle yoga, evening satsang.', 'Loose cotton, a warm shawl', '2027-10-02'], ['Closing circle', '07:00', '11:00', 'One last sitting, breakfast together, and time to say goodbye slowly.', '', '2027-10-04']],
    venue: ['Shaantivan Ashram (demo)', 'Neelkanth Road, near Rishikesh, Uttarakhand', 'Across the footbridge, ten minutes on foot (demo)'],
    info: [['essentials', 'Pack', 'A shawl, walking shoes, a torch and a water bottle.'], ['food', 'Meals', 'Fresh sattvik food, three times a day. Tell us about allergies.'], ['stay', 'Rooms', 'Simple twin rooms with hot water. Bedding is ready for you.'], ['transport', 'Getting here', 'Dehradun airport is about an hour away. We can arrange a shared car.']],
    rsvp: 'There are twenty places. Please tell us if this is your first retreat.', deadline: '2027-09-10', closing: ['Come as you are', 'Bring nothing to prove. The river will do most of the talking.', 'Shaantivan Ashram']
  }
});
config.demo.gallery = { show: true, title: 'From the last circle', items: [{ photo: 'asset:elder', caption: 'First retreat, at sixty-eight' }, { photo: 'asset:bless', caption: 'The last morning' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' },
  bless: { src: `${LIB}family-mother-blessing.webp`, alt: 'A sample photograph of a mother and child' }
};
export default config;
