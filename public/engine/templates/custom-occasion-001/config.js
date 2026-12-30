import { design } from '../../kit.js';
// Any occasion: a flat paper lantern with a tassel. The guest pulls it down; the pleats open, the light comes on and your event name is inside (own.js). All headings are neutral and can be changed.
// Artwork: lit paper lanterns made by scripts/art/lit/jalsa.py. Sample date: Saturday, 4 December 2027.
export const config = design({
  id: 'custom-occasion-001', name: 'Sun, Moon and Star', occasion: 'personal', for: ['custom-occasion'], titleSuffix: 'Invitation',
  words: { name: 'Name of the event', sub: 'Line below the name', date: 'Date', time: 'Start time' },
  card: { opens: 'Pull the lantern open', style: 'Modern', palette: 'light',
    summary: 'An invitation for any occasion: a paper lantern, folded flat. Your guest pulls the tassel, the pleats open one by one, the light comes on, and there is the name of your event.',
    features: ['A paper lantern to open', 'Suits any event, big or small', 'Lanterns over your own table', 'Your words in cut paper', 'Days on a pleated fan', 'A door, a curtain and a dinner by candle', 'Photos unfolded from paper', 'A balloon to your place', 'A key tag with the guest’s name', 'A lantern to let go at the end'] },
  fonts: ['Fraunces:opsz,wght@9..144,500;9..144,600', 'Outfit:wght@400;500;600;700'],
  palette: { teal: '#146169', apricot: '#F6A873', orange: '#E9824A', cream: '#FFF4E6', mist: '#B4D9D5' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'It is folded flat', sayKick: 'You are invited to', prompt: 'Pull the tassel down', label: 'Invitation' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Counting the days', events: 'The plan', venue: 'Where to find us', info: 'Good to know', rsvp: 'Will you join us?' },
  demo: {
    cover: { partnerA: 'An Evening at Ours', subtitle: 'with Kavya and Daniel', heading: 'You are invited', message: 'Good food, good company and a few surprises. All we need now is you.', date: '2027-12-04', time: '18:00', city: 'Bengaluru, Karnataka' },
    invite: { blessing: '', greeting: 'Dear friends', hosts: 'Kavya & Daniel', request: 'would love your company at', message: 'Use this space to tell your guests what the day is about, who will be there and why it matters to you. A few honest lines are enough.' },
    events: [['Welcome', '18:00', '18:45', 'Come in, find a corner you like and meet everyone.'], ['The main moment', '18:45', '20:00', 'Please be seated by a quarter to seven.', 'Smart and comfortable'], ['Dinner together', '20:00', '22:00', 'Long tables, warm plates and time to talk.']],
    venue: ['The Courtyard House', 'Richmond Town, Bengaluru, Karnataka', 'Opposite the small park'],
    info: [['parking', 'Parking', 'Inside the gate, on the left.'], ['food', 'Food', 'Vegetarian and non-vegetarian. Tell us about allergies.'], ['kids', 'Children', 'Welcome, with a quiet room upstairs.'], ['accessible', 'Access', 'Step-free from the gate to the table.']],
    rsvp: 'Please reply so that we can keep a place for you.', deadline: '2027-11-27', closing: ['See you there', 'Thank you for making time for us.', 'Kavya & Daniel']
  }
});
config.demo.gallery = { show: true, title: 'The two of us', items: [{ photo: 'asset:kavya', caption: 'Kavya, who lit all of these' }, { photo: 'asset:daniel', caption: 'Daniel, who holds the ladder' }] };
config.assets = {
  kavya: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman in a floral top' },
  daniel: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man in a denim shirt' }
};
export default config;
