import { design } from '../../kit.js';
// DJ night: a crate of old records on the floor of a basement. The guest flicks through the sleeves until the last one, and that one is the party (own.js). Sleeves, venue and DJs are invented.
// Artwork: lit pieces made by scripts/art/lit/raatdj.py. Demo date: Saturday 12 June 2027.
export const config = design({
  id: 'dj-night-001', name: 'Level City', occasion: 'entertainment', for: ['dj-night'], titleSuffix: 'DJ Night invitation',
  words: { name: 'Party or DJ name', sub: 'Line below (e.g. the club and the sound)', date: 'Party date', time: 'Doors open at' },
  card: { opens: 'Flick through the records', style: 'Modern', palette: 'dark',
    summary: 'A DJ night invitation: a crate of old records on the floor of a basement. Your guest flicks through the sleeves, one after another, until the last one, and that one is your party.',
    features: ['A crate of records to flick through', 'A speaker to feel in your chest', 'Letter inside a record sleeve', 'Days on lights that jump', 'Rolls, headphones and a record', 'Photos under coloured lamps', 'A cab through the lanes', 'Paper bands for your notes', 'The door list with the guest’s name', 'Shoes that will not stop'] },
  fonts: ['Tilt Neon', 'Red Hat Text:wght@400;500;600;700'],
  palette: { night: '#060A1C', cyan: '#2BE4FF', magenta: '#FF3DBB', violet: '#5A1682', white: '#F1F5FF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'What shall we play?', sayKick: 'Save your knees for', prompt: 'Flick through them', label: 'Invitation: a DJ night' },
  music: { mood: 'festive', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Doors in', events: 'Who plays when', venue: 'Find the dance floor', info: 'At the door', rsvp: 'Get on the list', closing: 'Save your knees' },
  demo: {
    cover: { partnerA: 'After Ten', subtitle: 'DJ night at Lower Deck (demo), Pune', heading: 'House, garage and old Bollywood', message: 'Three DJs, one good sound system and a floor with nobody standing at the edge.', date: '2027-06-12', time: '20:30', city: 'Koregaon Park, Pune' },
    invite: { greeting: 'Hey, you', hosts: 'Rhea Kulkarni & Farhan Contractor (demo)', request: 'saved you a spot on the floor for', message: 'We turned thirty this year and we are not doing a quiet dinner. Bring one friend who dances.' },
    events: [['Doors and warm-up', '20:30', '22:00', 'Easy grooves by Tanvi K. Food comes out early, so eat now.'], ['The floor opens', '22:00', '23:30', 'Garage and house from Rehaan B.', 'Something you can move in'], ['After ten', '23:30', '01:00', 'Farhan digs out the Bollywood records. Lights up at one.', '']],
    venue: ['Lower Deck (demo)', 'Lane 7, Koregaon Park, Pune, Maharashtra', 'Blue door, one floor down (demo)'],
    info: [['info', '21 and over', 'Carry a photo ID. Your name is on the list.'], ['food', 'Food and water', 'Rolls till 11. Free water at both ends of the bar.'], ['transport', 'Getting home', 'Cabs wait on the main road. Please do not drink and drive.'], ['contact', 'Need help?', 'Find anyone with a pink band.']],
    rsvp: 'The room holds 150. Reply so the door knows your name.', deadline: '2027-06-09', closing: ['Rest your knees', 'Sleep on Friday. We need you on Saturday.', 'Rhea & Farhan']
  }
});
config.demo.gallery = { show: true, title: 'Under the lamps', items: [{ photo: 'asset:rhea', caption: 'Rhea, thirty since March' }, { photo: 'asset:farhan', caption: 'Farhan, thirty since April' }] };
config.assets = {
  rhea: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  farhan: { src: '/assets/nyotly-birthday/04-adults/man-navy-suit-a.webp', alt: 'A sample photograph of a man in a suit' }
};
export default config;
