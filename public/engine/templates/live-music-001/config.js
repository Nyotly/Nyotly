import { design } from '../../kit.js';
// Live music: a guitar case with two latches. The guest flips them, the lid swings back and the guitar lies there on red velvet (own.js). Cafe and musicians are invented.
// Artwork: lit pieces made by scripts/art/lit/gaana.py. No fixed date in the year. Demo: Friday, 16 July 2027 (monsoon in Kochi).
export const config = design({
  id: 'live-music-001', name: 'Up to Eleven', occasion: 'entertainment', for: ['live-music'], titleSuffix: 'Live Music invitation',
  words: { name: 'Gig or band name', sub: 'Line below (e.g. who is playing and where)', date: 'Gig date', time: 'Doors open at' },
  card: { opens: 'Flip the latches', style: 'Modern', palette: 'festive',
    summary: 'A live music invitation: a guitar case with two latches. Your guest flips them, the lid swings back, and the guitar lies there on red velvet with the name of the night above it.',
    features: ['Two latches to flip', 'A guitar that plays when touched', 'A set list taped to the floor', 'Days inside the sound hole', 'Coffee, microphone, guitar and tabla', 'Photos on torn posters', 'A bicycle in the rain', 'Plectrums for your notes', 'A table card with the guest’s name', 'A hat that goes round'] },
  fonts: ['Caprasimo', 'Karla:wght@400;500;600;700;800'],
  palette: { cream: '#FBF1E0', rust: '#B5451F', brown: '#3B1D12', amber: '#FFB454', leaf: '#5E7A5A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T06:35:00Z',
  opening: { kicker: 'Something is asleep in here', sayKick: 'Pull up a chair for', prompt: 'Flip the two latches', label: 'Invitation: live music' },
  music: { mood: 'romantic', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Doors open in', events: 'Who plays when', venue: 'Find the room', info: 'House notes', rsvp: 'Save me a table' },
  demo: {
    cover: { partnerA: 'Rain on Tin', subtitle: 'an unplugged night at Kappi House (demo)', heading: 'Forty chairs, two guitars', message: 'New songs in Malayalam and English, played close enough to hear the fingers on the strings.', date: '2027-07-16', time: '18:30', city: 'Fort Kochi, Kerala' },
    invite: { greeting: 'Dear friends and good listeners', hosts: 'Ann Mariam Tharakan & Nikhil Varrier (demo)', request: 'are playing a small set they call', message: 'We wrote most of these songs on one verandah during last year’s monsoon. Your table is held till seven.' },
    events: [['Doors and filter coffee', '18:30', '19:00', 'Find your table and order before the first song.'], ['Open mic', '19:00', '19:40', 'Five names, one song each. Sign up at the counter.'], ['Rain on Tin', '20:00', '21:30', 'Ann on vocals and guitar, Nikhil on guitar and tabla.']],
    venue: ['Kappi House, back room (demo)', 'Princess Street, Fort Kochi, Kerala', 'The rust-red door beside the bookshop (demo)'],
    info: [['food', 'Food', 'Appam, stew and banana fritters. Veg and non-veg.'], ['gift', 'Entry', 'Free. A hat goes round for the players.'], ['etiquette', 'Quiet, please', 'Phones on silent. Talk between songs.'], ['weather', 'It will rain', 'There is a stand for wet umbrellas.']],
    rsvp: 'The room seats forty. Tell us how many chairs to keep.', deadline: '2027-07-14', closing: ['One more song?', 'Ask us after the last set. We usually say yes.', 'Ann & Nikhil']
  }
});
config.demo.gallery = { show: true, title: 'On the wall', items: [{ photo: 'asset:ann', caption: 'Ann, vocals and the good guitar' }, { photo: 'asset:nikhil', caption: 'Nikhil, guitar, tabla, bad jokes' }] };
config.assets = {
  ann: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  nikhil: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
