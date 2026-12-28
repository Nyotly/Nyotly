// The look this design had until 2026-12-28T10:16:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// 21st birthday: an art deco hand fan. While the guest holds, its fifteen leaves open; a mirror-tile 21 rises above it and a key swings below.
// Art: scripts/art/d_21st_birthday.py. Demo date: Saturday 7 August 2027.
export const config = design({
  id: '21st-birthday-001', name: 'Fan and Mirror', occasion: 'birthday', for: ['21st-birthday'], titleSuffix: '21st birthday invitation',
  words: { name: 'Birthday name', sub: 'Line below (e.g. turns twenty-one)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Hold to open the fan', style: 'Luxury', palette: 'dark',
    summary: 'A 21st birthday invitation: guests press and hold, a black and coral art deco fan opens leaf by leaf, and a mirrored 21 rises above the name.',
    features: ['Hold-to-open deco fan', 'Mirror-tile 21 and swinging key', 'Separate artwork for laptops', 'Evening programme as tickets', 'Dress code', 'Venue with Google Maps', 'Guest RSVP'] },
  fonts: ['Limelight', 'Josefin Sans:wght@400;600;700'],
  palette: { black: '#15110F', champagne: '#EBD3A6', coral: '#FF7461', blush: '#FBE4D9', brass: '#A9803F' },
  look: { foot: 'wide', cover: 'frame', cards: 'ticket', count: 'strip', info: 'grid' }, coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 430, 2.6], rsvp: { cam: [200, 400, 360], ar: 1 } },
  opening: { act: 'hold', holdMs: 1500, kicker: 'An evening is folded in here', sayKick: 'Twenty-one looks good on', prompt: 'Press and hold the fan', label: 'Invitation: a 21st birthday evening',
    steps: [[60, 'rise'], [650, 'shine']], nameAt: 1100, leaveAt: 4600, bits: { n: 24, cls: 'dk-dust' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'The evening opens in', events: 'The evening', venue: 'The address', rsvp: 'Shall we save you a chair?' },
  demo: {
    cover: { partnerA: 'Ritika', subtitle: 'turns twenty-one', heading: 'Dress up, just this once', message: 'Dinner, a live trio and a mirror ball borrowed from her uncle’s attic.', date: '2027-08-07', time: '19:00', city: 'Kolkata, West Bengal' },
    invite: { greeting: 'Dear friends', hosts: 'Sharmila & Debashis Sen (demo)', request: 'request the pleasure of your company at the 21st birthday of our daughter', message: 'We gave her the key to the house years ago. This one is only for show.' },
    events: [['Arrivals', '19:00', '19:45', 'Lime sharbat, coffee and photographs by the mirror.', 'Black, with something coral'], ['Dinner', '19:45', '21:15', 'Seated, five courses, from kobiraji cutlet to mango mishti doi.'], ['Trio and dancing', '21:15', '23:00', 'Piano, double bass and drums. Cake at ten.']],
    venue: ['The Long Gallery (demo)', 'Ballygunge, Kolkata, West Bengal', 'Blue door opposite the tram depot (demo)'],
    info: [['parking', 'Parking', 'Valet at the front door from 6:45 PM.'], ['diet', 'Dinner', 'Tell us if you eat vegetarian, vegan or Jain.'], ['gift', 'Gifts', 'Please, only a note in her memory box.'], ['transport', 'Late ride', 'We will call your cab after the last song.']],
    rsvp: 'Seats are named, so please tell us who is coming with you.', deadline: '2027-07-25', closing: ['Until the fan opens', 'Wear the shoes you never get to wear.', 'The Sen family']
  }
});
export default config;
