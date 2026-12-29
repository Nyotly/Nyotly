// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Ganesh Chaturthi: Bappa sits in a flower makhar at home. The guest makes the three classic offerings (durva, red hibiscus,
// modak); each one travels to the thali, then the samai lamps light and the family's name appears.
// Art: scripts/art/d_ganesh_chaturthi.py. Ganesh Chaturthi 2027: 4 September.
export const config = design({
  id: 'ganesh-chaturthi-001', name: 'Bappa Morya', occasion: 'puja', for: ['ganesh-chaturthi'], titleSuffix: 'Ganesh Chaturthi invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. welcome Bappa home)', date: 'Ganesh Chaturthi date', time: 'Aarti time' },
  card: { opens: 'Offer durva, hibiscus and modak', style: 'Traditional', palette: 'festive',
    summary: 'A Ganesh Chaturthi invitation: guests offer durva, a red hibiscus and modaks, the samai lamps light, and Bappa welcomes them to your home.',
    features: ['Three-offerings opening', 'Original Ganpati and flower makhar', 'Aarti and prasad timings', 'Countdown to the sthapana', 'Venue with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Baloo 2:wght@500;600;700', 'Mukta:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { ivory: '#FFF7E8', crimson: '#A3163A', marigold: '#F29A1C', leaf: '#2F7034', ink: '#3A0E1C' },
  look: { foot: 'scene', cover: 'poster', cards: 'path', count: 'round', info: 'chips' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'each', kickerHi: '॥ गणपती बाप्पा मोरया ॥', kicker: 'Bappa is coming home', sayKick: 'Ganeshotsav at home with', prompt: 'Make the three offerings', label: 'Invitation: Ganesh Chaturthi at home',
    steps: [[200, 'lamps'], [700, 'lit']], nameAt: 1500, bits: { n: 22, cls: 'petals' } },
  music: { mood: 'devotional' },
  titles: { countdown: 'Bappa arrives in', events: 'Aarti & darshan', venue: 'Come home to us', rsvp: 'Will you join the aarti?' },
  demo: {
    cover: { partnerA: 'The Deshpande Family', subtitle: 'invites you for Bappa’s darshan', heading: 'Ganpati Bappa Morya', message: 'Bappa comes home on Ganesh Chaturthi. Join us for the aarti, the ukadiche modak and the happy noise.', date: '2027-09-04', time: '11:30', city: 'Pune, Maharashtra' },
    invite: { blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Sunita & Prakash Deshpande (demo)', request: 'invite you to welcome Ganpati Bappa at our home', message: 'The sthapana is on Saturday morning. Aarti is every evening at half past seven until the visarjan on the fifth day.' },
    events: [['Sthapana & puja', '11:30', '13:00', 'We seat Bappa, offer twenty-one durva and sing the first aarti.', 'Traditional'], ['Naivedya & lunch', '13:15', '15:00', 'Ukadiche modak, puran poli and a full Maharashtrian lunch.'], ['Evening aarti', '19:30', '20:30', 'Bring your voice, your taal and the children.', '', '2027-09-05']],
    venue: ['Deshpande home (demo)', 'Kothrud, Pune, Maharashtra', 'Near the city garden (demo)'],
    info: [['gift', 'Bring', 'Only flowers or durva, if you wish.'], ['info', 'Eco-friendly', 'Our murti is shaadu clay and is immersed at home.'], ['food', 'Prasad', 'Vegetarian food, no onion or garlic.'], ['parking', 'Parking', 'Along the lane behind the building.']],
    rsvp: 'Tell us how many modaks to steam for you.', deadline: '2027-09-01', closing: ['Ganpati Bappa Morya!', 'May he clear every obstacle from your path. See you at the aarti.', 'The Deshpandes']
  }
});
export default config;
