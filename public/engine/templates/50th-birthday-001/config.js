import { design } from '../../kit.js';
// Half Century: turn the plates to fifty, then bat for the last six runs. The evening is in overs, the notes are signalled by umpires, and the crowd does the wave.
export const config = design({
  id: '50th-birthday-001', name: 'Half Century', occasion: 'birthday', for: ['50th-birthday'], titleSuffix: '50th birthday invitation',
  words: { name: 'Birthday person’s name', sub: 'Line below the name (e.g. 50 not out)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Flip 49 over to 50', style: 'Playful', palette: 'dark',
    summary: 'A 50th birthday at the cricket ground: flip the scoreboard to fifty, bat for the last six runs, watch the replays, win the toss and start a wave in the crowd.',
    features: ['A scoreboard to flip by hand', 'A ball to hit for six', 'The invitation on a cricket sweater', 'A player card that shines as it tilts', 'The evening told in overs', 'A hand-hung countdown board', 'Photographs as TV replays', 'A throw across the field for directions', 'Umpires who signal the notes', 'A coin toss for the reply', 'A crowd that does the wave'] },
  fonts: ['Staatliches', 'Barlow:wght@400;500;600;700'],
  palette: { pitch: '#0B3A2C', grass: '#2E9152', amber: '#F6C445', cream: '#F2F0E4', ball: '#C93A2B' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T12:00:00Z',
  live: true,
  opening: { type: 'own', kicker: 'One run to go', sayKick: 'Raise your bats for', prompt: 'Flip both numbers', label: 'Invitation: a 50th birthday party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'First ball in', events: 'Order of play', venue: 'The ground', info: 'Team notes', rsvp: 'Are you in the side?', closing: 'Fifty, not out' },
  demo: {
    cover: { partnerA: 'Manish', subtitle: 'fifty, not out', heading: 'A half century', message: 'Fifty years at the crease, a few dropped catches, and still asking for one more over.', date: '2027-11-20', time: '18:30', city: 'Jaipur, Rajasthan' },
    invite: { blessing: '', greeting: 'Dear friends, family and old teammates', hosts: 'Sunita, Kavya & Dhruv Rathore (demo)', request: 'invite you to Papa’s fiftieth birthday', message: 'He would be happy with dinner and a match on television. We would rather have a lawn and all of you.' },
    events: [['Warm-up', '18:30', '19:30', 'Hot kachori, chai and the photo wall of fifty years.', 'Smart, with a warm layer'], ['The opening partnership', '19:30', '20:15', 'His brother and his college captain tell two stories each.'], ['Raising the bat', '20:15', '20:45', 'We cut the cake. Bring your loudest clap.'], ['Long dinner interval', '20:45', '23:00', 'Dal baati churma, a chaat counter and songs from the eighties.']],
    venue: ['The Pavilion Lawn (demo)', 'Civil Lines, Jaipur, Rajasthan', 'Second gate after the water tank (demo)'],
    info: [['weather', 'Cool evening', 'November nights drop to about 14 degrees. Bring a shawl.'], ['gift', 'No presents', 'Write him one memory instead. We are making a book.'], ['accessible', 'For our elders', 'Level path, chairs near the stage and an early plate at 7:30.'], ['parking', 'Parking', 'Valet at the main gate from six o’clock.']],
    rsvp: 'Tell us how many are coming, so the kitchen can set its field.', deadline: '2027-11-10', closing: ['Fifty, not out', 'Thank you for every run you have shared with him. See you under the lights.', 'Sunita, Kavya and Dhruv']
  }
});
Object.assign(config.demo, {
  star: { show: true, title: 'Player of the match', photo: 'asset:manish', line: 'Right-hand bat, left-hand paratha', text: '', facts: [{ k: 'Highest score', v: '73, in 1999' }, { k: 'Strength', v: 'Running between meals' }, { k: 'Weakness', v: 'One more over' }] },
  gallery: { show: true, title: 'Third umpire', items: [{ photo: 'asset:cake', caption: 'Did he drop the cake?' }, { photo: 'asset:pop', caption: 'Too early with the confetti?' }, { photo: 'asset:fam', caption: 'Appealing for another photo' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  manish: { src: `${LIB}04-adults/man-ivory-waistcoat-b.webp`, alt: 'A sample portrait' },
  cake: { src: `${LIB}23-birthday-moments/moment-family-cake.webp`, alt: 'A family with a cake' },
  pop: { src: `${LIB}23-birthday-moments/moment-confetti-poppers.webp`, alt: 'Confetti' },
  fam: { src: `${LIB}32-family-moments/family-fiftieth.webp`, alt: 'A family at a fiftieth birthday' }
};
export default config;
