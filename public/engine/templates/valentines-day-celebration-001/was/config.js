// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Valentine's Day: three open heart padlocks hang on a river bridge at dusk. Each key the guest turns clicks one shut;
// then the lamps come on along the bridge and the hosts' names appear. Valentine's Day is always 14 February (a Sunday in 2027).
// Art: scripts/art/d_valentines_day_celebration.py.
export const config = design({
  id: 'valentines-day-celebration-001', name: 'Love Lock Bridge', occasion: 'seasonal', for: ['valentines-day-celebration'], titleSuffix: 'Valentine’s Day invitation',
  words: { name: 'Couple or host name', sub: 'Line below the names', date: 'Date of the evening', time: 'Arrival time' },
  card: { opens: 'Turn three keys', style: 'Modern', palette: 'festive',
    summary: 'A Valentine’s Day invitation: guests turn three keys, three heart padlocks click shut on a river bridge, and the lamps come on at dusk.',
    features: ['Three-keys opening', 'Original dusk river scene', 'Evening programme', 'Countdown to the evening', 'Venue with Google Maps', 'Guest RSVP', 'Romantic music'] },
  fonts: ['Gloock', 'Figtree:wght@400;500;600;700'],
  palette: { blush: '#FBE4E3', raspberry: '#A3123F', plum: '#3E1240', lamp: '#FFC98A', rose: '#E86A86' },
  look: { foot: 'scene', cover: 'card', cards: 'tag', count: 'round', info: 'list' },
  live: true, acts: { leave: [200, 520, 2.4], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'Three locks, three keys', sayKick: 'Be our Valentines', prompt: 'Turn the three keys', label: 'Invitation: a Valentine’s Day evening',
    steps: [[150, 'lamps'], [500, 'hearts']], nameAt: 1300, bits: { n: 16, cls: 'vhearts' } },
  music: { mood: 'romantic' },
  titles: { countdown: 'Until the lamps come on', events: 'The evening', venue: 'By the river', info: 'Before you come', rsvp: 'Shall we save you a seat?' },
  demo: {
    cover: { partnerA: 'Marisa', partnerB: 'Nolan', subtitle: 'invite you to a Valentine’s supper', heading: 'Sunday, by the river', message: 'Come with your sweetheart, your sister or your oldest friend. There is a chair for every kind of love.', date: '2027-02-14', time: '18:00', city: 'Panaji, Goa' },
    invite: { blessing: '', greeting: 'Dear friends', hosts: 'Marisa & Nolan Pereira (demo)', request: 'ask for the pleasure of your company at supper', message: 'Ten years ago we shared an umbrella on this river walk. This Valentine’s Day we want to share a long table there with the people we love.' },
    events: [['Sunset & small locks', '18:00', '19:00', 'Take a lock from the basket, write two names on it and hang it on our garden rail.', 'Any shade of pink or red'], ['Supper at one long table', '19:15', '21:00', 'Prawn curry, mushroom xacuti, warm poi and a very large chocolate cake.'], ['Slow songs', '21:00', '22:30', 'A guitar, a small floor and requests on paper slips.']],
    venue: ['The Boathouse Garden (demo)', 'River Road, Panaji, Goa', 'Two lanes behind the old post office (demo)'],
    info: [['info', 'Singles are welcome', 'This is a supper for friends as much as for couples.'], ['diet', 'Food', 'Vegetarian and seafood. Tell us about any allergy.'], ['weather', 'Evening air', 'We sit outside. It gets breezy after eight.'], ['transport', 'Getting home', 'We will help you book a cab after the last song.']],
    rsvp: 'Tell us how many chairs to pull up.', deadline: '2027-02-08', closing: ['See you when the lamps are lit', 'Bring someone you love, or come and find us.', 'Marisa & Nolan']
  }
});
export default config;
