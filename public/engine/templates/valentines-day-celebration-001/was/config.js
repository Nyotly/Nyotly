// The look this design had until 2026-12-30T11:52:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Valentine's Day: one heart padlock is already on the bridge rail, its key still in it. The guest pulls the key out and throws it in the river; the lamps come on along the bridge (own.js).
// Valentine's Day is always 14 February (a Sunday in 2027). Artwork: original NYOTLY drawings, in own.js.
export const config = design({
  id: 'valentines-day-celebration-001', name: 'Love Lock Bridge', occasion: 'seasonal', for: ['valentines-day-celebration'], titleSuffix: 'Valentine’s Day invitation',
  words: { name: 'Couple or host name', sub: 'Line below the names', date: 'Date of the evening', time: 'Arrival time' },
  card: { opens: 'Throw the key in the river', style: 'Modern', palette: 'festive',
    summary: 'A Valentine’s Day invitation: a heart padlock on a river bridge, its key still in it. Your guest pulls the key out, throws it in the water, and the lamps come on at dusk.',
    features: ['A key to throw in the river', 'Locks to hang on the rail', 'Letter folded into a heart', 'Days in a box of chocolates', 'An umbrella for every hour', 'Photos in a locket', 'A rowing boat to the door', 'Sugar hearts for your notes', 'A lock with the guest’s name', 'One coconut, two straws'] },
  fonts: ['Gloock', 'Figtree:wght@400;500;600;700'],
  palette: { blush: '#FBE4E3', raspberry: '#A3123F', plum: '#3E1240', lamp: '#FFC98A', rose: '#E86A86' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T03:40:00Z',
  opening: { kicker: 'One lock, one key, one river', sayKick: 'Be our Valentines', prompt: 'Pull the key out', label: 'Invitation: a Valentine’s Day evening' },
  music: { mood: 'romantic', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the lamps come on', events: 'The evening', venue: 'By the river', info: 'Before you come', rsvp: 'Shall we save you a seat?' },
  demo: {
    cover: { partnerA: 'Marisa', partnerB: 'Nolan', subtitle: 'invite you to a Valentine’s supper', heading: 'Sunday, by the river', message: 'Come with your sweetheart, your sister or your oldest friend. There is a chair for every kind of love.', date: '2027-02-14', time: '18:00', city: 'Panaji, Goa' },
    invite: { blessing: '', greeting: 'Dear friends', hosts: 'Marisa & Nolan Pereira', request: 'ask for the pleasure of your company at supper', message: 'Ten years ago we shared an umbrella on this river walk. This Valentine’s Day we want to share a long table there with the people we love.' },
    events: [['Sunset & small locks', '18:00', '19:00', 'Take a lock from the basket, write two names on it and hang it on our garden rail.', 'Any shade of pink or red'], ['Supper at one long table', '19:15', '21:00', 'Prawn curry, mushroom xacuti, warm poi and a very large chocolate cake.'], ['Slow songs', '21:00', '22:30', 'A guitar, a small floor and requests on paper slips.']],
    venue: ['The Boathouse Garden', 'River Road, Panaji, Goa', 'Two lanes behind the old post office'],
    info: [['info', 'Singles are welcome', 'This is a supper for friends as much as for couples.'], ['diet', 'Food', 'Vegetarian and seafood. Tell us about any allergy.'], ['weather', 'Evening air', 'We sit outside. It gets breezy after eight.'], ['transport', 'Getting home', 'We will help you book a cab after the last song.']],
    rsvp: 'Tell us how many chairs to pull up.', deadline: '2027-02-08', closing: ['See you when the lamps are lit', 'Bring someone you love, or come and find us.', 'Marisa & Nolan']
  }
});
config.demo.gallery = { show: true, title: 'In the locket', items: [{ photo: 'asset:marisa', caption: 'Ten years ago, more or less' }, { photo: 'asset:nolan', caption: 'His parents, still sharing an umbrella' }] };
config.assets = {
  marisa: { src: '/assets/nyotly-birthday/05-couples/couple-forties-maroon-c.webp', alt: 'A sample photograph of two people' },
  nolan: { src: '/assets/nyotly-birthday/05-couples/couple-fifties-green-saree-d.webp', alt: 'A sample photograph of two people laughing' }
};
export default config;
