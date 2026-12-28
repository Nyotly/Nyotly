// The look this design had until 2026-12-28T12:00:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// 50th birthday: a hand-worked cricket scoreboard stands on 49. The guest flips both number plates, it reads 50, the floodlights
// come on, the stand rises and the name lights up the sky. Art: scripts/art/d_50th_birthday.py. Demo date: Saturday 20 November 2027.
export const config = design({
  id: '50th-birthday-001', name: 'Half Century', occasion: 'birthday', for: ['50th-birthday'], titleSuffix: '50th birthday invitation',
  words: { name: 'Birthday person’s name', sub: 'Line below the name (e.g. 50 not out)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Flip 49 over to 50', style: 'Playful', palette: 'dark',
    summary: 'A 50th birthday invitation at the cricket ground: guests flip the scoreboard from 49 to 50, the floodlights come on and the crowd stands up.',
    features: ['Scoreboard opening with two flips', 'Floodlights, crowd and fireworks', 'Party plan as an innings', 'Countdown to the first ball', 'Venue with Google Maps', 'Guest RSVP', 'Background music'] },
  fonts: ['Staatliches', 'Barlow:wght@400;500;600;700'],
  palette: { pitch: '#0B3A2C', grass: '#2E9152', amber: '#F6C445', cream: '#F2F0E4', ball: '#C93A2B' },
  look: { foot: 'scene', cover: 'poster', cards: 'panel', count: 'tiles', info: 'grid' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'One run to go', sayKick: 'Raise your bats for', prompt: 'Flip both numbers', label: 'Invitation: a 50th birthday party',
    steps: [[200, 'lights'], [500, 'crowd'], [800, 'fire']], nameAt: 1700, bits: { n: 24, cls: 'sbbits' } },
  music: { mood: 'cheerful' },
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
export default config;
