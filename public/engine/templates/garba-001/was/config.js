// The look this design had until 2026-12-30T00:36:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Navratri & Garba Night: the ground from above. Rings of dancers in mirror-work chaniyas stand round the garbo, the pierced clay pot with
// a lamp inside; one touch and all three rings turn anticlockwise, the way garba is danced. No dandiya sticks here on purpose.
// Art: scripts/art/d_garba.py. Sharad Navratri 2027: Thursday 30 September to Friday 8 October (Navami), Vijayadashami 9 October
// (drikpanchang.com, prokerala.com). The demo is the third night, Saturday 2 October.
export const config = design({
  id: 'garba-001', name: 'Ring Round the Garbo', occasion: 'festivals', for: ['garba'], titleSuffix: 'Garba Night invitation',
  words: { name: 'Host, family or society name', sub: 'Line below (e.g. invites you to a night of garba)', date: 'Garba night date', time: 'Aarti time' },
  card: { opens: 'Touch, and the circles turn', style: 'Traditional', palette: 'royal',
    summary: 'A Garba Night invitation seen from above: guests touch the garbo lamp and three rings of mirror-work chaniyas begin to turn around it.',
    features: ['Turning-circles opening', 'Original chaniya, garbo and mirror-work art', 'Aarti, garba and late-night snack timings', 'Dress and footwear notes', 'Countdown to the first taal', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Kumar One', 'Hind Vadodara:wght@400;500;600;700'],
  palette: { magenta: '#7E0D55', rani: '#E3126E', mirror: '#DDEBF3', marigold: '#FFC928', peacock: '#0B7F79' },
  look: { foot: 'wide', cover: 'frame', cards: 'ticket', count: 'round', info: 'notes' }, coverWide: 'wide.svg', blessingLang: 'gu',
  live: 'wide', acts: { leave: [200, 504, 3], rsvp: { cam: [200, 502, 400], ar: 1 } },
  opening: { act: 'tap', kickerLang: 'gu', kickerHi: 'જય અંબે', kicker: 'The circle is ready', sayKick: 'Garba night with', prompt: 'Touch to start the garba', label: 'Invitation: Navratri and Garba Night',
    steps: [[60, 'turn'], [500, 'light']], nameAt: 1700, leaveAt: 5400, bits: { n: 24, cls: 'gbglint' } },
  music: { mood: 'festive' },
  titles: { countdown: 'First taal in', events: 'The night', venue: 'The ground', info: 'Come ready', rsvp: 'Will you be in the circle?' },
  demo: {
    cover: { partnerA: 'The Amin Parivar', subtitle: 'invites you to a night of garba', heading: 'Navratri 2027 · third night', message: 'Aarti first, then three circles: one for beginners, one for the fast ones and one for everybody’s ba.', date: '2027-10-02', time: '20:30', city: 'Vadodara, Gujarat' },
    invite: { blessing: 'જય અંબે', greeting: 'Dear friends and family', hosts: 'Hetal & Jignesh Amin (demo)', request: 'invite you to dance round the garbo with', message: 'The girls of our sheri painted the pot this week. It stays in the middle, lit, until the last dancer goes home.' },
    events: [['Aarti', '20:30', '21:00', 'We light the garbo and sing Jay Adhya Shakti together.'], ['Garba', '21:00', '23:45', 'Live dhol and singers. Be taali, tran taali, then dodhiyu.', 'Chaniya choli or kediyu'], ['Fafda jalebi', '23:45', '00:30', 'Hot from the stall by the gate, with tea.']],
    venue: ['Amin Farm lawn (demo)', 'Old Padra Road, Vadodara, Gujarat', 'Look for the lit torans (demo)'],
    info: [['dress', 'Footwear', 'The circle is danced barefoot. There is a shoe stand by the gate.'], ['info', 'New to garba?', 'Come at eight. My sister teaches the steps for half an hour.'], ['food', 'Fasting', 'Farali snacks and fruit are kept on a separate table.'], ['parking', 'Parking', 'In the school ground across the road.']],
    rsvp: 'A count helps us draw the circles the right size.', deadline: '2027-09-28', closing: ['See you in the circle', 'Drink water, stay in your circle and clap loudly.', 'The Amin Parivar']
  }
});
export default config;
