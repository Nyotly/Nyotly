import { design } from '../../kit.js';
// Theme party, a seventies film night: a clapperboard on a hand-painted poster ground. The guest lifts the arm and lets go; it snaps and the picture begins (own.js). No real film, actor or song.
// Artwork: lit pieces made by scripts/art/lit/theme.py. Demo date: Saturday 3 April 2027 (free choice).
export const config = design({
  id: 'theme-party-001', name: 'Superhit', occasion: 'parties', for: ['theme-party'], titleSuffix: 'Theme party invitation', single: true,
  words: { name: 'Party name or host', sub: 'The theme in one line', date: 'Party date', time: 'Start time' },
  card: { opens: 'Snap the clapperboard', style: 'Playful', palette: 'festive',
    summary: 'A retro film party invitation: a clapperboard on a painted seventies poster. Your guest lifts the arm, lets it go with a snap, and the rays start turning.',
    features: ['A clapperboard to snap', 'A hero, a heroine and a villain', 'Letter typed as a script', 'Days on a film leader', 'A reel for every part of the evening', 'Photos tinted by hand', 'A two-tone car on its way', 'Briefcases with a disguise inside', 'A dressing room with the guest’s name', 'A projector that will not stop'] },
  fonts: ['Chango', 'Familjen Grotesk:wght@400;500;600;700'],
  palette: { orange: '#FF7A1A', mango: '#FFB52E', purple: '#4B148F', lime: '#C6F032', pink: '#FF4F8B' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T05:04:00Z',
  opening: { kicker: 'Quiet on the set', sayKick: 'First day, first show', prompt: 'Lift it, then let go', label: 'Invitation: a seventies film party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'First show in', events: 'Three reels', venue: 'The picture house', info: 'How to dress', rsvp: 'House full?' },
  demo: {
    cover: { partnerA: 'Superhit Saturday', subtitle: 'a seventies Hindi film party', heading: 'Tanvi and Harsh present', message: 'Big collars, bigger glasses, and a dance floor that forgives everything. Come as somebody from 1975.', date: '2027-04-03', time: '19:30', city: 'Jaipur, Rajasthan' },
    invite: { greeting: 'Ladies, gentlemen and villains', hosts: 'Tanvi & Harsh Mathur (demo)', request: 'have cast you in', message: 'There is no script. There is a costume trunk by the door for anyone who comes straight from work.' },
    events: [['Reel one: entry scene', '19:30', '20:30', 'Walk in slowly. There is a wind machine and somebody with a camera.', 'Bell-bottoms, polka dots, large sunglasses'], ['Reel two: dinner', '20:30', '21:45', 'Mirchi vada, pyaaz kachori, laal maas, gatte ki sabzi and cold kulfi.'], ['Reel three: song and dance', '21:45', '23:45', 'Only songs from 1970 to 1979, in the hall with the doors shut after ten. Best costume wins a very shiny trophy.']],
    venue: ['Mathur haveli courtyard (demo)', 'C-Scheme, Jaipur, Rajasthan', 'Look for the hand-painted board (demo)'],
    info: [['dress', 'The hero', 'Wide collar, scarf at the neck, sideburns if you can.'], ['dress', 'The heroine', 'Polka dots, winged eyeliner, hair as tall as it will go.'], ['dress', 'The villain', 'White suit, gold chain and one suspicious briefcase.'], ['info', 'No costume?', 'Come anyway. The trunk by the door has moustaches.']],
    rsvp: 'Tell us how many are coming, and who they are playing.', deadline: '2027-03-29', closing: ['The end? Not before the last song', 'Come in character and leave with sore feet.', 'Tanvi & Harsh']
  }
});
config.demo.gallery = { show: true, title: 'Two of the cast', items: [{ photo: 'asset:tanvi', caption: 'Tanvi, as herself' }, { photo: 'asset:harsh', caption: 'Harsh, as the villain’s accountant' }] };
config.assets = {
  tanvi: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman smiling' },
  harsh: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man with folded arms' }
};
export default config;
