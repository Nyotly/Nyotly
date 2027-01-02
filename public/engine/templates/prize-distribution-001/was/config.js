// The look this design had until 2026-12-30T09:44:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Prize distribution: a dim school stage with three awards (studies, house cup, rolling shield for sports). Each touch drops a
// spotlight on one award; when all three shine, the house lights come up over the stage.
// Art: scripts/art/d_prize_distribution.py. No fixed date in the year; the demo uses Saturday, 4 December 2027.
export const config = design({
  id: 'prize-distribution-001', name: 'Three Spotlights', occasion: 'education', for: ['prize-distribution'], titleSuffix: 'Prize distribution invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. school name)', date: 'Ceremony date', time: 'Starting time' },
  card: { opens: 'Light up the three awards', style: 'Modern', palette: 'royal',
    summary: 'A school prize day invitation: guests touch three awards on a dark stage, a spotlight falls on each one, and the house lights come up.',
    features: ['Three-spotlight opening', 'Original trophies and certificate', 'Class-wise prize order', 'Reporting notes for parents', 'Countdown to the ceremony', 'Venue with Google Maps', 'Seat reply for families', 'Cheerful music'] },
  fonts: ['DM Serif Display', 'Figtree:wght@400;500;600;700;800'],
  palette: { royal: '#1F3FBF', night: '#14286F', gold: '#F3BE3E', red: '#D8273F', mist: '#F3F7FF' },
  look: { foot: 'scene', cover: 'card', cards: 'list', count: 'line', info: 'grid', head: 'center' },
  live: true, acts: { leave: [200, 500, 2.4], rsvp: { cam: [200, 500, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'The awards are waiting', sayKick: 'Please join us for the', prompt: 'Touch each award', label: 'Invitation: prize distribution ceremony',
    steps: [[150, 'house'], [500, 'party']], nameAt: 1100, leaveAt: 4600, bits: { n: 30, cls: 'pzstrips' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'The first name is called in', events: 'Order of the evening', venue: 'Where to come', info: 'For parents', rsvp: 'Shall we keep your seats?' },
  demo: {
    cover: { partnerA: 'Annual Prize Distribution', subtitle: 'Neemtal Public School, Indore', heading: 'Two hundred and twelve prizes', message: 'For marks, music, matches, and for the child who never missed a day. Come and clap for all of them.', date: '2027-12-04', time: '16:30', city: 'Indore, Madhya Pradesh' },
    invite: { greeting: 'Dear parents', hosts: 'Principal Sudha Vaidya, staff and students', request: 'invite you to our prize distribution ceremony', message: 'If this link came with a prize slip, your child is receiving an award. Families of every student are welcome, prize or no prize.' },
    events: [['Welcome & school song', '16:30', '16:50', 'The junior choir sings and the chief guest is welcomed.'], ['Prizes: Nursery to Class 5', '16:50', '17:40', 'Reading, neat work, kindness and full attendance.'], ['Prizes: Classes 6 to 12', '17:40', '18:40', 'Subject toppers, arts, sports, and scholarships.'], ['The House Cup', '18:40', '19:00', 'Four houses, one cup. High tea follows on the lawn.']],
    venue: ['Neemtal School Auditorium', 'Scheme 54, Indore, Madhya Pradesh', 'Enter from Gate 2, next to the playground'],
    info: [['clock', 'Prize winners', 'Report to the green room by 3:45 PM in full uniform.'], ['camera', 'Photographs', 'Stage photos go to parents only, within three days. Please stay seated.'], ['kids', 'Little ones', 'A play corner is open in Room 4 during the ceremony.'], ['parking', 'Parking', 'Use the playground. The front lane is kept free for buses.']],
    rsvp: 'Tell us how many will come, so that every family sits together.', deadline: '2027-11-29', closing: ['Bring your loudest clap', 'Every child who walks up will look for one face in the hall. Yours.', 'Neemtal Public School']
  }
});
export default config;
