import { design } from '../../kit.js';
// Workshop: a paper hand. The guest pushes it up, as in class, and everybody else's goes up too (own.js). Centre and people are invented.
// Artwork: lit cut-paper pieces made by scripts/art/lit/sawaal.py. No fixed date in the year; demo date Saturday, 17 July 2027.
export const config = design({
  id: 'education-workshop-001', name: 'Everything in Its Place', occasion: 'education', for: ['education-workshop'], titleSuffix: 'Workshop and Seminar invitation',
  words: { name: 'Workshop or seminar title', sub: 'Line below (e.g. who it is for)', date: 'Workshop date', time: 'Starts at' },
  card: { opens: 'Put your hand up', style: 'Modern', palette: 'light',
    summary: 'A workshop invitation: a paper hand waits at the bottom of the screen. Your guest pushes it up, everybody else’s goes up too, and the name of the workshop appears.',
    features: ['A hand to raise', 'Hands that ask a question', 'An invitation on a flipchart', 'Days in a paper fortune teller', 'Lesson pieces, scissors, tin-can phone', 'Photos under a lens', 'A pencil that walks the way', 'Jigsaw pieces for your notes', 'A pencil with the guest’s name', 'A question that turns into an answer'] },
  fonts: ['Lexend:wght@500;600;700', 'Atkinson Hyperlegible:wght@400;700'],
  palette: { cobalt: '#1D3FD2', paper: '#F4F7FF', coral: '#F9502F', yellow: '#FFC02B', mint: '#7DF0CF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Yes, you at the back', sayKick: 'You are invited to', prompt: 'Put your hand up', label: 'Invitation: workshop and seminar' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Pencils ready in', events: 'Plan of the day', venue: 'The room', info: 'Before you come', rsvp: 'Save me a seat' },
  eyebrows: {},
  demo: {
    cover: { partnerA: 'Questions Before Answers', subtitle: 'A one-day workshop for school teachers', heading: 'Workshop and seminar', message: 'Six tables, thirty-six teachers and one idea: a good lesson starts with a good question.', date: '2027-07-17', time: '09:30', city: 'Ahmedabad, Gujarat' },
    invite: { greeting: 'Dear teachers', hosts: 'Saral Learning Centre (demo)', request: 'invites you to a working day on', message: 'Bring one lesson that never quite works. You will take it apart with five other teachers and go home with a version you can teach on Monday.' },
    events: [['Take a lesson apart', '09:30', '11:15', 'Hetal Trivedi opens the day. Each table picks one lesson and finds its real question.'], ['Build it again', '11:30', '13:00', 'Paper, scissors and sticky notes. Rebuild the lesson and test it on the next table.'], ['Seminar: what children ask', '14:00', '15:30', 'Nirav Solanki shares classroom recordings, used with consent. Open discussion and certificates after that.']],
    venue: ['Saral Learning Centre (demo)', 'Navrangpura, Ahmedabad, Gujarat', 'Second floor, Room 4 (demo)'],
    info: [['essentials', 'Bring', 'One lesson plan and your class timetable.'], ['food', 'Lunch', 'Vegetarian lunch and tea are included.'], ['clock', 'Desk opens', '9:00 AM, for name cards and tea.'], ['info', 'Certificate', 'Given to all who stay the full day.']],
    rsvp: 'There are thirty-six seats. Tell us your name and how many are coming from your school.', deadline: '2027-07-10', closing: ['Come with a question', 'Leave with a better one. We will keep the pencils sharp.', 'The team at Saral']
  }
});
config.demo.gallery = { show: true, title: 'Who is asking', items: [{ photo: 'asset:hetal', caption: 'Hetal, who answers with a question' }, { photo: 'asset:nirav', caption: 'Nirav, who writes the good ones down' }] };
config.assets = {
  hetal: { src: '/assets/nyotly-birthday/04-adults/woman-maroon-saree-b.webp', alt: 'A sample photograph of a woman smiling' },
  nirav: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
