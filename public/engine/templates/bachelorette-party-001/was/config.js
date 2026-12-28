// The look this design had until 2026-12-28T02:59:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Bachelorette party: a pink satin lounge in half light. The guest pulls the heart cord: the room lights up, mirror light travels
// round the walls and the ball puts on heart sunglasses. Art: scripts/art/d_bachelorette_party.py. Demo date: Saturday 17 April 2027 (free choice; after Ramzan, which is about 9 February to 9 March).
export const config = design({
  id: 'bachelorette-party-001', name: 'Pink Mirrorball', occasion: 'engagement', for: ['bachelorette-party'], titleSuffix: 'Bachelorette party invitation', single: true,
  words: { name: 'Bride’s name', sub: 'Line below the name', date: 'Party date', time: 'Start time' },
  card: { opens: 'Pull the heart cord', style: 'Playful', palette: 'festive',
    summary: 'A bachelorette party invitation: guests pull a heart cord, a mirror ball lights a pink satin room and puts on heart sunglasses.',
    features: ['Pull-the-cord opening', 'Original mirror ball that lights the room', 'Evening plan with dress code', 'Countdown to the party', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Shrikhand', 'DM Sans:wght@400;600;700'],
  palette: { pink: '#FF8CBE', fuchsia: '#D01C6E', chrome: '#C8D2E6', wine: '#5B0A36', white: '#FFF6FA' },
  look: { foot: 'wide', cover: 'full', cards: 'ticket', count: 'strip', info: 'chips' }, coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 300, 2.4], rsvp: { cam: [200, 330, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 150, dir: 1 }, kicker: 'Before the big day, one big night', sayKick: 'It is a party for', prompt: 'Pull the heart cord', label: 'Invitation: a bachelorette party',
    steps: [[60, 'on'], [650, 'specs']], nameAt: 1500, leaveAt: 4900, bits: { n: 18, cls: 'bpHearts' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Lights on in', events: 'How the night goes', venue: 'Find the pink door', info: 'Girl code', rsvp: 'Are you in?' },
  demo: {
    cover: { partnerA: 'Naina', subtitle: 'is getting married soon', heading: 'The bachelorette', message: 'One pink room, one long playlist and all her favourite people. Come and dance with the bride.', date: '2027-04-17', time: '18:30', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'To the girls who know all the stories', hosts: 'Simran, Tara & Joanna (demo)', request: 'invite you to a bachelorette party for', message: 'We have been planning this since the day she called us, crying happily, from the lift. Please keep the playlist a secret.' },
    events: [['Glam hour', '18:30', '19:30', 'Mirrors, glitter, hair ties and pink mocktails. Come half ready.', 'Any shade of pink'], ['Dinner & the bride quiz', '19:45', '21:15', 'How well do you know her? The loser gives the first speech.'], ['The dance floor', '21:30', '23:45', 'Two hours of songs she knows by heart. Cake at eleven.', 'Shoes you can dance in']],
    venue: ['The Pink Room (demo)', 'Indiranagar, Bengaluru, Karnataka', 'Pink door beside the bakery (demo)'],
    info: [['gift', 'One small thing', 'Bring a printed photo of you and her for the memory wall.'], ['camera', 'Photos', 'Take many. Please ask the bride before you post.'], ['food', 'Food and drinks', 'Vegetarian and Jain plates are ready. The bar has plenty without alcohol.'], ['transport', 'Going home', 'Cabs are booked from the door until 12:30 AM.']],
    rsvp: 'We are counting sunglasses, one pair each. Tell us if you are coming.', deadline: '2027-04-09', closing: ['See you under the mirror ball', 'Wear pink, bring your best song and leave your phone in your bag for one dance.', 'Simran, Tara & Joanna']
  }
});
export default config;
