// The look this design had until 2026-12-30T06:08:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Music recital: a violin lies on a grand sheet of music on a walnut desk. One touch draws the bow across the strings and the
// notes, which are small birds, fly up and settle on the staff. The page opens on the same birds, with a violin and a tabla pair.
// Art: scripts/art/d_music_recital.py. Demo date: Saturday 19 June 2027, two days before World Music Day (21 June, fixed).
export const config = design({
  id: 'music-recital-001', name: 'Notes Take Wing', occasion: 'education', for: ['music-recital'], titleSuffix: 'Music recital invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. students’ music recital)', date: 'Recital date', time: 'Start time' },
  card: { opens: 'Draw the bow', style: 'Modern', palette: 'light',
    summary: 'A music recital invitation: guests tap, the bow crosses a violin, and the notes fly up to the staff like birds. Programme, concert manners, map and RSVP follow.',
    features: ['Violin and bow opening', 'Original birds-on-the-staff artwork', 'Concert programme with timings', 'Concert manners for guests', 'Countdown to the first note', 'Map and directions', 'Seat RSVP'] },
  fonts: ['Libre Bodoni:ital,wght@0,500;0,600;1,500', 'Karla:wght@400;500;600;700'],
  palette: { mist: '#E9EFF5', blue: '#7E93B5', ink: '#27304A', walnut: '#6B3A20', amber: '#D07A32' },
  look: { foot: 'scene', cover: 'poster', cards: 'list', count: 'strip', info: 'grid', head: 'left' },
  live: true, acts: { leave: [200, 460, 2.4], rsvp: { cam: [200, 520, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'A new piece, for you', sayKick: 'You are invited to', prompt: 'Tap to draw the bow', label: 'Invitation: school music recital',
    steps: [[60, 'play'], [650, 'fly'], [3000, 'hop']], nameAt: 2700, leaveAt: 6300 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Until the first note', events: 'Programme', venue: 'The music room', info: 'Concert manners', rsvp: 'Will you listen with us?' },
  demo: {
    cover: { partnerA: 'Sa Re & Do Re Mi', subtitle: 'Students’ recital, Lakeside School', heading: 'Violin · tabla · piano · choir', message: 'Thirty-two young musicians play Indian and Western pieces they have worked on for months.', date: '2027-06-19', time: '17:00', city: 'Kochi, Kerala' },
    invite: { greeting: 'Dear parents and grandparents', hosts: 'The music teachers of Lakeside School (demo)', request: 'invite you to an evening of music by our students', message: 'World Music Day is on Monday, so we are playing on the Saturday before it. For some children this is a first time on stage.' },
    events: [['Young strings and piano', '17:00', '17:40', 'Short solos by Classes 3 to 6, with their teachers beside them.'], ['Tabla and vocals', '17:40', '18:15', 'A teental solo, then two songs in Raga Yaman.'], ['Tea on the verandah', '18:15', '18:35', 'Tea, lime juice, banana fritters and biscuits.'], ['Choir and orchestra', '18:35', '19:15', 'All thirty-two musicians together, and one song for you to join.']],
    venue: ['Lakeside School music room (demo)', 'Panampilly Nagar, Kochi, Kerala', 'First floor, above the library (demo)'],
    info: [['info', 'Be seated early', 'Doors open at 4:30 PM. We start on time.'], ['contact', 'Phones on silent', 'Record your own child, from your seat.'], ['gift', 'When to clap', 'After each full piece, as loudly as you like.'], ['weather', 'If it rains', 'June is wet. There are umbrella stands by the stairs.']],
    rsvp: 'The room has 120 chairs. Please tell us how many are for you.', deadline: '2027-06-15', closing: ['Bring a quiet ear', 'And a loud clap for the end. Our players will be looking for your face.', 'The music teachers, Lakeside School']
  }
});
export default config;
