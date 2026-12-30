// The look this design had until 2026-12-30T06:47:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Graduation day: a tied scroll over the campus lawn. The guest pulls down, the ribbon falls away and the certificate unrolls;
// the class throws its caps into the sky, the seal lands and the name is written on the certificate.
// Art: scripts/art/d_graduation_ceremony.py. No fixed date in the year; the demo uses Saturday, 17 July 2027.
export const config = design({
  id: 'graduation-ceremony-001', name: 'Caps in the Sky', occasion: 'education', for: ['graduation-ceremony'], titleSuffix: 'Graduation Day invitation',
  words: { name: 'Event, graduate or school name', sub: 'Line below (e.g. class and college)', date: 'Graduation date', time: 'Start time' },
  card: { opens: 'Unroll the scroll, caps fly', style: 'Modern', palette: 'light',
    summary: 'A graduation invitation: guests pull down to untie and unroll a certificate, and the graduating class throws its caps into a clear blue sky.',
    features: ['Unrolling certificate opening', 'Original campus and graduates', 'Ceremony timings step by step', 'Notes for graduates and parents', 'Countdown to the ceremony', 'Venue with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Fraunces:opsz,wght@9..144,500;9..144,600', 'DM Sans:wght@400;500;600;700'],
  palette: { sky: '#EAF4FE', navy: '#16264F', royal: '#2E5FB8', tangerine: '#FF6A3D', white: '#FFFFFF' },
  look: { foot: 'wide', cover: 'full', cards: 'path', count: 'line', info: 'list' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 420, 2.4], rsvp: { cam: [200, 480, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 230, dir: 1 }, kicker: 'Four years, one scroll', sayKick: 'You are invited to', prompt: 'Pull down to unroll', label: 'Invitation: Graduation Day',
    steps: [[120, 'throw'], [900, 'seal']], nameAt: 700, leaveAt: 4300 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Until the caps go up', events: 'How the day goes', venue: 'On campus', info: 'Before you come', rsvp: 'Who is coming with you?' },
  demo: {
    cover: { partnerA: 'Graduation Day', subtitle: 'Class of 2027, Aravali Crest College (demo)', heading: 'We made it', message: 'Come and watch us cross the stage, collect the scroll and throw our caps.', date: '2027-07-17', time: '10:30', city: 'Jaipur, Rajasthan' },
    invite: { greeting: 'Dear parents, teachers and friends', hosts: 'Dr Farah Siddiqui, Principal (demo)', request: 'invites you to the', message: 'One hundred and eighty-four students receive their degrees this year. Each of them had someone waiting up at home. This day is for you too.' },
    events: [['Gowns & registration', '09:00', '10:15', 'Graduates collect gown, hood and cap at the library porch.', 'Formal or Indian wear'], ['Degrees on stage', '10:30', '12:30', 'Procession, a short address, then every name is read out.'], ['The cap toss', '12:40', '13:00', 'On the front lawn. The photographer counts to three.'], ['Lunch together', '13:00', '14:30', 'Dal baati, gatte ki sabzi and kulfi in the courtyard.']],
    venue: ['College Auditorium & Front Lawn (demo)', 'Aravali Crest College, Jagatpura, Jaipur, Rajasthan', 'Use Gate 1, next to the clock tower (demo)'],
    info: [['clock', 'Be seated by 10:15', 'The doors close when the procession starts.'], ['info', 'Entry', 'Two guest passes for each graduate. Bring a photo ID.'], ['camera', 'Photographs', 'Please stay in your seat. Every graduate gets a stage photo.'], ['weather', 'If it rains', 'July is monsoon month. The cap toss moves to the covered courtyard.']],
    rsvp: 'Tell us the graduate’s name and how many guests will come.', deadline: '2027-07-05', closing: ['Caps up at 12:40', 'Thank you for every lift, every tiffin and every phone call.', 'The Class of 2027']
  }
});
export default config;
