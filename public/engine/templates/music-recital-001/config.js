import { design } from '../../kit.js';
// Music recital: a tanpura is tuned before the concert. The guest draws one finger across its four strings; every plucked note flies off as a small bird and all of them come down on the staff (own.js).
// Artwork: lit pieces made by scripts/art/lit/sangeet.py. Tunes in the page are out of copyright. Demo date: Saturday 19 June 2027, two days before World Music Day (21 June, fixed).
export const config = design({
  id: 'music-recital-001', name: 'Notes Take Wing', occasion: 'education', for: ['music-recital'], titleSuffix: 'Music recital invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. students’ music recital)', date: 'Recital date', time: 'Start time' },
  card: { opens: 'Strum the tanpura', style: 'Modern', palette: 'light',
    summary: 'A music recital invitation: your guest draws a finger across the four strings of a tanpura. Every note flies off as a small bird, and in the end they all come down on the staff.',
    features: ['Tanpura strings to strum', 'Birds that play a tune when asked', 'A letter inside a harmonium’s bellows', 'Days on real piano keys', 'Every instrument can be heard', 'Photos on a music stand', 'A bird that knows the way', 'Handbells for the concert manners', 'A chair with the guest’s name', 'A triangle for the last note'] },
  fonts: ['Libre Bodoni:ital,wght@0,500;0,600;1,500', 'Karla:wght@400;500;600;700'],
  palette: { mist: '#E9EFF5', blue: '#7E93B5', ink: '#27304A', walnut: '#6B3A20', amber: '#D07A32' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Tuning first', sayKick: 'You are invited to', prompt: 'Draw a finger across the strings', label: 'Invitation: school music recital' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'Who is playing', items: [{ photo: 'asset:lakshmi', caption: 'Lakshmi Miss, violin' }, { photo: 'asset:thomas', caption: 'Thomas Sir, who counts everyone in' }] };
config.assets = {
  lakshmi: { src: '/assets/nyotly-birthday/04-adults/woman-gold-lace-b.webp', alt: 'A sample photograph of a woman smiling' },
  thomas: { src: '/assets/nyotly-birthday/04-adults/man-navy-waistcoat-d.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
