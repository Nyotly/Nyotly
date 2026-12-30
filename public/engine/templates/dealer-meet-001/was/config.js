// The look this design had until 2026-12-30T06:35:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Dealer meet: a depot hub seen from the air. One touch lights the roads, six trucks drive in and the name lands on a road sign.
// No map of any real place is drawn. Company, venue and people are invented. Art: scripts/art/d_dealer_meet.py. Demo date: Friday 16 July 2027.
export const config = design({
  id: 'dealer-meet-001', name: 'All Roads In', occasion: 'corporate', for: ['dealer-meet'], titleSuffix: 'Dealer meet invitation',
  words: { name: 'Meet or company name', sub: 'Company or theme below the name', date: 'Meet date', time: 'Registration opens at' },
  card: { opens: 'Tap to light the roads', style: 'Modern', palette: 'festive',
    summary: 'A dealer meet invitation: one tap lights every road to the depot, trucks drive in, and dealers see the day plan, travel notes and reply form.',
    features: ['Roads-and-trucks opening', 'Day plan along a road', 'Countdown to the meet', 'Travel and stay notes for dealers', 'Venue with Google Maps', 'Dealer RSVP with count'] },
  fonts: ['Barlow Condensed:wght@600;700', 'Barlow:wght@400;600;700'],
  palette: { mist: '#F1F6F3', teal: '#07565A', yellow: '#FFC629', road: '#24474B', brick: '#E8562A' },
  look: { foot: 'scene', cover: 'split', cards: 'path', count: 'strip', info: 'list', head: 'left' },
  live: true, acts: { leave: [200, 480, 2.6], rsvp: { cam: [200, 480, 390], ar: 1 } },
  opening: { act: 'tap', kicker: 'Every road leads here', sayKick: 'You are invited to', prompt: 'Tap to light the roads', label: 'Invitation: dealer meet',
    steps: [[60, 'routes'], [650, 'drive'], [1900, 'hub']], nameAt: 2200, leaveAt: 5400 },
  music: { mood: 'cheerful' },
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
export default config;
