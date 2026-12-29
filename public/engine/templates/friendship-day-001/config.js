import { design } from '../../kit.js';
// Friendship Day: a class is in session and a folded chit has to reach the last bench while the teacher writes on the board (own.js).
// The friendship band is in the reply, with the guest's name in beads. Art: scripts/art/d_friendship_day.py and puja_pieces.py.
// Friendship Day in India is the first Sunday of August: Sunday 1 August 2027. (The UN's International Day of Friendship is 30 July.)
export const config = design({
  id: 'friendship-day-001', name: 'Five Threads', occasion: 'festivals', for: ['friendship-day'], titleSuffix: 'Friendship Day invitation',
  words: { name: 'Your group’s name', sub: 'Line below (e.g. are finally meeting again)', date: 'Date of the meet', time: 'Start time' },
  card: { opens: 'Pass the chit to the last bench', style: 'Playful', palette: 'festive',
    summary: 'A Friendship Day invitation from the classroom: guests slide a folded chit from bench to bench while the teacher writes, and open it at the last one.',
    features: ['Chit passed under the teacher’s nose', 'Paper planes for the blackboard', 'Board that is wiped clean', 'The plan in covered notebooks', 'Photos developed from the negative', 'Map in blue pen', 'Folded fortune teller', 'Band with the guest’s name in beads', 'A game of FLAMES'] },
  fonts: ['Bagel Fat One', 'DM Sans:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { denim: '#33549B', pink: '#FF4F8B', yellow: '#FFE04A', turquoise: '#1FC7B6', violet: '#8A6BFF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-29T22:37:00Z',
  opening: { kickerHi: 'यारों के नाम', kicker: 'Pass it to the last bench', sayKick: 'Same bench, same people', prompt: 'Slide the chit down', label: 'Invitation: Friendship Day meet' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'Embarrassing photos', items: [{ photo: 'asset:photo', caption: 'Farah still has this camera' }, { photo: 'asset:kids', caption: 'Lakshmi and Dev, class two' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of friends and family' },
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' }
};
export default config;
