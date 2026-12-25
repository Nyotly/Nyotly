// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// First birthday: the guest pulls a wooden ring, a big foil 1 rises from behind the hill and three wooden safari toys roll past.
// Art: scripts/art/d_first_birthday.py. Demo date: Sunday 14 March 2027.
export const config = design({
  id: 'first-birthday-001', name: 'Safari Toy Parade', occasion: 'birthday', for: ['first-birthday'], titleSuffix: 'First birthday invitation',
  words: { name: 'Baby’s name', sub: 'Line below (e.g. turns one)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Pull the ring, raise the 1', style: 'Playful', palette: 'pastel',
    summary: 'A first birthday invitation: guests pull a wooden ring, a big golden 1 rises over the hill, and an elephant, a giraffe and a lion roll by on wheels.',
    features: ['Pull-the-ring opening', 'Original wooden safari toys', 'Cake time planned around the nap', 'Good to know for little guests', 'Countdown to the party', 'Venue with Google Maps', 'Guest RSVP with head count'] },
  fonts: ['Grandstander:wght@600;700;800', 'Nunito:wght@400;600;700;800'],
  palette: { sky: '#58B4DE', honey: '#F9B934', brick: '#E4683F', leaf: '#5FAE67', ink: '#1E3A4C' },
  look: { foot: 'scene', cover: 'poster', cards: 'tag', count: 'round', info: 'chips' },
  live: true, acts: { leave: [200, 360, 2.4], rsvp: { cam: [200, 420, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 190, dir: 1 }, kicker: 'One whole year', sayKick: 'Look who turns one', prompt: 'Pull the ring down', label: 'Invitation: a first birthday party',
    steps: [[80, 'up'], [650, 'roll']], nameAt: 1300, leaveAt: 4700, bits: { n: 26, cls: 'fb-conf' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Party time in', events: 'The little plan', venue: 'Where we are playing', info: 'For little guests', rsvp: 'Joining the parade?' },
  demo: {
    cover: { partnerA: 'Tara', subtitle: 'turns one', heading: 'Our first safari party', message: 'Twelve months, eight teeth and one very good wave. Come and meet her properly, over cake.', date: '2027-03-14', time: '11:00', city: 'Nashik, Maharashtra' },
    invite: { greeting: 'Dear family and friends', hosts: 'Meenal & Rohit Kulkarni (demo)', request: 'invite you and your children to the first birthday of our daughter', message: 'We have kept it to a short morning, because the birthday girl sleeps at half past one.' },
    events: [['Toys and hellos', '11:00', '12:00', 'A soft mat, blocks and a ball pit for babies. A colouring table for older children.'], ['One cake, one candle', '12:00', '12:20', 'We sing, she stares at the flame, and her grandmother helps to blow.'], ['Lunch together', '12:20', '13:30', 'Masale bhaat, puri bhaji, soft khichdi for babies and mango shrikhand.']],
    venue: ['Kulkarni garden (demo)', 'Gangapur Road, Nashik, Maharashtra', 'Green gate beside the plant nursery (demo)'],
    info: [['kids', 'Baby corner', 'A quiet room for feeding, changing and naps.'], ['food', 'Food', 'All vegetarian. Tell us about any allergy.'], ['dress', 'Wear', 'Something you can sit on the grass in.'], ['gift', 'Gifts', 'A book you loved as a child is plenty.']],
    rsvp: 'Tell us how many grown-ups and how many little ones.', deadline: '2027-03-08', closing: ['See you at the parade', 'Thank you for every visit, call and lullaby in her first year.', 'Tara, Meenal & Rohit']
  }
});
export default config;
