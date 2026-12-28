// The look this design had until 2026-12-25T21:08:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Wedding reception: a moonlit palace porch. One touch: the car draws up, the carpet rolls down the steps to its door and the
// chandelier lights in the hall. Art: scripts/art/d_reception.py.
// Demo date: Sunday 21 November 2027, two evenings after the wedding (a reception has no ritual muhurat).
export const config = design({
  id: 'reception-001', name: 'Orchid Palace', occasion: 'wedding', wedding: true, price: 999, for: ['reception'], titleSuffix: 'Wedding reception invitation',
  card: { opens: 'Welcome the couple’s car', style: 'Luxury', palette: 'royal',
    summary: 'A palace reception invitation: one touch brings the couple’s car to the steps, a carpet rolls down to its door and the chandelier lights in the hall.',
    features: ['Car, carpet and chandelier opening', 'Original palace and white orchid artwork', 'Reception programme with dress code', 'Both families named', 'Countdown to the evening', 'Venue with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Bodoni Moda:ital,opsz,wght@0,6..96,400;0,6..96,500;1,6..96,400', 'Jost:wght@400;500;600;700'],
  palette: { ink: '#0B1636', royal: '#1F3D86', silver: '#DCE6F5', pearl: '#F1F5FB', orchid: '#7C6BC4' },
  look: { foot: 'wide', cover: 'full', cards: 'list', count: 'big', info: 'list' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 400, 2.6], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'The doors are open', sayKick: 'Please welcome', prompt: 'Tap to welcome the couple', label: 'Invitation: a wedding reception',
    steps: [[50, 'car'], [1050, 'carpet'], [2150, 'lit']], nameAt: 2600, leaveAt: 6000, bits: { n: 18, cls: 'rcSpark' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'The evening begins in', events: 'The evening', family: 'With our families', venue: 'The palace', info: 'For our guests', rsvp: 'May we expect you?', closing: 'With love and thanks' },
  demo: {
    cover: { partnerA: 'Sravani', partnerB: 'Karthik', heading: 'The wedding reception of', message: '', date: '2027-11-21', time: '19:00', city: 'Hyderabad, Telangana' },
    invite: { greeting: 'Dear family and friends', hosts: 'Smt. Padma & Sri Raghava Rao (demo)', request: 'request the pleasure of your company at the reception of', message: 'They marry on Friday, 19 November, with our elders beside them. Please join us on Sunday to bless them and share dinner.', connector: 'and' },
    events: [['Arrival of the couple', '19:00', '19:30', 'Doors open at half past six; please be seated by seven. The nadaswaram will tell you they are here.', 'Silk, bandhgala or evening formals'], ['Blessings & photographs', '19:30', '21:00', 'Come up to the stage at any time. A string quartet plays in the gallery.'], ['Dinner in the long hall', '20:00', '22:30', 'Hyderabadi, Telangana and Andhra dishes, with a separate vegetarian hall.']],
    family: { brideTitle: 'Daughter of', brideFamily: 'Smt. Lakshmi & Sri Venkat Reddy, Warangal', groomTitle: 'Son of', groomFamily: 'Smt. Padma & Sri Raghava Rao, Hyderabad', message: '' },
    venue: ['Neelam Mahal (demo)', 'Banjara Hills, Hyderabad, Telangana', 'Main gate beside the clock tower (demo)'],
    info: [['parking', 'Arriving by car', 'Valets meet you at the porch from 6:30 PM.'], ['accessible', 'Step-free entry', 'The east door has a ramp and a lift. Wheelchairs are ready.'], ['camera', 'Photographs', 'Take as many as you like. We will share the album link later.'], ['gift', 'Gifts', 'Your presence is our gift. We request no boxed gifts.']],
    rsvp: 'Kindly reply so that we can seat your family together.', deadline: '2027-11-12', closing: ['With love and thanks', 'Your blessings brought us here. We look forward to greeting you at the door.', 'Sravani & Karthik']
  }
});
export default config;
