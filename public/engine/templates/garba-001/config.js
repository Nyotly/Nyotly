import { design } from '../../kit.js';
// Navratri & Garba Night: the ground from above. Rings of dancers in mirror-work chaniyas stand round the garbo, the pierced clay pot with
// a lamp inside; three claps bring in the three rings, and they turn anticlockwise, the way
// garba is danced (own.js). No dandiya sticks here on purpose.
// Art: scripts/art/d_garba.py and puja_pieces.py. Sharad Navratri 2027: Thursday 30 September to Friday 8 October (Navami), Vijayadashami 9 October
// (drikpanchang.com, prokerala.com). The demo is the third night, Saturday 2 October.
export const config = design({
  id: 'garba-001', name: 'Ring Round the Garbo', occasion: 'festivals', for: ['garba'], titleSuffix: 'Garba Night invitation',
  words: { name: 'Host, family or society name', sub: 'Line below (e.g. invites you to a night of garba)', date: 'Garba night date', time: 'Aarti time' },
  card: { opens: 'Clap three times', style: 'Traditional', palette: 'festive',
    summary: 'A Garba Night invitation seen from above: your guest claps three times, and with every clap a ring of mirror-work chaniyas comes in and turns round the garbo.',
    features: ['Three claps, three rings', 'Dancers that clap in time', 'Stitched border with mirrors', 'Days shining through the garbo', 'Cards under small torans', 'Photos in round mirrors', 'Ghungroo for the notes', 'Guest’s name sewn in thread', 'A chaniya to spin'] },
  fonts: ['Kumar One', 'Hind Vadodara:wght@400;500;600;700'],
  palette: { magenta: '#7E0D55', rani: '#E3126E', mirror: '#DDEBF3', marigold: '#FFC928', peacock: '#0B7F79' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T00:36:00Z',
  opening: { kickerHi: 'જય અંબે', kickerLang: 'gu', kicker: 'The garbo is lit', sayKick: 'Garba night with', prompt: 'Clap once', label: 'Invitation: Navratri and Garba Night' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'Last Navratri', items: [{ photo: 'asset:photo', caption: 'Ready for the first round' }, { photo: 'asset:mother', caption: 'Pinning the odhni' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  mother: { src: `${LIB}family-mother-hug.webp`, alt: 'A sample photograph of a mother and child' }
};
export default config;
