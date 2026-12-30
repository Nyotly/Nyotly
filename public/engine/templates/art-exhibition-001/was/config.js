// The look this design had until 2026-12-30T09:26:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Art exhibition: a canvas hangs crooked on a white gallery wall, only pencil on primer. The guest lifts it level; the bubble in
// the spirit level finds its centre and colour spreads out from the sun, stroke by stroke. The painting is our own.
// Art: scripts/art/d_art_exhibition.py. Demo date: Friday 26 November 2027.
export const config = design({
  id: 'art-exhibition-001', name: 'Hang It Straight', occasion: 'entertainment', for: ['art-exhibition'], titleSuffix: 'Art exhibition invitation',
  words: { name: 'Exhibition title', sub: 'Line below (e.g. paintings by the artist)', date: 'Date of the preview', time: 'Preview time' },
  card: { opens: 'Straighten the canvas, colour arrives', style: 'Minimal', palette: 'light',
    summary: 'An art exhibition invitation: guests lift a crooked canvas until it hangs straight, and colour spreads across the pencil drawing stroke by stroke.',
    features: ['Straighten-the-canvas opening', 'Original river painting', 'Preview evening programme', 'Countdown to the preview', 'Gallery with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Gloock', 'Hanken Grotesk:wght@400;500;600;700'],
  palette: { wall: '#FFFFFF', ultramarine: '#26357F', vermilion: '#D8372B', ochre: '#F2B33D', ink: '#1C1D26' },
  look: { foot: 'scene', cover: 'card', cards: 'plain', count: 'big', info: 'notes', head: 'left' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 170, dir: -1 }, kicker: 'One picture hangs crooked', sayKick: 'An exhibition of art', prompt: 'Push up to level it', label: 'Invitation to an art exhibition',
    steps: [[100, 'level'], [500, 'glow']], nameAt: 1100, leaveAt: 4900 },
  music: { mood: 'elegant' },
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
export default config;
