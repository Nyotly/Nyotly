// The look this design had until 2026-12-30T05:04:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Business summit: the guest presses and holds; bar columns rise into a mountain range and the sun comes up behind the peak.
// The bars are a picture only and stand for no figures. Host, speakers and venue are invented.
// Art: scripts/art/d_business_summit.py. Demo date: Friday 9 April 2027.
export const config = design({
  id: 'business-summit-001', name: 'Sunrise Ridge', occasion: 'corporate', for: ['business-summit'], titleSuffix: 'Business summit invitation',
  words: { name: 'Event or company name', sub: 'Question or theme of the summit', date: 'Summit date', time: 'Arrival from' },
  card: { opens: 'Hold to raise the range', style: 'Luxury', palette: 'royal',
    summary: 'A business summit invitation: guests press and hold, columns rise into a mountain range at sunrise, and the programme and reply form follow.',
    features: ['Rising mountain range opening', 'Programme with open and closed sessions', 'Countdown to the summit', 'Protocol and parking notes', 'Venue with Google Maps', 'RSVP for guests and staff'] },
  fonts: ['Instrument Serif', 'Instrument Sans:wght@400;600;700'],
  palette: { ink: '#141B33', amber: '#F39A1F', dawn: '#FFE0A8', mist: '#F1F2F5', slate: '#49506A' },
  look: { foot: 'scene', cover: 'poster', cards: 'panel', count: 'strip', info: 'grid' },
  live: true, acts: { leave: [200, 380, 2.4], rsvp: { cam: [200, 500, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 1900, kicker: 'A summit by invitation', sayKick: 'You are invited to', prompt: 'Press and hold to rise', label: 'Invitation: business summit',
    steps: [[60, 'top'], [300, 'dawn']], nameAt: 1100 },
  music: { mood: 'elegant' },
  titles: { countdown: 'The summit begins in', events: 'Programme', venue: 'Venue', info: 'Before you arrive', rsvp: 'Please confirm', closing: 'We look forward to the day' },
  demo: {
    cover: { partnerA: 'The Horizon Summit', subtitle: 'What will our exports look like in 2040?', heading: 'By invitation', message: 'Sixty founders, exporters and policy advisers. One question and one full day to work on it.', date: '2027-04-09', time: '09:30', city: 'Ahmedabad, Gujarat' },
    invite: { greeting: 'Dear guest', hosts: 'Sagarkantha Trade Forum (demo)', request: 'requests the pleasure of your company at its annual summit', message: 'The morning is open to all invited guests. The afternoon round tables have twenty seats each, and we will write to you about yours.' },
    events: [['Arrival & breakfast', '09:30', '10:15', 'Hosts will meet you at the porch and take you in.'], ['Opening session', '10:30', '12:30', 'Nirali Vaghasiya chairs a panel of four exporters.'], ['Round tables', '14:00', '16:00', 'Ports, skills and finance. By invitation only.'], ['Summary & high tea', '16:15', '17:30', 'Each table shares three points on the terrace.']],
    venue: ['Riverside Pavilion (demo)', 'Sabarmati Riverfront, Ahmedabad, Gujarat', 'Gate 2, river side (demo)'],
    info: [['parking', 'Cars & drivers', 'Drop at the porch. Driver seating is at Gate 3.'], ['etiquette', 'Seating', 'Name cards are placed. Please be seated by 10:25.'], ['food', 'Lunch', 'Vegetarian. Jain and Navratri fasting dishes on request.'], ['contact', 'Protocol desk', 'For staff passes, write in the reply form.']],
    rsvp: 'Please reply for yourself and any staff who will come with you.', deadline: '2027-03-30', closing: ['We look forward to the day', 'A short note with your table and seat will reach you a week before the summit.', 'The organising committee']
  }
});
export default config;
