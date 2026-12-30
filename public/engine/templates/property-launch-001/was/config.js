// The look this design had until 2026-12-30T11:20:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Property launch: an architect's white card lies folded. The guest draws the page open and a paper house stands up out of the fold, floor by floor (own.js). No price, return, booking or
// approval claims anywhere: the page is an invitation to see a model. Artwork: original NYOTLY drawings, in own.js. Demo date: Saturday 27 February 2027.
export const config = design({
  id: 'property-launch-001', name: 'Contour House', occasion: 'housewarming', for: ['property-launch'], titleSuffix: 'Property launch invitation',
  words: { name: 'Property or project name', sub: 'Line below (e.g. a first look at the model)', date: 'Launch date', time: 'Start time' },
  card: { opens: 'Draw the page open', style: 'Modern', palette: 'light',
    summary: 'A property launch invitation: a white card lies folded. Your guest draws the page open and a paper house stands up out of the fold, floor by floor, with trees and visitors.',
    features: ['A paper house that stands up', 'A sun to move round the model', 'Letter on an unrolling blueprint', 'Days on a sliding scale', 'Floor plans that draw themselves', 'Photos behind paper flaps', 'Compasses that walk the contours', 'Material samples to lift', 'A door plate with the guest’s name', 'A paper hill to plant'] },
  fonts: ['Josefin Sans:wght@300;400;600', 'Figtree:wght@400;500;600;700'],
  palette: { paper: '#F7F5F0', putty: '#DAD4C6', blueprint: '#2456A6', ink: '#1C2740', lamp: '#FFC86B' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T11:23:00Z', first: '2026-12-30T03:40:00Z',
  opening: { kicker: 'You are invited to a launch', sayKick: 'Introducing', prompt: 'Draw the page down', label: 'Invitation: a property launch' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the launch', events: 'The evening', venue: 'Visit us here', info: 'Plan your visit', rsvp: 'Shall we expect you?' },
  demo: {
    cover: { partnerA: 'Contour House', subtitle: 'Terraced homes on a hillside', heading: 'Property launch', message: 'We have worked on this model for two years. Come and walk around it with the people who designed it.', date: '2027-02-27', time: '17:30', city: 'Pune, Maharashtra' },
    invite: { greeting: 'Dear guest', hosts: 'Joglekar & Shaikh Architects', request: 'invite you to the launch of', message: 'See the model, open the drawings and ask us anything. The evening is a first look, with no obligation of any kind.' },
    events: [['Welcome & model', '17:30', '18:15', 'Coffee, and time to look closely at the paper model.'], ['How it was drawn', '18:15', '19:00', 'The architects explain the slope, the terraces and the light.', 'Smart casual'], ['Drawings & dinner', '19:00', '21:00', 'Floor plans on the tables and a light dinner on the terrace.']],
    venue: ['The Model Room', 'Baner Road, Pune, Maharashtra', 'Second floor, above the garden café'],
    info: [['parking', 'Valet parking', 'Hand over your car at the main porch.'], ['accessible', 'Lift access', 'A lift opens beside the Model Room.'], ['kids', 'Children', 'A paper-building table is ready for them.'], ['info', 'About the pictures', 'Artist’s impression only. The project’s RERA number and website go here.']],
    rsvp: 'Please reply with the number of guests so that we can seat you.', deadline: '2027-02-22', closing: ['Come and look around', 'We would love to show you what we have made.', 'Meera Joglekar & Imran Shaikh']
  }
});
config.demo.gallery = { show: true, title: 'The people with the pencils', items: [{ photo: 'asset:meera', caption: 'Meera, who drew the stairs four times' }, { photo: 'asset:imran', caption: 'Imran, who cut every tree' }] };
config.assets = {
  meera: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  imran: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man in a denim shirt' }
};
export default config;
