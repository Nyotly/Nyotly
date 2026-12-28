import { design } from '../../kit.js';
// 21st birthday: a small jazz club and the key to it. The guest turns a gold key in the door of number 21; inside, everything that can make a sound does (own.js).
// Demo date: Saturday 7 August 2027.
export const config = design({
  id: '21st-birthday-001', name: 'Fan and Mirror', occasion: 'birthday', for: ['21st-birthday'], titleSuffix: '21st birthday invitation',
  words: { name: 'Birthday name', sub: 'Line below (e.g. turns twenty-one)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Turn the gold key', style: 'Luxury', palette: 'dark',
    summary: 'A 21st birthday invitation set in a small jazz club: guests turn a gold key in the door of number 21, play the piano under the name and wake a trumpet, a bass and the drums.',
    features: ['A gold key to turn', 'A piano you can play', 'Trumpet, bass and drums that answer', 'A dressing-room mirror that lights', 'Photographs on a hand fan', 'A metronome counting down', 'Street lamps to the door', 'Coat-check notes', 'The key as the reply', 'A curtain call'] },
  fonts: ['Limelight', 'Josefin Sans:wght@400;600;700'],
  palette: { black: '#15110F', champagne: '#EBD3A6', coral: '#FF7461', blush: '#FBE4D9', brass: '#A9803F' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'You are expected inside', prompt: 'Turn the key', label: 'Invitation: a 21st birthday evening' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'The band starts in', events: 'Tonight’s set', venue: 'Down the street', info: 'Coat check', rsvp: 'Shall we save you a chair?' },
  demo: {
    cover: { partnerA: 'Ritika', subtitle: 'turns twenty-one', heading: 'Dress up, just this once', message: 'Dinner, a live trio and a mirror ball borrowed from her uncle’s attic.', date: '2027-08-07', time: '19:00', city: 'Kolkata, West Bengal' },
    invite: { greeting: 'Dear friends', hosts: 'Sharmila & Debashis Sen (demo)', request: 'request the pleasure of your company at the 21st birthday of our daughter', message: 'We gave her the key to the house years ago. This one is only for show.' },
    events: [['Arrivals', '19:00', '19:45', 'Lime sharbat, coffee and photographs by the mirror.', 'Black, with something coral'], ['Dinner', '19:45', '21:15', 'Seated, five courses, from kobiraji cutlet to mango mishti doi.'], ['Trio and dancing', '21:15', '23:00', 'Piano, double bass and drums. Cake at ten.']],
    venue: ['The Long Gallery (demo)', 'Ballygunge, Kolkata, West Bengal', 'Blue door opposite the tram depot (demo)'],
    info: [['parking', 'Parking', 'Valet at the front door from 6:45 PM.'], ['diet', 'Dinner', 'Tell us if you eat vegetarian, vegan or Jain.'], ['gift', 'Gifts', 'Please, only a note in her memory box.'], ['transport', 'Late ride', 'We will call your cab after the last song.']],
    rsvp: 'Seats are named, so please tell us who is coming with you.', deadline: '2027-07-25', closing: ['One more song', 'Wear the shoes you never get to wear.', 'The Sen family']
  }
});
Object.assign(config.demo, {
  star: { show: true, title: 'Top of the bill', photo: 'asset:ritika', line: 'Miss Ritika Sen', text: '', facts: [{ k: 'Sings', v: 'Only when nobody is home' }, { k: 'Never late for', v: 'Dessert' }, { k: 'Requests', v: 'Anything by Geeta Dutt' }] },
  gallery: { show: true, title: 'Fan mail', items: [{ photo: 'asset:hall', caption: 'The room, waiting' }, { photo: 'asset:duo', caption: 'With Arjun, who plays the bass' }, { photo: 'asset:mother', caption: 'Her first audience' }] }
});
const A = '/assets/nyotly-birthday/';
config.assets = {
  ritika: { src: `${A}04-adults/woman-gold-lace-b.webp`, alt: 'A sample portrait', w: 211, h: 298 },
  hall: { src: `${A}17-party-scenes/scene-banquet.webp`, alt: 'A hall set for the evening', w: 762, h: 329 },
  duo: { src: `${A}05-couples/couple-navy-lilac-b.webp`, alt: 'Two friends', w: 488, h: 334 },
  mother: { src: `${A}32-family-moments/family-mother-hug.webp`, alt: 'A mother and daughter', w: 293, h: 331 }
};
export default config;
