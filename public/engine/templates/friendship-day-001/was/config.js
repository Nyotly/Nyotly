// The look this design had until 2026-12-29T22:37:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Friendship Day: a band is pinned to a jeans pocket, as we did at school. Each touch weaves in one of five threads; when all five are in,
// the smiley charm is tied on and the photos fall into place. Art: scripts/art/d_friendship_day.py.
// Friendship Day in India is the first Sunday of August: Sunday 1 August 2027. (The UN's International Day of Friendship is 30 July.)
export const config = design({
  id: 'friendship-day-001', name: 'Five Threads', occasion: 'festivals', for: ['friendship-day'], titleSuffix: 'Friendship Day invitation',
  words: { name: 'Your group’s name', sub: 'Line below (e.g. are finally meeting again)', date: 'Date of the meet', time: 'Start time' },
  card: { opens: 'Weave the friendship band', style: 'Playful', palette: 'festive',
    summary: 'Guests touch five spools, and each thread weaves itself into a friendship band on a jeans pocket. A charm and old photos finish it.',
    features: ['Five-thread weaving opening', 'Original band, denim and photo artwork', 'Plan for the day', 'Countdown to the meet', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Bagel Fat One', 'DM Sans:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { denim: '#33549B', pink: '#FF4F8B', yellow: '#FFE04A', turquoise: '#1FC7B6', violet: '#8A6BFF' },
  look: { foot: 'wide', cover: 'frame', cards: 'path', count: 'round', info: 'grid', head: 'left' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 460, 400], ar: 1 } },
  opening: { act: 'each', eachWait: 900, kickerHi: 'यारों के नाम', kicker: 'One thread for each of us', sayKick: 'Same bench, same people', prompt: 'Touch the five spools', label: 'Invitation: Friendship Day meet',
    steps: [[40, 'charm'], [450, 'photos'], [900, 'doodle']], nameAt: 900, leaveAt: 4600, bits: { n: 20, cls: 'fd-bits' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'See you in', events: 'The plan, more or less', venue: 'Where', info: 'House rules', rsvp: 'In or out?', closing: 'Do not cancel' },
  demo: {
    cover: { partnerA: 'The Last Bench Gang', subtitle: 'is meeting again after nine years', heading: 'Friendship Day', message: 'Farah has the photos. Joel has the guitar. You only have to turn up.', date: '2027-08-01', time: '11:00', city: 'Indiranagar, Bengaluru' },
    invite: { greeting: 'Hello, you', hosts: 'Farah, Joel, Lakshmi & Dev (demo)', request: 'are calling everyone from Section B', message: 'No speeches and no networking. Partners, children and one well-behaved dog are welcome. Wear an old band if you still have one.' },
    events: [['Filter coffee & bands', '11:00', '12:30', 'Thread, beads and safety pins on the table. Make one, give it away.', 'Your oldest jeans'], ['Long lunch', '12:30', '15:00', 'Biryani from the old place, a veg biryani that is not an afterthought, and payasam.'], ['Photos & guitar', '15:00', '17:30', 'Everyone brings one embarrassing photo from college.']],
    venue: ['Farah’s terrace (demo)', '12th Main, Indiranagar, Bengaluru', 'Above the bookshop (demo)'],
    info: [['camera', 'Photos', 'Bring them printed. We are making a wall.'], ['transport', 'Metro', 'Indiranagar station, then a ten minute walk.'], ['diet', 'Food', 'Veg, egg and chicken. Write your allergies in the reply.'], ['weather', 'Rain', 'It is August. The terrace has a cover.']],
    rsvp: 'Reply by Wednesday. Silence will be counted as yes, plus dishes.', deadline: '2027-07-28', closing: ['Do not cancel', 'We have moved this date four times. This one is real.', 'The Last Bench Gang']
  }
});
export default config;
