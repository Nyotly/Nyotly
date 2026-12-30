import { design } from '../../kit.js';
// Dealer meet: a painted truck that will not move until somebody sounds the horn. The guest pulls the cord twice, the lamps come on and it rolls up to the gate (own.js). No map of any real place is drawn.
// Company, venue and people are invented. Artwork: lit pieces made by scripts/art/lit/gaadi.py. Demo date: Friday 16 July 2027.
export const config = design({
  id: 'dealer-meet-001', name: 'All Roads In', occasion: 'corporate', for: ['dealer-meet'], titleSuffix: 'Dealer meet invitation',
  words: { name: 'Meet or company name', sub: 'Company or theme below the name', date: 'Meet date', time: 'Registration opens at' },
  card: { opens: 'Pull the horn cord', style: 'Modern', palette: 'festive',
    summary: 'A dealer meet invitation: a painted truck waits on the road. Your guest pulls the horn cord twice, the lamps come on, and it rolls up to the gate with the name of the meet.',
    features: ['A horn cord to pull', 'Trucks coming in from every road', 'A bill book with its blue copy', 'Days on a yellow milestone', 'Kit bag, motor, lunch and a cup', 'Photos behind the counter', 'The last stretch of road', 'Painted panels for your notes', 'A shop board with the guest’s name', 'The back of the truck'] },
  fonts: ['Barlow Condensed:wght@600;700', 'Barlow:wght@400;600;700'],
  palette: { mist: '#F1F6F3', teal: '#07565A', yellow: '#FFC629', road: '#24474B', brick: '#E8562A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'It is not moving yet', sayKick: 'You are invited to', prompt: 'Pull the horn cord', label: 'Invitation: a dealer meet' },
  music: { mood: 'festive', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Gates open in', events: 'The day, stop by stop', venue: 'Find the venue', info: 'Before you travel', rsvp: 'Will you be there?', closing: 'Travel safely' },
  demo: {
    cover: { partnerA: 'Dealer Meet 2027', subtitle: 'Sahyog Pumps & Motors (demo)', heading: 'For our dealers', message: 'You have carried our pumps to farms and homes for years. Come and see what we are making next, and tell us what needs fixing.', date: '2027-07-16', time: '09:30', city: 'Rajkot, Gujarat' },
    invite: { greeting: 'Dear dealer partner', hosts: 'Bhavesh Kalariya & the sales team', request: 'invite you to our yearly meet at', message: 'You will see the new range working, hear the prices and schemes first, and sit with the people who answer your calls.' },
    events: [['Registration & breakfast', '09:30', '10:30', 'Collect your kit and folder at the front desk. Gathiya, jalebi and tea are ready.'], ['The new range', '10:30', '12:30', 'Three pumps running on stage, then the price list and the season’s schemes.'], ['Lunch & service desk', '12:30', '14:30', 'Bring your pending claims. The service team will sit with you one by one.'], ['Dealer awards', '14:30', '16:30', 'Thanks to our long-standing dealers, a group photograph, then tea.']],
    venue: ['Hotel Navrang Greens (demo)', 'Kalawad Road, Rajkot, Gujarat', 'Look for the yellow gate (demo)'],
    info: [['stay', 'Night stay', 'Coming from far? We have rooms for the night before. Tell us by 5 July.'], ['transport', 'Pick-up', 'Cars from the railway station and bus stand from 8:00 to 10:00.'], ['food', 'Meals', 'All meals are vegetarian. Jain food is ready if you ask.'], ['essentials', 'Please carry', 'Your dealer code and a list of open claims.']],
    rsvp: 'Tell us how many are coming from your shop.', deadline: '2027-07-05', closing: ['Travel safely', 'Call your area manager if you need help on the way. We will keep the tea hot.', 'Team Sahyog']
  }
});
config.demo.gallery = { show: true, title: 'Who answers your calls', items: [{ photo: 'asset:bhavesh', caption: 'Bhavesh, who quotes prices from memory' }, { photo: 'asset:komal', caption: 'Komal, service desk, line one' }] };
config.assets = {
  bhavesh: { src: '/assets/nyotly-birthday/04-adults/man-navy-suit-a.webp', alt: 'A sample photograph of a man smiling' },
  komal: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' }
};
export default config;
