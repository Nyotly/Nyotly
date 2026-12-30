import { design } from '../../kit.js';
// Prize distribution: a medal on its ribbon, and a small neck waiting for it. The guest lowers it over the child's head; the child looks up and jumps (own.js). School and staff are invented.
// Artwork: lit medal, children, bells and shields made by scripts/art/lit. No fixed date in the year; sample date Saturday, 4 December 2027.
export const config = design({
  id: 'prize-distribution-001', name: 'Three Spotlights', occasion: 'education', for: ['prize-distribution'], titleSuffix: 'Prize distribution invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. school name)', date: 'Ceremony date', time: 'Starting time' },
  card: { opens: 'Put the medal on', style: 'Modern', palette: 'royal',
    summary: 'A school prize day invitation: a gold medal on its ribbon, and a small neck waiting for it. Your guest lowers it over the child’s head, and the whole stage starts jumping.',
    features: ['A medal to put round a neck', 'Winners’ steps to call up', 'Your words on a certificate', 'Days on the rolling shield', 'A choir, wrapped books, full marks and a house cup', 'Photos on tomorrow’s front page', 'A bicycle for two to Gate 2', 'Hand bells for your notes', 'The guest’s name read out on stage', 'A meter for the clapping'] },
  fonts: ['DM Serif Display', 'Figtree:wght@400;500;600;700;800'],
  palette: { royal: '#1F3FBF', night: '#14286F', gold: '#F3BE3E', red: '#D8273F', mist: '#F3F7FF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Somebody is waiting', sayKick: 'Please come and clap at the', prompt: 'Put the medal on', label: 'Invitation: prize distribution ceremony' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'Tomorrow’s front page', items: [{ photo: 'asset:kindness', caption: 'Class 2 girl wins prize for kindness' }, { photo: 'asset:attendance', caption: 'He came every day. Even that rainy one' }] };
config.assets = {
  kindness: { src: '/assets/nyotly-birthday/02-children/girl-floral-dress-e.webp', alt: 'A sample photograph of a girl in a floral dress' },
  attendance: { src: '/assets/nyotly-birthday/02-children/boy-suspenders-laughing-a.webp', alt: 'A sample photograph of a laughing boy in braces' }
};
export default config;
