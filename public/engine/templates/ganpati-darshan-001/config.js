import { design } from '../../kit.js';
// Ganpati Darshan: a mandal's public pandal by night. The guest walks the queue under one lit gate after another, the bulbs come on row by
// row, and Ganpati shines at the end of it (own.js). Art: scripts/art/d_ganpati_darshan.py and puja_pieces.py.
// Ganeshotsav 2027: Saturday 4 September to Anant Chaturdashi, Tuesday 14 September (Drik Panchang, Hindutone).
export const config = design({
  id: 'ganpati-darshan-001', name: 'Mandal Lights', occasion: 'puja', for: ['ganpati-darshan'], titleSuffix: 'Ganpati Darshan invitation',
  words: { name: 'Mandal or host name', sub: 'Line below (e.g. invites you for darshan)', date: 'First day of darshan', time: 'Lights and aarti time' },
  card: { opens: 'Walk the queue to Bappa', style: 'Modern', palette: 'dark',
    summary: 'A Ganpati Darshan invitation: your guest drags forward under one lit gate after another, until the pandal stands full size and every bulb is on.',
    features: ['A walk through lit gates', 'Lights that change at a touch', 'Invitation as a donation receipt', 'Token machine for the days', 'Darshan passes on straps', 'Selfie point for photos', 'The queue from above', 'Walkie-talkies for the notes', 'Placard with the guest’s name', 'Switchboard behind the stage'] },
  fonts: ['Khand:wght@500;600;700', 'Mukta:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { night: '#0B1238', bulb: '#FFC24A', pink: '#FF4F8B', aqua: '#2FD6C0', royal: '#1D2A72' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'गणपती बाप्पा मोरया', kickerLang: 'mr', kicker: 'The queue starts here', sayKick: 'Come for darshan at', prompt: 'Drag up to walk in', label: 'Invitation: Ganpati Darshan at the mandal' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Lights come on in', events: 'Darshan passes', venue: 'Find the pandal', info: 'For an easy darshan', rsvp: 'When are you coming?', closing: 'Ganpati Bappa Morya!' },
  demo: {
    cover: { partnerA: 'Vatsalya Nagar Mitra Mandal', subtitle: 'invites you for Ganpati darshan', heading: 'Sarvajanik Ganeshotsav', message: 'Our children built Bappa a palace.', date: '2027-09-04', time: '19:00', city: 'Dadar, Mumbai' },
    invite: { blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear neighbours, old and new', hosts: 'Rohan Kadam, for the committee (demo)', request: 'invites you and your family for darshan', message: 'Our lane has kept this festival since 1974. The pandal is open every day until the visarjan on 14 September.' },
    events: [['Lights and first aarti', '19:00', '20:00', 'The bell rings, the bulbs come on and we sing together.'], ['Darshan every day', '07:00', '22:00', 'Aarti at 8 in the morning and 7.30 in the evening.', '', '2027-09-05'], ['Children’s evening', '17:30', '19:30', 'Drawing, a small play and modak for every child.', '', '2027-09-11'], ['Visarjan procession', '15:00', '20:00', 'We walk with Bappa to the sea, with dhol and lezim.', '', '2027-09-14']],
    venue: ['Mandal ground (demo)', 'Vatsalya Nagar, Dadar West, Mumbai', 'Behind the vegetable market (demo)'],
    info: [['clock', 'Shortest queue', 'Before ten in the morning.'], ['accessible', 'Easy access', 'A side gate for wheelchairs and elders.'], ['transport', 'By train', 'Seven minutes on foot from Dadar.'], ['food', 'Prasad', 'Modak and sheera, all vegetarian.']],
    rsvp: 'Tell us your evening and how many you are. Our volunteers will look out for you.', deadline: '2027-09-03', closing: ['Ganpati Bappa Morya!', 'Come once for the lights, and once in the quiet morning.', 'Vatsalya Nagar Mitra Mandal']
  }
});
config.demo.gallery = { show: true, title: 'Selfie point', items: [{ photo: 'asset:photo', caption: 'Fourth hour, still smiling' }, { photo: 'asset:kids', caption: 'Our youngest volunteers' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' }
};
export default config;
