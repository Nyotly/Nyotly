import { design } from '../../kit.js';
// Annual General Meeting: a desk embosser with the company seal in it. The guest brings the lever down and the seal stands up out of the paper (own.js). Nothing here is a statutory notice.
// Artwork: lit embosser, paper rolls, register and lectern made by scripts/art/lit/joota.py, with the owner's painted lunch. Company and people are invented. Demo date: Thursday, 12 August 2027.
export const config = design({
  id: 'annual-general-meeting-001', name: 'Under Seal', occasion: 'corporate', for: ['annual-general-meeting'], titleSuffix: 'Annual General Meeting invitation',
  words: { name: 'Company or meeting name', sub: 'Line below (e.g. which annual meeting)', date: 'Meeting date', time: 'Meeting starts at' },
  card: { opens: 'Press the company seal', style: 'Minimal', palette: 'light',
    summary: 'An Annual General Meeting invitation: a desk embosser stands on a sheet of paper. Your guest brings the lever down, and the seal rises out of the paper with the name above it.',
    features: ['A lever to press', 'Paper rolls at the mill', 'A watermark that shows in the light', 'Days inside fine engraving', 'Register, lectern and lunch', 'Pages from the report', 'A train to the city', 'Pigeonholes for your notes', 'An attendance slip with the guest’s name', 'A wax seal to press'] },
  fonts: ['Source Serif 4:opsz,wght@8..60,400;8..60,600', 'IBM Plex Sans:wght@400;600;700'],
  palette: { paper: '#FDFDFB', green: '#14503B', deep: '#0B3325', mist: '#EDF4EF', brass: '#B7923F' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T06:58:00Z',
  opening: { kicker: 'For the attention of members', sayKick: 'You are invited to the meeting of', prompt: 'Press the lever down', label: 'Invitation: Annual General Meeting' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Time to the meeting', events: 'Order of the day', venue: 'Place of meeting', info: 'Notes for members', rsvp: 'Will you attend?', closing: 'We look forward to your presence' },
  demo: {
    cover: { partnerA: 'Nilavara Papers Limited', subtitle: 'Eighteenth Annual General Meeting (demo)', heading: 'Invitation to members', message: 'The Board of Directors requests the pleasure of your company.', date: '2027-08-12', time: '11:00', city: 'Coimbatore, Tamil Nadu' },
    invite: { greeting: 'Dear member', hosts: 'The Board of Directors (demo)', request: 'invites you to the annual meeting of', message: 'We will present the year’s work and accounts, answer your questions and share our plans for the mill. Tea is served from ten o’clock.' },
    events: [['Registration and tea', '10:00', '10:50', 'Please sign in at the desk in the foyer and collect your folder.'], ['The meeting', '11:00', '12:30', 'Welcome by the Chairperson, the year in review, the business of the meeting and members’ questions.'], ['Lunch with the directors', '12:45', '14:00', 'A vegetarian lunch. The directors and the mill team will be at the tables.']],
    venue: ['Kongu Hall, Hotel Sirumalai (demo)', 'Avinashi Road, Coimbatore, Tamil Nadu', 'First floor (demo)'],
    info: [['info', 'About this page', 'This is only an invitation, not the statutory notice under the Companies Act, 2013. The notice, proxy form and annual report come to you separately.'], ['essentials', 'Please bring', 'A photo ID and your folio or client number.'], ['contact', 'Questions', 'Send them to the secretarial team before the day, so that we can answer fully.'], ['accessible', 'Easy access', 'Lift, ramp and reserved front seats. Tell us in your reply.']],
    rsvp: 'Your reply helps us arrange seats and lunch. It does not register a vote.', deadline: '2027-08-05', closing: ['We look forward to your presence', 'Thank you for your trust through the year.', 'For the Board, Nilavara Papers (demo)']
  }
});
config.demo.gallery = { show: true, title: 'From the report', items: [{ photo: 'asset:kavitha', caption: 'Kavitha, thirty years with this mill' }, { photo: 'asset:senthil', caption: 'Senthil, who can name a paper by touch' }] };
config.assets = {
  kavitha: { src: '/assets/nyotly-birthday/04-adults/woman-maroon-saree-b.webp', alt: 'A sample photograph of a woman smiling' },
  senthil: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
