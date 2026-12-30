import { design } from '../../kit.js';
// Theatre: the lighting desk at the back of a dark house, three faders down. The guest pushes them up one by one and the light finds a postbox, a locked door and an empty chair (own.js). Artwork:
// original NYOTLY drawings, in own.js. Demo date: Saturday 27 March 2027, World Theatre Day.
export const config = design({
  id: 'theatre-performance-001', name: 'Third Bell', occasion: 'entertainment', for: ['theatre-performance'], titleSuffix: 'Theatre performance invitation',
  words: { name: 'Name of the play', sub: 'Line below (e.g. a new play in two acts)', date: 'Date of the show', time: 'Curtain time' },
  card: { opens: 'Bring up the lights', style: 'Traditional', palette: 'dark',
    summary: 'A theatre invitation: a dark house and three faders on the lighting desk. Your guest pushes them up one by one, and the light finds a postbox, a locked door and an empty chair.',
    features: ['Three lights to bring up', 'Scenery to change', 'Letter slit open with a knife', 'Days on a dressing-room mirror', 'A costume for every hour', 'Photos behind small curtains', 'A postman on his cycle', 'A props table for your notes', 'A ticket with the guest’s name', 'Roses at the curtain call'] },
  fonts: ['Abril Fatface', 'Alegreya Sans:wght@400;500;700;800'],
  palette: { green: '#0F4334', crimson: '#B3213A', ivory: '#F8F1E2', brass: '#C9A45C', ink: '#14241E' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'The house is dark', sayKick: 'Coming to this stage', prompt: 'Push the lights up', label: 'Invitation to a play' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Curtain up in', events: 'The running order', venue: 'The playhouse', info: 'Before the bell', rsvp: 'Shall we keep your seat?' },
  demo: {
    cover: { partnerA: 'A Letter for Leela', subtitle: 'A new play in two acts', heading: 'The Mezzanine Players present', message: 'A postman, a locked house and a letter that is thirty years late. Come and find out what it says.', date: '2027-03-27', time: '19:30', city: 'Pune, Maharashtra' },
    invite: { blessing: '', greeting: 'Dear friends of the theatre', hosts: 'The Mezzanine Players (demo)', request: 'invite you to the opening night of our new play', message: 'We open on World Theatre Day. Eleven actors, two musicians and one very old postbox have been working towards this evening since December.' },
    events: [['The foyer opens', '18:30', '19:15', 'Collect your seat number and have a cup of filter coffee.'], ['Act One: The Postman', '19:30', '20:25', 'The third bell rings at half past seven. Please be seated by then.'], ['Interval', '20:25', '20:40', 'Fifteen minutes. Tea, batata vada and opinions.'], ['Act Two: The Letter', '20:40', '21:30', 'Stay after the bows to meet the cast on the stage.']],
    venue: ['Lantern Lane Playhouse (demo)', 'Erandwane, Pune, Maharashtra', 'Behind the public library (demo)'],
    info: [['clock', 'Latecomers', 'Doors close at the third bell. Late guests are seated at the interval.'], ['camera', 'Phones and photos', 'Please switch phones off. Photos are welcome at the curtain call.'], ['kids', 'Age', 'Suitable for ages ten and above. The play is in English and Marathi.'], ['accessible', 'Access', 'Step-free seats in row A. Tell us and we will keep one.']],
    rsvp: 'The house has 140 seats. Tell us how many to hold for you.', deadline: '2027-03-20', closing: ['See you at the third bell', 'Thank you for keeping live theatre alive. The best seat in the house is the one you fill.', 'The Mezzanine Players']
  }
});
config.demo.gallery = { show: true, title: 'Two of the company', items: [{ photo: 'asset:leela', caption: 'Leela, who never gets the letter' }, { photo: 'asset:postman', caption: 'The postman, out of costume' }] };
config.assets = {
  leela: { src: '/assets/nyotly-birthday/04-adults/woman-maroon-saree-b.webp', alt: 'A sample photograph of a woman in a saree' },
  postman: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
