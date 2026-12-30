import { design } from '../../kit.js';
// College reunion: a cassette with its tape hanging out. The guest turns the pencil in the reel until the loop is home, and the song starts where it stopped (own.js). College and people are invented.
// Artwork: lit tapes, radio, samosas, tea and people from scripts/art/lit. No fixed day; sample date Saturday, 11 December 2027.
export const config = design({
  id: 'college-reunion-001', name: 'Canteen Mixtape', occasion: 'parties', for: ['college-reunion'], titleSuffix: 'College reunion invitation',
  words: { name: 'Batch or group name', sub: 'Line below (e.g. commerce, canteen and cricket)', date: 'Reunion date', time: 'Starts at' },
  card: { opens: 'Wind the tape back', style: 'Modern', palette: 'festive',
    summary: 'A college reunion invitation: a cassette with its tape hanging out. Your guest turns a pencil in the reel until the loop is home, and the song starts where it stopped.',
    features: ['A cassette to wind with a pencil', 'A cycle stand that falls like dominoes', 'Your words on the muster roll', 'Days on the tape counter', 'A roll call, a carved bench, samosas and the B side', 'Photos in cassette boxes', 'Three on one cycle to the main gate', 'Brass canteen tokens for your notes', 'The guest’s name on the last bench', 'A canteen account, settled at last'] },
  fonts: ['Righteous', 'Work Sans:wght@400;500;600;700'],
  palette: { cream: '#F8ECD2', rust: '#A63A16', orange: '#E88A2E', mustard: '#F2BE4A', teal: '#0F4A4E' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'The tape has come out', sayKick: 'Now playing', prompt: 'Turn the pencil round', label: 'Invitation: college reunion' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Press play in', events: 'The track list', venue: 'The old campus', info: 'Notes on the inlay card', rsvp: 'Shall we save you a samosa?' },
  demo: {
    cover: { partnerA: 'Batch of 1999', subtitle: 'Commerce, canteen and cricket', heading: 'College reunion', message: 'Twenty-eight years later, the canteen has agreed to open an account for us again.', date: '2027-12-11', time: '10:30', city: 'Fatehgunj, Vadodara' },
    invite: { greeting: 'Dear batchmate', hosts: 'The canteen committee: Hetal, Rustom, Parag & Salma', request: 'are rewinding one Saturday for the', message: 'If you sat on the steps, copied the accounts journal or recorded songs off the radio, this one is for you.' },
    events: [['Attendance on the steps', '10:30', '11:30', 'Side A. Name badges with your college photo, and tea.'], ['Campus walk', '11:30', '13:00', 'The reading room, Hall 6, the cycle stand and the banyan.'], ['Canteen lunch', '13:00', '15:00', 'Samosa, sev usal, Gujarati thali. Jain food at a separate counter.', 'One thing from the nineties'], ['Mixtape hour', '16:00', '18:30', 'Side B. Send one song each. No skipping, no matter whose it is.']],
    venue: ['Vishwamitri Commerce College', 'Fatehgunj, Vadodara, Gujarat', 'Main gate, beside the cycle stand'],
    info: [['camera', 'Old photos', 'Scan and send by 1 December for the canteen wall.'], ['transport', 'From the station', 'A mini bus leaves at 9:45 AM from platform 1 exit.'], ['stay', 'Staying over', 'Rooms held at two hotels nearby until 25 November.'], ['kids', 'Families', 'Bring them. Someone has to hear your side of the story.']],
    rsvp: 'Reply with your name as it was in the muster roll, and how many are coming.', deadline: '2027-11-30', closing: ['Do not press stop', 'If you are still in touch with someone from the last bench, please send this to them.', 'The canteen committee']
  }
});
config.demo.gallery = { show: true, title: 'Then and now', items: [{ photo: 'asset:hetal', caption: 'Hetal, side A, still talking' }, { photo: 'asset:rustom', caption: 'Rustom, side B, owes the canteen ₹24' }] };
config.assets = {
  hetal: { src: '/assets/nyotly-birthday/04-adults/woman-pink-offshoulder-b.webp', alt: 'A sample photograph of a woman in a pink top' },
  rustom: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man in a cream shirt' }
};
export default config;
