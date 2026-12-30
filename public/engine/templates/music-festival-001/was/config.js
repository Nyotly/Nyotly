// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Music festival: a sunset poster of a festival in an orange orchard near Nagpur (the Orange City; the winter crop is picked from about
// November to January). The guest touches three stages; each one lights up, then the ferris wheel starts to turn.
// Art: scripts/art/d_music_festival.py. No fixed date in the year. Demo: Friday 10 to Sunday 12 December 2027. Festival and artists are invented.
export const config = design({
  id: 'music-festival-001', name: 'Orange Orchard', occasion: 'entertainment', for: ['music-festival'], titleSuffix: 'Music Festival invitation',
  words: { name: 'Festival name', sub: 'Line below (e.g. days, stages and place)', date: 'First day', time: 'Gates open at' },
  card: { opens: 'Light up three stages', style: 'Playful', palette: 'festive',
    summary: 'A music festival invitation: guests touch three stages in an orange orchard, each one lights up with its crowd, and the ferris wheel starts turning at sunset.',
    features: ['Light-the-stages opening', 'Original orchard poster, phone and laptop', 'Day-wise line-up', 'Camping, shuttle and entry notes', 'Countdown to gates', 'Venue with Google Maps', 'Guest count by RSVP', 'Festival music'] },
  fonts: ['Bagel Fat One', 'Hanken Grotesk:wght@400;500;600;700;800'],
  palette: { orange: '#FF7A1F', pink: '#FF4F8B', green: '#1F7A4D', plum: '#4A0D33', pith: '#FFF0D2' },
  look: { foot: 'wide', cover: 'full', cards: 'tag', count: 'round', info: 'chips' }, coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 352, 2.6], rsvp: { cam: [200, 430, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'The stages are waiting', sayKick: 'A festival of music', prompt: 'Touch the three stages', label: 'Invitation: music festival',
    steps: [[80, 'wheel'], [300, 'sun']], nameAt: 1100, leaveAt: 4800 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Gates open in', events: 'Who plays when', venue: 'Find the festival', info: 'Before you pack', rsvp: 'Are you coming?' },
  demo: {
    cover: { partnerA: 'Santra Fields', subtitle: 'Three days in an orange orchard', heading: 'A small music festival', message: 'Folk at breakfast, bands at sunset and brass after dark.', date: '2027-12-10', time: '15:00', city: 'Near Nagpur, Maharashtra' },
    invite: { greeting: 'Dear music people', hosts: 'The Wankhede family orchard and Loud Fruit Collective', request: 'open the farm gate for the third year of', message: 'Twenty-six acts, eight hundred guests and more oranges than anyone can eat. Come for a day or stay in a tent till Sunday.' },
    events: [['Friday: the first squeeze', '15:00', '22:00', 'Peel Stage: The Sitabuldi Brass Works. Tent Stage: Mitali Raut, folk songs from Vidarbha.'], ['Saturday: all three stages', '11:00', '22:00', 'Slice Stage from sunset: Neerja & the Night Bus, then Kaapi Republic.', 'Orange, or nearly orange', '2027-12-11'], ['Sunday: the slow one', '08:00', '16:00', 'Morning ragas under the trees, a pick-your-own hour and one last song together.', '', '2027-12-12']],
    venue: ['Wankhede Orchard', 'Katol Road, near Nagpur, Maharashtra', 'Turn left at the giant orange'],
    info: [['stay', 'Tents', 'Two-person tents with bedding. Book one in your reply.'], ['transport', 'Shuttle', 'Every hour to and from Nagpur Junction, 7 AM to 11 PM.'], ['weather', 'Cold nights', 'About 12°C after dark. Bring a jacket and a torch.'], ['food', 'Bring a bottle', 'Six free water points. No glass and no single-use plastic.']],
    rsvp: 'Tell us how many of you are coming and which days.', deadline: '2027-11-30', closing: ['See you under the trees', 'Leave some room in your bag. Everyone goes home with oranges.', 'The Santra Fields crew']
  }
});
export default config;
