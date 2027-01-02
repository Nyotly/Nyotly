import { design } from '../../kit.js';
// Movie night: the big bedsheet has come off one peg. The guest lifts the corner and pegs it back; the projector finds it, and the title comes up (own.js). The film is our own; no real film or studio appears.
// Artwork: lit projector, popcorn and courtyard things made by scripts/art/lit. No fixed date in the year; sample date Saturday, 4 December 2027.
export const config = design({
  id: 'movie-night-001', name: 'Bedsheet Cinema', occasion: 'parties', for: ['movie-night'], titleSuffix: 'Movie night invitation',
  words: { name: 'Name of the movie night', sub: 'Line below (e.g. two films, one bedsheet)', date: 'Show date', time: 'Gates open' },
  card: { opens: 'Peg the screen back up', style: 'Playful', palette: 'dark',
    summary: 'A movie night invitation: the big bedsheet has come off one peg. Your guest lifts the corner and pegs it back, the projector finds it, and the title of your evening comes up.',
    features: ['A bedsheet to peg back up', 'A silent film with captions', 'Your words on a title card', 'Days on the film countdown', 'Popcorn, hand shadows and an interval plate', 'Photos in a ring of bulbs', 'A scooter through the dark lanes', 'Folding cinema seats for your notes', 'The guest’s name in the titles', 'Neighbours’ windows to switch off'] },
  fonts: ['Limelight', 'Karla:wght@400;500;600;700;800'],
  palette: { night: '#0B2C33', sheet: '#FFF3DA', amber: '#FFC45A', popcorn: '#D9402F', teal: '#1B5E64' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T09:44:00Z',
  opening: { kicker: 'One corner is loose', sayKick: 'Now showing', prompt: 'Peg the corner up', label: 'Invitation: movie night' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The lamp comes on in', events: 'Show times', venue: 'Where the screen is', info: 'House rules', rsvp: 'Keep a cushion for you?' },
  demo: {
    cover: { partnerA: 'Bedsheet Cinema', subtitle: 'Two films, one very large bedsheet', heading: 'Movie night', message: 'Mats in front, chairs at the back, popcorn in every hand.', date: '2027-12-04', time: '18:00', city: 'Himayatnagar, Hyderabad' },
    invite: { greeting: 'Dear neighbours and friends', hosts: 'Sameer, Pallavi & little Zoya', request: 'have washed the big bedsheet for', message: 'The projector is borrowed, the speakers are ours and the ending is a secret. Come early for a good mat.' },
    events: [['Popcorn and a seat', '18:00', '18:45', 'Butter, masala or caramel. Irani chai is on the side table.'], ['First show', '18:45', '20:30', 'An animated film for the children. Grown-ups may laugh too.'], ['Interval', '20:30', '21:15', 'Mirchi bajji, veg and chicken rolls, double ka meetha.'], ['Late show', '21:15', '23:30', 'An old black and white comedy, with subtitles, so the sound can go low after ten.', 'Socks and a shawl']],
    venue: ['Sri Nilaya courtyard', 'Street 9, Himayatnagar, Hyderabad', 'Blue gate, past the tailor\'s shop'],
    info: [['weather', 'It gets cold', 'December nights are chilly. Bring a blanket to share.'], ['etiquette', 'Phones', 'On silent, face down. No light during the show.'], ['kids', 'Small viewers', 'A quiet room with mattresses is ready upstairs.'], ['parking', 'Vehicles', 'Two-wheelers inside, cars on the main road please.']],
    rsvp: 'Tell us how many are coming. We are counting cushions and corn.', deadline: '2027-12-01', closing: ['Lights off at 6:45', 'If you know someone who always guesses the ending, bring them anyway.', 'Sameer, Pallavi & Zoya']
  }
});
config.demo.gallery = { show: true, title: 'In the front row', items: [{ photo: 'asset:sameer', caption: 'Sameer, who always guesses the ending' }, { photo: 'asset:zoya', caption: 'Zoya, asleep by the interval' }] };
config.assets = {
  sameer: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man in a cream shirt' },
  zoya: { src: '/assets/nyotly-birthday/02-children/girl-yellow-flower-crown-d.webp', alt: 'A sample photograph of a girl with a flower crown' }
};
export default config;
