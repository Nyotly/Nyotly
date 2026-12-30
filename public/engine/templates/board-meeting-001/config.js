import { design } from '../../kit.js';
// Board meeting: a walnut pen across a sheet of paper. The guest draws the cap off, the pen writes one line and the meeting is named above it (own.js). Agenda papers go to directors separately; nothing here is a statutory notice.
// Artwork: lit pen, chair, cup and papers made by scripts/art/lit/degree.py; the city beyond the glass is from the owner's painted window. Company and people are invented. No fixed date in the year; the demo uses Thursday, 22 July 2027.
export const config = design({
  id: 'board-meeting-001', name: 'The Long Table', occasion: 'corporate', for: ['board-meeting'], titleSuffix: 'Board Meeting invitation',
  words: { name: 'Meeting or company name', sub: 'Line below (e.g. company and quarter)', date: 'Meeting date', time: 'Meeting starts at' },
  card: { opens: 'Uncap the pen', style: 'Minimal', palette: 'dark',
    summary: 'A Board Meeting invitation: a walnut pen lies across a sheet of paper. Your guest draws the cap off, the pen writes one line, and the meeting is named above it.',
    features: ['A pen to uncap', 'A chair that turns by the window', 'An invitation in a string-tie envelope', 'Days inlaid in the round table', 'Coffee, papers, lunch and safety shoes', 'Portraits under picture lights', 'A car to the front door', 'Binder tabs for your notes', 'A leather folder with the guest’s name', 'Lights off at the end of the day'] },
  fonts: ['Red Hat Display:wght@500;600;700', 'Red Hat Text:wght@400;600;700'],
  palette: { charcoal: '#26282B', walnut: '#6B4129', copper: '#D98A4E', ivory: '#F3EFE8', stone: '#A9A69F' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'The papers are ready', sayKick: 'You are invited to the', prompt: 'Draw the cap to the left', label: 'Invitation: Board Meeting' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The meeting begins in', events: 'The day', venue: 'The boardroom', info: 'For directors', rsvp: 'Please confirm', closing: 'Your chair is ready' },
  demo: {
    cover: { partnerA: 'Quarterly Board Meeting', subtitle: 'Tamrakar Tools Private Limited (demo)', heading: 'For directors and invitees', message: 'A working day around one table, with time to talk before and after.', date: '2027-07-22', time: '10:30', city: 'Pune, Maharashtra' },
    invite: { greeting: 'Dear directors', hosts: 'Revati Paranjape, Chairperson (demo)', request: 'requests your presence at the', message: 'Please read the board papers before you travel. We would like to spend the hours in the room on questions, not on slides.' },
    events: [['Arrival and coffee', '10:00', '10:30', 'Coffee is served in the lounge beside the boardroom.'], ['Board meeting', '10:30', '13:00', 'The agenda follows the papers sent to you. We stop for ten minutes at noon.'], ['Lunch', '13:00', '14:00', 'A vegetarian lunch in the garden room.'], ['Walk through the new workshop', '14:15', '15:15', 'With the plant head. Safety shoes will be kept in your size.']],
    venue: ['Boardroom, Tamrakar House (demo)', 'Senapati Bapat Road, Pune, Maharashtra', 'Fourth floor (demo)'],
    info: [['info', 'About this page', 'This is only an invitation, not the formal notice under the Companies Act, 2013. The notice, agenda and board papers come to you separately.'], ['contact', 'Joining by video', 'Tell us in your reply and we will send you a link.'], ['transport', 'Travel', 'A car will meet you at the station or the airport.'], ['stay', 'Overnight stay', 'Rooms are held for directors from outside Pune.']],
    rsvp: 'Tell us if you will be in the room, and about any food or travel needs.', deadline: '2027-07-15', closing: ['Your chair is ready', 'Thank you for giving us the day.', 'Office of the Chairperson']
  }
});
config.demo.gallery = { show: true, title: 'At the table', items: [{ photo: 'asset:revati', caption: 'Revati, in the chair, on the minute' }, { photo: 'asset:devdatta', caption: 'Devdatta, numbers, and the second question' }] };
config.assets = {
  revati: { src: '/assets/nyotly-birthday/04-adults/woman-gold-lace-b.webp', alt: 'A sample photograph of a woman smiling' },
  devdatta: { src: '/assets/nyotly-birthday/04-adults/man-navy-waistcoat-d.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
