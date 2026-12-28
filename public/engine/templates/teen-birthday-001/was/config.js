// The look this design had until 2026-12-28T10:16:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Teen birthday (13 to 17): a dark bedroom, a phone with one unread message. A tap fills the chat with bubbles and the LED strip lights the wall.
// Art: scripts/art/d_teen_birthday.py. Demo date: Saturday 22 May 2027.
export const config = design({
  id: 'teen-birthday-001', name: 'Group Chat', occasion: 'birthday', for: ['teen-birthday'], titleSuffix: 'Teen birthday invitation',
  words: { name: 'Birthday name', sub: 'Line below (e.g. is turning 15)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Tap the unread message', style: 'Modern', palette: 'pastel',
    summary: 'A teen birthday invitation: one tap and the group chat fills with bubbles, the LED strip glows and the bedroom wall lights up behind the name.',
    features: ['Group chat opening', 'LED strip and sticker wall', 'Plan shown as chat bubbles', 'Notes for parents', 'Countdown', 'Venue with Google Maps', 'Guest RSVP'] },
  fonts: ['Bricolage Grotesque:wght@600;700;800', 'DM Sans:wght@400;500;600;700'],
  palette: { lilac: '#B79BFF', lime: '#CDFF3A', black: '#15101F', pink: '#FF6FB5', violet: '#6B3FE0' },
  look: { foot: 'scene', cover: 'card', cards: 'plain', count: 'tiles', info: 'notes', head: 'left' },
  live: true, acts: { leave: [200, 500, 2.4], rsvp: { cam: [200, 480, 400], ar: 1 } },
  opening: { act: 'tap', kicker: '1 unread message', sayKick: 'New group chat', prompt: 'Tap to read it', label: 'Invitation: a teen birthday party',
    steps: [[150, 'c0'], [620, 'c1'], [1050, 'led'], [1300, 'c2'], [1750, 'c3']], nameAt: 1700, leaveAt: 5200, bits: { n: 18, cls: 'tn-hearts' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Typing…', events: 'The plan', venue: 'Drop a pin', info: 'Pinned notes', rsvp: 'You in?' },
  demo: {
    cover: { partnerA: 'Neel', subtitle: 'is turning 15', heading: 'You have been added', message: 'Pizza, one long playlist and a gaming corner nobody will leave. Mute your other chats.', date: '2027-05-22', time: '16:00', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'Hey you', hosts: 'Radhika & Suresh Menon (demo)', request: 'are letting us take over the terrace room for the birthday of', message: 'School is out, exams are done. Come as you are and bring your best song for the queue.' },
    events: [['Get in, get a sticker', '16:00', '16:30', 'Drop your song into the playlist and make a name sticker.'], ['Games and pizza', '16:30', '18:30', 'Two consoles, carrom doubles and a build-your-own pizza table.'], ['Lights off, cake on', '18:30', '20:00', 'Cake, group photo, then the playlist until pick-up.']],
    venue: ['The Menon terrace room (demo)', 'Indiranagar, Bengaluru, Karnataka', 'Third floor, lift on the left (demo)'],
    info: [['clock', 'Pick-up', 'Parents, please collect by 8 PM.'], ['food', 'Food', 'Veg pizza and an eggless cake too. Tell us about allergies.'], ['camera', 'Photos', 'Ask before you post anyone.'], ['contact', 'Parents', 'Radhika and Suresh are home all evening.']],
    rsvp: 'Reply here so we can order enough pizza.', deadline: '2027-05-18', closing: ['See you in the chat', 'No gifts needed. A song that everyone knows is better.', 'Neel']
  }
});
export default config;
