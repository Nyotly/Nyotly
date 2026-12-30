import { design } from '../../kit.js';
// Art exhibition: a loaded brush over a jar of clean water. The guest dips it, the blue opens like a cloud and the river paints itself on the wall (own.js). Painter, paintings and gallery are our own.
// Artwork: lit brush, glass jar and paint tubes made by scripts/art/lit/mela.py. Sample date: Friday 26 November 2027.
export const config = design({
  id: 'art-exhibition-001', name: 'Hang It Straight', occasion: 'entertainment', for: ['art-exhibition'], titleSuffix: 'Art exhibition invitation',
  words: { name: 'Exhibition title', sub: 'Line below (e.g. paintings by the artist)', date: 'Date of the preview', time: 'Preview time' },
  card: { opens: 'Dip the brush', style: 'Minimal', palette: 'light',
    summary: 'An art exhibition invitation: a loaded brush over a jar of clean water. Your guest dips it, the blue opens like a cloud, and a river paints itself on the wall.',
    features: ['A brush to dip', 'One painting that lives through a whole day', 'Your words on the back of a canvas', 'Days laid on with a palette knife', 'A door, a row of canvases and tea', 'Photos under dust sheets', 'A ferry past the fishing nets', 'Tubes of paint for your notes', 'The guest’s portrait in one line', 'A canvas to finish together'] },
  fonts: ['Gloock', 'Hanken Grotesk:wght@400;500;600;700'],
  palette: { wall: '#FFFFFF', ultramarine: '#26357F', vermilion: '#D8372B', ochre: '#F2B33D', ink: '#1C1D26' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T09:26:00Z',
  opening: { kicker: 'The water is still clean', sayKick: 'An exhibition of art', prompt: 'Dip the brush', label: 'Invitation to an art exhibition' },
  music: { mood: 'calm', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the preview', events: 'The evening', venue: 'The gallery', info: 'For visitors', rsvp: 'Will you come to the preview?', closing: 'Come and look slowly' },
  demo: {
    cover: { partnerA: 'River Hours', subtitle: 'New paintings by Anjali Menoth', heading: 'Room Nine Gallery', message: 'Fifteen canvases made on one jetty, each at a different hour of the day.', date: '2027-11-26', time: '18:00', city: 'Mattancherry, Kochi' },
    invite: { blessing: '', greeting: 'Dear friend of the gallery', hosts: 'Room Nine Gallery', request: 'invites you to the preview evening of', message: 'Anjali spent two years painting the same bend of the backwaters. She will walk you through the room and tell you which hour was the hardest.' },
    events: [['Doors and first look', '18:00', '18:45', 'The room is quiet and the light is good. Come early if you like space.'], ['Walk with the artist', '18:45', '19:30', 'Anjali talks through five of the paintings, from dawn to dusk.'], ['Tea on the verandah', '19:30', '20:30', 'Sulaimani chai, banana fritters and conversation.']],
    venue: ['Room Nine Gallery', 'Mattancherry, Kochi, Kerala', 'First floor, above the spice godown'],
    info: [['clock', 'On view', 'Until 19 December, 11 am to 7 pm. Closed on Mondays.'], ['camera', 'Photos', 'Welcome, without flash.'], ['kids', 'Children', 'Sketch boards and crayons are kept by the window.'], ['info', 'Buying a work', 'Ask at the desk for the price list.']],
    rsvp: 'The room holds sixty. Please tell us if you are coming.', deadline: '2027-11-22', closing: ['Come and look slowly', 'A painting takes months. Give each one a full minute.', 'Room Nine Gallery']
  }
});
config.demo.gallery = { show: true, title: 'Lift the sheet', items: [{ photo: 'asset:anjali', caption: 'Anjali, two years on one jetty' }, { photo: 'asset:babu', caption: 'Babu, who lent her the boat' }] };
config.assets = {
  anjali: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  babu: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
