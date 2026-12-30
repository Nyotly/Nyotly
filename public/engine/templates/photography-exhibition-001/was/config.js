// The look this design had until 2026-12-30T08:11:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Photography exhibition: a darkroom bench under the red safelight. While the guest holds, the timer runs and a print comes up in
// the tray, darkest tones first, as it does in real developer; then the white light goes on. The photograph is drawn by us.
// Art: scripts/art/d_photography_exhibition.py. Demo date: Saturday 13 November 2027.
export const config = design({
  id: 'photography-exhibition-001', name: 'Safelight', occasion: 'entertainment', for: ['photography-exhibition'], titleSuffix: 'Photography exhibition invitation',
  words: { name: 'Exhibition title', sub: 'Line below (e.g. photographs by the artist)', date: 'Date of the opening', time: 'Opening time' },
  card: { opens: 'Hold while the print develops', style: 'Modern', palette: 'dark',
    summary: 'A photography exhibition invitation: under a red safelight, guests press and hold while a mountain lake develops in the tray, then the lights go on.',
    features: ['Darkroom print opening', 'Original silver landscape', 'Opening evening on a film strip', 'Countdown to the opening', 'Gallery with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Syncopate:wght@700', 'IBM Plex Sans:wght@400;500;600;700'],
  palette: { black: '#100809', safelight: '#FF3A24', silver: '#D9DADC', paper: '#F6F4F2', ink: '#F4EFED' },
  look: { foot: 'scene', cover: 'poster', cards: 'path', count: 'tiles', info: 'grid' },
  live: true, acts: { leave: [200, 410, 2.4], rsvp: { cam: [200, 400, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 2800, kicker: 'Safelight on', sayKick: 'An exhibition of photographs', prompt: 'Hold to develop the print', label: 'Invitation to a photography exhibition',
    steps: [[250, 'lift'], [700, 'light']], nameAt: 1500, leaveAt: 5200 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Lights on in', events: 'Opening evening', venue: 'The gallery', info: 'Before you come', rsvp: 'Will you be there?', closing: 'See you in the light' },
  demo: {
    cover: { partnerA: 'Slow Light', subtitle: 'Photographs of the high lakes', heading: 'Rohan Negi (demo)', message: 'Thirty silver prints, one old film camera and nine winters in the high mountains.', date: '2027-11-13', time: '17:30', city: 'Dehradun, Uttarakhand' },
    invite: { blessing: '', greeting: 'Dear friend', hosts: 'The Silver Room (demo)', request: 'invites you to the opening of', message: 'Every picture was printed by hand in a darkroom in Mussoorie. Rohan will be there to talk about cold fingers and long waits.' },
    events: [['Doors open', '17:30', '18:15', 'Walk through the thirty prints. Hot apple and ginger at the door.'], ['A print is made', '18:15', '19:00', 'Rohan develops one photograph in front of you, in red light.'], ['Questions and tea', '19:00', '20:00', 'Bring your own film camera if you have one.']],
    venue: ['The Silver Room (demo)', 'Rajpur Road, Dehradun, Uttarakhand', 'Beside the old bookshop (demo)'],
    info: [['clock', 'On view', 'Until 12 December, 11 am to 7 pm, not on Mondays.'], ['camera', 'Phones', 'Photos are fine. In the darkroom, screens stay off.'], ['info', 'Darkroom', 'Twelve people at a time. Ask for a slot when you reply.'], ['weather', 'Bring a layer', 'November evenings in the valley are cold.']],
    rsvp: 'Please reply so we can plan the darkroom groups.', deadline: '2027-11-08', closing: ['See you in the light', 'Take your time with each frame. The mountains did.', 'The Silver Room']
  }
});
export default config;
