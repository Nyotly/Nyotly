// The look this design had until 2026-12-30T01:54:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Spiritual retreat: morning mist on the young Ganga above Rishikesh. The guest holds the circle and breathes in with it; the mist
// parts, the sun comes up behind the snow peaks, and the breath goes out again as the host's name appears.
// Art: scripts/art/d_spiritual_retreat.py. No fixed festival: the demo uses 1–4 October 2027 (Friday to Monday, after the rains).
export const config = design({
  id: 'spiritual-retreat-001', name: 'First Breath', occasion: 'puja', for: ['spiritual-retreat'], titleSuffix: 'Spiritual retreat invitation',
  words: { name: 'Retreat, ashram or host name', sub: 'Line below (e.g. four quiet days)', date: 'First day of the retreat', time: 'Arrival time' },
  card: { opens: 'Hold and breathe in', style: 'Minimal', palette: 'light',
    summary: 'A spiritual retreat invitation: guests hold a circle and breathe in, the mist leaves the mountains, the sun rises over the river, and your retreat is announced.',
    features: ['Breathing-circle opening', 'Original Himalayan river scene', 'Day-by-day retreat plan', 'What to pack and how to reach', 'Venue with Google Maps', 'Guest RSVP', 'Quiet morning music'] },
  fonts: ['Tenor Sans', 'Karla:wght@400;600;700'],
  palette: { mist: '#EEF3EF', river: '#28596B', sage: '#7FA08C', dawn: '#F1C48F', ink: '#1E3A40' },
  look: { foot: 'scene', cover: 'full', cards: 'list', count: 'line', info: 'list', head: 'left' },
  live: true, acts: { leave: [200, 400, 2.4], rsvp: { cam: [200, 420, 400], ar: 1.1 } },
  opening: { act: 'hold', holdMs: 3200, kicker: 'A quiet invitation', sayKick: 'Come and be still at', prompt: 'Hold and breathe in', label: 'Invitation: a spiritual retreat by the river',
    steps: [[150, 'out'], [600, 'birds']], nameAt: 1500 },
  music: { mood: 'devotional', volume: .28 },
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
export default config;
