import { design } from '../../kit.js';
// Teen birthday (13 to 17): the whole invitation lives on a phone. Notifications to flick away, a home screen, and an app for every part (own.js).
// Demo date: Saturday 22 May 2027.
export const config = design({
  id: 'teen-birthday-001', name: 'Group Chat', occasion: 'birthday', for: ['teen-birthday'], titleSuffix: 'Teen birthday invitation',
  words: { name: 'Birthday name', sub: 'Line below (e.g. is turning 15)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Flick the notifications away', style: 'Modern', palette: 'pastel',
    summary: 'A teen birthday invitation that lives on a phone: guests flick away a pile of notifications, join the group and open every part of the party from its own app.',
    features: ['Notifications to flick away', 'A home screen with real apps', 'The invitation typed as a chat', 'The plan as stories', 'Stickers that peel and move', 'An alarm that spins to the time left', 'A map with a dropping pin', 'Pinned notes to tick off', 'Slide to answer the call', 'Stickers to throw at the end'] },
  fonts: ['Bricolage Grotesque:wght@600;700;800', 'DM Sans:wght@400;500;600;700'],
  palette: { lilac: '#B79BFF', lime: '#CDFF3A', black: '#15101F', pink: '#FF6FB5', violet: '#6B3FE0' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'You have been added', prompt: 'Flick them away', label: 'Invitation: a teen birthday party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Alarm set', events: 'The plan', venue: 'Drop a pin', info: 'Pinned', rsvp: 'You in?' },
  demo: {
    cover: { partnerA: 'Neel', subtitle: 'is turning 15', heading: 'You have been added', message: 'Pizza, one long playlist and a gaming corner nobody will leave. Mute your other chats.', date: '2027-05-22', time: '16:00', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'Hey you', hosts: 'Radhika & Suresh Menon (demo)', request: 'are letting us take over the terrace room for the birthday of', message: 'School is out, exams are done. Come as you are and bring your best song for the queue.' },
    events: [['Get in, get a sticker', '16:00', '16:30', 'Drop your song into the playlist and make a name sticker.'], ['Games and pizza', '16:30', '18:30', 'Two consoles, carrom doubles and a build-your-own pizza table.'], ['Lights off, cake on', '18:30', '20:00', 'Cake, group photo, then the playlist until pick-up.']],
    venue: ['The Menon terrace room (demo)', 'Indiranagar, Bengaluru, Karnataka', 'Third floor, lift on the left (demo)'],
    info: [['clock', 'Pick-up', 'Parents, please collect by 8 PM.'], ['food', 'Food', 'Veg pizza and an eggless cake too. Tell us about allergies.'], ['camera', 'Photos', 'Ask before you post anyone.'], ['contact', 'Parents', 'Radhika and Suresh are home all evening.']],
    rsvp: 'Reply here so we can order enough pizza.', deadline: '2027-05-18', closing: ['See you in the chat', 'No gifts needed. A song that everyone knows is better.', 'Neel']
  }
});
Object.assign(config.demo, {
  star: { show: true, title: 'About Neel', photo: 'asset:neel', line: 'Fifteen. Taller than last week.', text: '', facts: [{ k: 'Currently on repeat', v: 'One song, since Tuesday' }, { k: 'Good at', v: 'Carrom, excuses' }, { k: 'Reply time', v: 'Three days' }] },
  gallery: { show: true, title: 'Camera roll', items: [{ photo: 'asset:crew', caption: 'The usual suspects' }, { photo: 'asset:mira', caption: 'Mira, DJ for the night' }, { photo: 'asset:room', caption: 'Movie corner' }] }
});
const A = '/assets/nyotly-birthday/';
config.assets = {
  neel: { src: `${A}03-teenagers/teen-boy-headphones-a.webp`, alt: 'A sample portrait', w: 311, h: 317 },
  crew: { src: `${A}23-birthday-moments/moment-group-selfie.webp`, alt: 'Friends taking a selfie', w: 394, h: 225 },
  mira: { src: `${A}03-teenagers/teen-girl-pink-peace-d.webp`, alt: 'A friend with pink headphones', w: 236, h: 260 },
  room: { src: `${A}24-games-and-entertainment/movie-night.webp`, alt: 'A screen, lights and cushions', w: 292, h: 217 }
};
export default config;
