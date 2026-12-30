import { design } from '../../kit.js';
// Press conference: a briefing room seen through a long lens, out of focus. The guest turns the ring until the microphones are sharp and the flashes go off (own.js). The channel marks are
// invented shapes; host, speakers and venue are invented. Artwork: original NYOTLY drawings, in own.js. Demo date: Tuesday 9 February 2027.
export const config = design({
  id: 'press-conference-001', name: 'Cameras Ready', occasion: 'corporate', for: ['press-conference'], titleSuffix: 'Press conference invitation',
  words: { name: 'Headline or organisation', sub: 'Line below the headline', date: 'Conference date', time: 'Start time' },
  card: { opens: 'Turn the lens until it is sharp', style: 'Modern', palette: 'light',
    summary: 'A press conference invitation: the briefing room through a long lens, out of focus. Your guest turns the ring until the microphones are sharp, the flashes go, and it is front page.',
    features: ['A lens ring to turn by hand', 'A front page in new editions', 'Letter as a stamped press release', 'Days on a studio clock', 'A microphone for every item', 'Photos on a marked contact strip', 'A broadcast van on its way', 'Crossword squares for your notes', 'A reserved chair with the guest’s name', 'A room full of raised hands'] },
  fonts: ['Anton', 'Newsreader:wght@400;600;700'],
  palette: { paper: '#F7F4EC', ink: '#141313', red: '#C20F1B', grey: '#C9C2B5', white: '#FFFFFF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Cameras ready', sayKick: 'Media are invited to', prompt: 'Turn the lens ring', label: 'Invitation: press conference' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The briefing begins in', events: 'Order of the briefing', venue: 'Briefing room', info: 'For the media', rsvp: 'Accredit your team', closing: 'See you in the front row' },
  demo: {
    cover: { partnerA: 'The River Report', subtitle: 'What 40 riverside towns told us', heading: 'Press conference', message: 'A sample study, read out in plain numbers. The full report will be handed over at the end.', date: '2027-02-09', time: '11:00', city: 'Nashik, Maharashtra' },
    invite: { greeting: 'To the editor and the city desk', hosts: 'Nirmal Tat Foundation (demo)', request: 'invites your reporter and photographer to the release of', message: 'Dr. Meenal Gokhale and the field team will present the findings and take questions in Marathi, Hindi and English.' },
    events: [['Media check-in', '10:30', '11:00', 'Collect your pass and press kit. Camera teams can set up from 10:00.'], ['The findings', '11:00', '11:30', 'A short presentation by Dr. Meenal Gokhale and two field officers.'], ['Questions', '11:30', '12:10', 'Open to all accredited media. Please say your name and publication.'], ['One-to-one interviews', '12:10', '13:00', 'Ten minutes each. Book a slot at the desk. Tea is served outside.']],
    venue: ['Tarangini Sabhagruha (demo)', 'College Road, Nashik, Maharashtra', 'Hall 2, ground floor (demo)'],
    info: [['camera', 'Cameras', 'A raised platform at the back, with power points.'], ['essentials', 'Audio', 'A sound feed is ready at the desk. Bring an XLR cable.'], ['contact', 'Press kit', 'Report, data tables and photographs on a link.'], ['parking', 'OB vans', 'Two bays on the east side. Call us to hold one.']],
    rsvp: 'Tell us how many are in your crew, and we will keep the passes ready.', deadline: '2027-02-07', closing: ['See you in the front row', 'Nothing in this note is for publication before 11:00 on the day. Thank you.', 'Media desk, Nirmal Tat Foundation']
  }
});
config.demo.gallery = { show: true, title: 'From the contact strip', items: [{ photo: 'asset:imran', caption: 'The spokesman, frame 14' }, { photo: 'asset:ritu', caption: 'The field officer, frame 22' }] };
config.assets = {
  imran: { src: '/assets/nyotly-birthday/04-adults/man-navy-suit-a.webp', alt: 'A sample photograph of a man in a suit' },
  ritu: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' }
};
export default config;
