// The look this design had until 2026-12-30T11:23:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Office relocation: one last carton, still open, with the office cat in it. The guest runs the tape across and it is shut (own.js). Below is the unpacking.
// Artwork: original NYOTLY drawings, in own.js. Demo date: Monday 5 April 2027.
export const config = design({
  id: 'office-relocation-001', name: 'On the Move', occasion: 'housewarming', for: ['office-relocation'], titleSuffix: 'Office relocation invitation',
  words: { name: 'Company or team name', sub: 'Line below (e.g. from the old place to the new)', date: 'First day or welcome date', time: 'Welcome time' },
  card: { opens: 'Tape up the last box', style: 'Playful', palette: 'light',
    summary: 'An office move invitation: one last carton is still open, and the office cat is in it. Your guest runs the tape across, the cat leaves, and the label says who has moved.',
    features: ['Tape gun to run across the box', 'A box with something else in it', 'Letter in bubble wrap that pops', 'One carton a day until the move', 'Office chairs that spin for every hour', 'Photos that straighten themselves', 'A loaded tempo in traffic', 'File drawers for what changes', 'A mug with the guest’s name', 'An office cat to find'] },
  fonts: ['Barlow Condensed:wght@500;600;700', 'Barlow:wght@400;500;600;700'],
  palette: { orange: '#F2641C', slate: '#2C3138', concrete: '#BFC3C9', paper: '#F7F4EF', plant: '#3F8A62' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T03:40:00Z',
  opening: { kicker: 'We are moving', sayKick: 'New address for', prompt: 'Pull the tape across', label: 'Invitation: our office is moving' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Doors open in', events: 'Welcome day', venue: 'Our new address', info: 'What changes', rsvp: 'Will you drop in?' },
  demo: {
    cover: { partnerA: 'Rao, Mistry & Pinto', subtitle: 'From Fort to Vikhroli', heading: 'We are moving', message: 'After sixteen years in Fort, we have packed the files, the lamp and the plant. Come and see where they landed.', date: '2027-04-05', time: '11:00', city: 'Vikhroli, Mumbai' },
    invite: { greeting: 'Dear clients, neighbours & friends', hosts: 'The team at Rao, Mistry & Pinto', request: 'invite you to our first day at the new office', message: 'Same people, same phone numbers, more daylight. There will be coffee, and one of us will show you to a proper chair.' },
    events: [['Ribbon and coffee', '11:00', '12:00', 'Our longest-serving colleague cuts the ribbon. Filter coffee follows.'], ['Office tour', '12:00', '13:00', 'Meeting rooms, the library and the balcony where the plant now lives.'], ['Lunch with the team', '13:00', '15:00', 'Parsi, Mangalorean and vegetarian dishes from our own families’ recipes.']],
    venue: ['Rao, Mistry & Pinto, new office', 'Fourth floor, LBS Marg, Vikhroli West, Mumbai', 'Orange building beside the bus depot'],
    info: [['info', 'From 5 April', 'Please send all post and couriers to the new address.'], ['contact', 'Phones and email', 'Nothing changes. Our numbers and emails stay the same.'], ['transport', 'By train', 'Vikhroli station is ten minutes away on foot.'], ['parking', 'Parking', 'Visitor bays are in the basement, next to the lift.']],
    rsvp: 'Tell us if you can come and we will keep a plate for you.', deadline: '2027-03-30', closing: ['See you at the new door', 'Thank you for every visit to the old one.', 'Rao, Mistry & Pinto']
  }
});
config.demo.gallery = { show: true, title: 'First on the new wall', items: [{ photo: 'asset:rao', caption: 'The Raos, 2011, Fort' }, { photo: 'asset:pinto', caption: 'Mistry, who carried nothing' }] };
config.assets = {
  rao: { src: '/assets/nyotly-birthday/05-couples/couple-forties-maroon-c.webp', alt: 'A sample photograph of two people' },
  pinto: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man with folded arms' }
};
export default config;
