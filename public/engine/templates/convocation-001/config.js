import { design } from '../../kit.js';
// Convocation: two studded doors and a mace. The guest lifts the mace and lets it fall; three knocks, the doors swing in and the hall is full of light (own.js). University and people are invented.
// Artwork: lit doors, mace, clock tower and statue made by scripts/art/lit/sabha.py. No fixed date in the year; the demo uses Saturday, 13 November 2027.
export const config = design({
  id: 'convocation-001', name: 'The Mace and the Hall', occasion: 'education', for: ['convocation'], titleSuffix: 'Convocation invitation',
  words: { name: 'Event or university name', sub: 'Line below (e.g. university and year)', date: 'Convocation date', time: 'Procession time' },
  card: { opens: 'Knock three times with the mace', style: 'Luxury', palette: 'light',
    summary: 'A convocation invitation: two studded doors and a ceremonial mace. Your guest lifts it and lets it fall, three knocks sound on the stone, and the doors swing open on a hall full of light.',
    features: ['A mace that knocks three times', 'A clock tower and its pigeons', 'Your words on a hall banner', 'Days on the tower clock', 'A robe, the mace, a degree and tea', 'Portraits in stained glass', 'The procession on its way', 'Leaded roundels for your notes', 'The guest’s name on the honour board', 'A founder who waits for a cap'] },
  fonts: ['Libre Caslon Display', 'Spectral:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { black: '#1D0A11', maroon: '#A3172E', blush: '#F3B59B', silver: '#D9D3E0', ink: '#F8ECE6' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Kindly rise', sayKick: 'You are invited to', prompt: 'Lift the mace and let go', label: 'Invitation to a convocation' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the procession', events: 'Order of the ceremony', venue: 'The Convocation Hall', info: 'For graduands and guests', rsvp: 'Kindly confirm your place', closing: 'The hall awaits you' },
  demo: {
    cover: { partnerA: 'The Ninth Convocation', subtitle: 'Vindhya Crest University (demo)', heading: 'Conferment of degrees 2027', message: 'The Chancellor, the Senate and the faculty request the pleasure of your company.', date: '2027-11-13', time: '16:00', city: 'Lucknow, Uttar Pradesh' },
    invite: { blessing: 'सत्यं वद । धर्मं चर ।', greeting: 'Speak the truth. Do what is right.', hosts: 'Prof. Nandini Raghuvanshi, Vice-Chancellor (demo)', request: 'cordially invites you to', message: 'Six hundred and twelve degrees, twenty-four doctorates and nine medals will be conferred. The convocation address is by Dr Kabir Lakhanpal, physicist (demo).' },
    events: [['Robing & seating', '14:30', '15:40', 'Graduands collect robes and sit by faculty. Guests use the east door.', 'Formal'], ['Academic procession', '16:00', '16:15', 'The Registrar leads with the mace. Everyone stands until the Chancellor is seated.'], ['Conferment & address', '16:15', '18:15', 'Doctorates, medals and degrees, then the convocation address and the pledge.'], ['High tea on the lawns', '18:30', '19:30', 'With the faculty and families, in front of the hall.']],
    venue: ['Convocation Hall (demo)', 'Vindhya Crest University, Gomti Nagar Extension, Lucknow', 'Enter by the Clock Gate (demo)'],
    info: [['clock', 'Be seated by 3:40 PM', 'The doors are closed during the procession.'], ['dress', 'Dress', 'Graduands: white or cream under the robe. Guests: formal or Indian wear.'], ['info', 'Entry', 'Bring this invitation and a photo ID. Two guests for each graduand.'], ['accessible', 'Easy access', 'A ramp and wheelchairs are at the east door.']],
    rsvp: 'Please confirm by the date below, so that a seat is kept in your name.', deadline: '2027-11-03', closing: ['The hall awaits you', 'We look forward to standing with you when the doors open.', 'The Registrar, Vindhya Crest University']
  }
});
config.demo.gallery = { show: true, title: 'Two gold medals', items: [{ photo: 'asset:farah', caption: 'Farah, botany, first in her family' }, { photo: 'asset:dev', caption: 'Dev, physics, last to submit' }] };
config.assets = {
  farah: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
  dev: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
