// The look this design had until 2026-12-30T07:47:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// School talent show: the guest sits at the judges' desk. Three buzzers; each press lights one lamp, one beam and one third of the
// bulbs on the great star. When all three are on, the star glows and the acts take the stage.
// Art: scripts/art/d_talent_show.py. No fixed date in the year; the demo uses Saturday, 18 September 2027.
export const config = design({
  id: 'talent-show-001', name: 'Three Buzzers', occasion: 'education', for: ['talent-show'], titleSuffix: 'Talent Show invitation',
  words: { name: 'Show or school name', sub: 'Line below (e.g. your school’s name)', date: 'Show date', time: 'Show time' },
  card: { opens: 'Press three buzzers, light the star', style: 'Playful', palette: 'festive',
    summary: 'A talent show invitation: guests sit at the judges’ desk and press three buzzers. Each one lights a lamp and part of a giant star over the stage.',
    features: ['Three-buzzer opening', 'Original star stage and props', 'Running order and results', 'Notes for the audience', 'Countdown to the show', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Bowlby One', 'Outfit:wght@400;500;600;700'],
  palette: { magenta: '#B5106F', pink: '#F0308F', yellow: '#FFD21F', cyan: '#12B8C6', purple: '#3E1570' },
  look: { foot: 'scene', cover: 'card', cards: 'ticket', count: 'tiles', info: 'grid', head: 'badge' },
  live: true, acts: { leave: [200, 460, 2.4], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: { act: 'each', eachWait: 650, kicker: 'You are the judge', sayKick: 'It is a yes for', prompt: 'Press all three buzzers', label: 'Invitation: school talent show',
    steps: [[60, 'star'], [500, 'acts']], nameAt: 1100, leaveAt: 4500, bits: { n: 30, cls: 'tb-conf' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Lights on in', events: 'Running order', venue: 'Find the stage', info: 'For the audience', rsvp: 'Is it a yes?' },
  demo: {
    cover: { partnerA: 'Star Turn 2027', subtitle: 'Talent Show, Keteki Hill School (demo)', heading: 'Eighteen acts, one stage', message: 'Singers, dancers, a magician and a girl who can juggle five lemons. All from Classes 4 to 10.', date: '2027-09-18', time: '16:00', city: 'Guwahati, Assam' },
    invite: { greeting: 'Dear families', hosts: 'Rituparna Saikia, Activities Head (demo)', request: 'invites you to the school talent show', message: 'Every act was chosen in class auditions and lasts three minutes. There are judges, but the loudest vote belongs to you.' },
    events: [['Junior acts', '16:00', '16:50', 'Classes 4 to 6. Songs, a puppet story and a very serious magician.'], ['Senior acts', '17:00', '18:00', 'Classes 7 to 10. Bihu dance, beatboxing, tabla and stand-up.'], ['Your vote and results', '18:00', '18:30', 'Each family gets one yellow star to give. The judges count, then we clap for everyone.']],
    venue: ['Keteki Hill School, Main Hall (demo)', 'Zoo Road, Guwahati, Assam', 'Enter from the basketball court (demo)'],
    info: [['clock', 'Be early', 'Doors open at 3:30 PM. Latecomers sit upstairs.'], ['kids', 'Performers', 'Report to the music room by 3 PM, in costume.'], ['camera', 'Filming', 'Film your own child, please. We send the full video to parents only.'], ['food', 'Interval', 'Tea, juice and pitha for ten minutes at 4:50 PM.']],
    rsvp: 'Tell us how many seats to keep. Each family gets one voting star.', deadline: '2027-09-12', closing: ['Bring your loudest clap', 'It takes courage to stand under that star. Come and cheer for all eighteen acts.', 'The Star Turn crew']
  }
});
export default config;
