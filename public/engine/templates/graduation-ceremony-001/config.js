import { design } from '../../kit.js';
// Graduation day: a mortarboard seen from above. The guest carries the tassel across to the left, as graduates do; the caps go up and the name comes down (own.js). College and people are invented.
// Artwork: lit cap, gown and degree made by scripts/art/lit/degree.py, with the owner's painted books and camera. No fixed date in the year; the demo uses Saturday, 17 July 2027.
export const config = design({
  id: 'graduation-ceremony-001', name: 'Caps in the Sky', occasion: 'education', for: ['graduation-ceremony'], titleSuffix: 'Graduation Day invitation',
  words: { name: 'Event, graduate or school name', sub: 'Line below (e.g. class and college)', date: 'Graduation date', time: 'Start time' },
  card: { opens: 'Turn the tassel', style: 'Modern', palette: 'light',
    summary: 'A graduation day invitation: a cap with its tassel on the right. Your guest carries it across to the left, as graduates do, the caps go up and the name comes down.',
    features: ['A tassel to turn', 'Caps to throw over the lawn', 'A degree scroll that unrolls', 'Days on the clock tower', 'Gown, degree, cap and lunch', 'Signed yearbook portraits', 'A procession up the drive', 'Book spines for your notes', 'A certificate in the guest’s name', 'A photographer who counts to three'] },
  fonts: ['Fraunces:opsz,wght@9..144,500;9..144,600', 'DM Sans:wght@400;500;600;700'],
  palette: { sky: '#EAF4FE', navy: '#16264F', royal: '#2E5FB8', tangerine: '#FF6A3D', white: '#FFFFFF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Four years, one tassel', sayKick: 'You are invited to', prompt: 'Turn the tassel across', label: 'Invitation: Graduation Day' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'From the yearbook', items: [{ photo: 'asset:mehul', caption: 'Mehul, most likely to be on time' }, { photo: 'asset:saanvi', caption: 'Saanvi, library, second table on the left' }] };
config.assets = {
  mehul: { src: '/assets/nyotly-birthday/04-adults/man-maroon-suit-b.webp', alt: 'A sample photograph of a man smiling' },
  saanvi: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' }
};
export default config;
