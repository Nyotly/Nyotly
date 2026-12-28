// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Wedding cocktail: an Art Deco rooftop bar. One touch opens the brass spout; the coupe tower fills level by level and the city's
// windows light with it. No drink or brand is named and a zero-proof bar is offered. Art: scripts/art/d_wedding_cocktail.py.
// Demo date: Saturday 4 December 2027, the evening before the wedding (a cocktail party has no fixed calendar date).
export const config = design({
  id: 'wedding-cocktail-001', name: 'Coupe Tower', occasion: 'engagement', for: ['wedding-cocktail'], titleSuffix: 'Wedding cocktail invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Cocktail date', time: 'Start time' },
  card: { opens: 'Pour the first round', style: 'Luxury', palette: 'dark',
    summary: 'An Art Deco cocktail invitation: one touch starts the pour, a tower of coupes fills level by level, and the city behind the rooftop bar lights up.',
    features: ['Pour-the-tower opening', 'Original Art Deco skyline and brass bar', 'Evening programme with dress code', 'Countdown to the evening', 'Venue with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Poiret One', 'Josefin Sans:wght@400;600;700'],
  palette: { emerald: '#063D31', velvet: '#0E6B54', brass: '#F3D58C', marble: '#F7F2E6', amber: '#F09A4A' },
  look: { foot: 'wide', cover: 'frame', cards: 'panel', count: 'line', info: 'grid' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 360, 2.4], rsvp: { cam: [200, 460, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'The rooftop is open', sayKick: 'Raise a glass to', prompt: 'Tap to pour', label: 'Invitation: a wedding cocktail evening',
    steps: [[150, 'l0'], [750, 'l1'], [1250, 'l2'], [1750, 'l3'], [2300, 'lit']], nameAt: 2300, leaveAt: 5600, bits: { n: 24, cls: 'wcFizz' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'The rooftop opens in', events: 'The evening', venue: 'Take the lift up', info: 'Before you arrive', rsvp: 'Shall we set your glass?', closing: 'Until the toast' },
  demo: {
    cover: { partnerA: 'Rohini', partnerB: 'Zubin', subtitle: 'invite you to cocktails before the wedding', heading: 'One rooftop, one evening', message: 'Good music, small plates and a tower of glasses.', date: '2027-12-04', time: '19:30', city: 'Mumbai, Maharashtra' },
    invite: { greeting: 'Dear friends', hosts: 'The Nairs & the Batliwalas (demo)', request: 'would love your company at the cocktail evening of', message: 'The ceremonies begin the next morning. This evening is for old friends, slow songs and stories that only you can tell.', connector: '&' },
    events: [['Arrival & first pour', '19:30', '20:30', 'A live jazz trio, small plates and the coupe tower at eight.', 'Black tie with a touch of emerald'], ['Toasts', '20:30', '21:00', 'Two short speeches. Two, we promise.'], ['Supper & dancing', '21:00', '23:45', 'Parsi and Malabar plates, then dancing indoors in the terrace lounge.']],
    venue: ['The Meridian Terrace (demo)', 'Marine Lines, Mumbai, Maharashtra', 'Lift to the 21st floor (demo)'],
    info: [['info', 'Zero-proof bar', 'Every drink has a version without alcohol. Just ask.'], ['etiquette', 'Adults only', 'This evening is for grown-ups. We will see the little ones at the wedding.'], ['transport', 'Getting home', 'If you drink, please do not drive. Cabs and drivers wait at the lift lobby.'], ['weather', 'Outdoors', 'The terrace is breezy after ten. Carry a wrap.']],
    rsvp: 'We are counting glasses. Please let us know by the end of November.', deadline: '2027-11-28', closing: ['Until the toast', 'Come thirsty for good company. We will keep a glass for you.', 'Rohini & Zubin']
  }
});
export default config;
