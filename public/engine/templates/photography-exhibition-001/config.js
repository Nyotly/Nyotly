import { design } from '../../kit.js';
// Photography exhibition: a tray of developer under the red lamp. The guest rocks it, a mountain lake comes up on the paper and the white light goes on (own.js). The photographer and the gallery are invented.
// Artwork: four silver-print landscapes, computed by scripts/art/lit/chitra.py; no photograph is used. Demo date: Saturday, 13 November 2027.
export const config = design({
  id: 'photography-exhibition-001', name: 'Safelight', occasion: 'entertainment', for: ['photography-exhibition'], titleSuffix: 'Photography exhibition invitation',
  words: { name: 'Exhibition title', sub: 'Line below (e.g. photographs by the artist)', date: 'Date of the opening', time: 'Opening time' },
  card: { opens: 'Rock the tray, develop the print', style: 'Refined', palette: 'dark',
    summary: 'A photography exhibition invitation: a sheet of paper in a tray under the red lamp. Your guest rocks the tray, a mountain lake slowly comes up, the white light goes on and the name appears.',
    features: ['A print that develops as you rock it', 'Three prints under picture lamps', 'A box of photographic paper for your words', 'Days on a strip of film', 'Hot apple, a red tray and the old camera', 'Portraits that arrive as negatives', 'A jeep up the valley road', 'Lens apertures for your notes', 'A print signed with the guest’s name', 'A cord for the red light'] },
  fonts: ['Syncopate:wght@700', 'IBM Plex Sans:wght@400;500;600;700'],
  palette: { black: '#100809', safelight: '#FF3A24', silver: '#D9DADC', paper: '#F6F4F2', ink: '#F4EFED' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T08:11:00Z',
  opening: { kicker: 'Red light on', sayKick: 'An exhibition of photographs', prompt: 'Rock the tray, left and right', label: 'Invitation to a photography exhibition' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Lights on in', events: 'Opening evening', venue: 'The gallery', info: 'Before you come', rsvp: 'Will you be there?', closing: 'See you in the light' },
  demo: {
    cover: { partnerA: 'Slow Light', subtitle: 'Photographs of the high lakes', heading: 'Rohan Negi (demo)', message: 'Thirty silver prints, one old film camera and nine winters in the high mountains.', date: '2027-11-13', time: '17:30', city: 'Dehradun, Uttarakhand' },
    invite: { blessing: '', greeting: 'Dear friend', hosts: 'The Silver Room (demo)', request: 'invites you to the opening of', message: 'Every picture was printed by hand in a darkroom in Mussoorie. Rohan will be there to talk about cold fingers and long waits.' },
    events: [['Doors open', '17:30', '18:15', 'Walk through the thirty prints. Hot apple and ginger at the door.'], ['A print is made', '18:15', '19:00', 'Rohan develops one photograph in front of you, in red light.'], ['Questions and tea', '19:00', '20:00', 'Bring your own film camera if you have one.']],
    venue: ['The Silver Room (demo)', 'Rajpur Road, Dehradun, Uttarakhand', 'Beside the old bookshop (demo)'],
    info: [['clock', 'On view', 'Until 12 December, 11 am to 7 pm, not on Mondays.'], ['camera', 'Phones', 'Photos are fine. In the darkroom, screens stay off.'], ['info', 'Darkroom', 'Twelve people at a time. Ask for a slot when you reply.'], ['weather', 'Bring a layer', 'November evenings in the valley are cold.']],
    rsvp: 'Please reply so we can plan the darkroom groups.', deadline: '2027-11-08', closing: ['See you in the light', 'Take your time with each frame. The mountains did.', 'The Silver Room']
  }
});
config.demo.gallery = { show: true, title: 'Two portraits', items: [{ photo: 'asset:rohan', caption: 'Rohan Negi, nine winters up there' }, { photo: 'asset:ira', caption: 'Ira, who holds the reflector' }] };
config.assets = {
  rohan: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man smiling' },
  ira: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' }
};
export default config;
