// The look this design had until 2026-12-30T11:23:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Real estate project launch: a township seen from above at night, with every lamp off. The guest runs a finger along the road and the lamps come on behind it (own.js). The page makes no claim
// about price, returns, approvals or possession, and says that the plan is an artist's view. Artwork: original NYOTLY drawings, in own.js. Demo date: Saturday 17 April 2027.
export const config = design({
  id: 'real-estate-launch-001', name: 'Night Masterplan', occasion: 'housewarming', for: ['real-estate-launch'], titleSuffix: 'Real estate project launch invitation',
  words: { name: 'Project or township name', sub: 'Line below (e.g. a township by the lake)', date: 'Launch date', time: 'Start time' },
  card: { opens: 'Run a finger along the road', style: 'Luxury', palette: 'dark',
    summary: 'A project launch invitation: a township from above, after sunset. Your guest runs a finger along the road and the lamps come on behind it, round the lake and past the homes.',
    features: ['A road of lamps to light by hand', 'A car to send home', 'Letter under a street lamp', 'Days as rings on the water', 'A lamp for every hour', 'Photos on an open-air screen', 'A shuttle with its lights on', 'Park signposts for your notes', 'A letter box with the guest’s name', 'Stones to skip across the lake'] },
  fonts: ['Marcellus', 'Mulish:wght@400;500;600;700'],
  palette: { night: '#041A15', forest: '#0B3A2D', gold: '#E3BE6E', lamp: '#FFD98A', water: '#1C6673' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T03:40:00Z',
  opening: { kicker: 'A new address, by night', sayKick: 'You are invited to see', prompt: 'Follow the road', label: 'Invitation: a real estate project launch' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The lights come on in', events: 'Launch evening', venue: 'How to find us', info: 'For your visit', rsvp: 'May we save you a place?' },
  demo: {
    cover: { partnerA: 'Saptavan', subtitle: 'A township around a lake', heading: 'Project launch', message: 'Join us at dusk to walk the site, meet the planners and see the masterplan lit up.', date: '2027-04-17', time: '18:30', city: 'Hyderabad, Telangana' },
    invite: { greeting: 'Dear guest', hosts: 'The Saptavan team', request: 'request the pleasure of your company at the launch of', message: 'Spend an evening by the water. Look around, ask every question and take your time. There is nothing to sign.' },
    events: [['Arrival by the lake', '18:30', '19:15', 'A welcome drink and a short walk along the water.'], ['The masterplan', '19:15', '20:00', 'The planners explain the park, the lake, the club and the homes.', 'Evening wear'], ['Dinner under the trees', '20:00', '22:00', 'Hyderabadi and vegetarian dinner with live flute and sitar.']],
    venue: ['Saptavan site pavilion', 'Shankarpally Road, Hyderabad, Telangana', 'Follow the lamps from the main gate'],
    info: [['transport', 'Shuttle', 'A shuttle runs from the metro station every half hour from 5:30 PM.'], ['essentials', 'Footwear', 'The lake walk is on a gravel path, so wear flat shoes.'], ['accessible', 'Easy access', 'Carts are ready at the gate for anyone who needs one.'], ['info', 'About the pictures', 'Artist’s impression, not a site drawing. The project’s RERA number and website go here.']],
    rsvp: 'Please reply so that we can arrange your shuttle and dinner.', deadline: '2027-04-10', closing: ['Until the evening', 'We look forward to walking the grounds with you.', 'The Saptavan team']
  }
});
config.demo.gallery = { show: true, title: 'Before the first lamp', items: [{ photo: 'asset:planner', caption: 'The planner, who walked it first' }, { photo: 'asset:garden', caption: 'The one who chose the trees' }] };
config.assets = {
  planner: { src: '/assets/nyotly-birthday/04-adults/man-navy-waistcoat-d.webp', alt: 'A sample photograph of a man with folded arms' },
  garden: { src: '/assets/nyotly-birthday/04-adults/woman-maroon-saree-b.webp', alt: 'A sample photograph of a woman in a saree' }
};
export default config;
