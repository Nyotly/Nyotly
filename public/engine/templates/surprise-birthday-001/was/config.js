// The look this design had until 2026-12-28T12:00:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Surprise birthday: a dark living room, a door ajar and four pairs of blinking eyes. One tap on the wall switch and the lights,
// balloons and hidden friends jump up. The page leads with the two times that matter: be hidden by, and the birthday person
// arrives at. Art: scripts/art/d_surprise_birthday.py. Demo date: Saturday 21 August 2027.
export const config = design({
  id: 'surprise-birthday-001', name: 'Lights Off, Shh', occasion: 'birthday', for: ['surprise-birthday'], titleSuffix: 'surprise birthday invitation',
  words: { name: 'Who is the surprise for?', sub: 'Line below the name (e.g. does not know a thing)', date: 'Party date', time: 'Be hidden by' },
  card: { opens: 'Switch the lights on', style: 'Playful', palette: 'festive',
    summary: 'A surprise birthday invitation: the room is dark and eyes blink behind the sofa. Guests tap the switch, the lights come on and friends jump up.',
    features: ['Light-switch opening', 'Hidden friends who jump up', 'Two clear times: hide and surprise', 'Countdown to the secret day', 'Venue with Google Maps', 'Guest RSVP', 'Background music'] },
  fonts: ['Bagel Fat One', 'Figtree:wght@400;500;600;700;800'],
  palette: { yellow: '#FFE88F', night: '#2A1A5E', pink: '#FF4F8B', teal: '#14B8A6', violet: '#5A2FD6' },
  look: { foot: 'scene', cover: 'card', cards: 'tag', count: 'strip', info: 'notes', head: 'badge' },
  live: true, acts: { leave: [200, 480, 2.4], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Shh. Keep this a secret', sayKick: 'Surprise! It is a party for', prompt: 'Tap to switch on the lights', label: 'Invitation: a surprise birthday party',
    steps: [[160, 'light'], [340, 'jump'], [620, 'bang']], nameAt: 1300, bits: { n: 34, cls: 'supbits' } },
  music: { mood: 'festive' },
  titles: { countdown: 'Keep quiet for', events: 'The secret plan', venue: 'The hiding place', info: 'Rules of the secret', rsvp: 'Are you in on it?', closing: 'Not a word' },
  demo: {
    cover: { partnerA: 'Nikhil', subtitle: 'turns 35 and suspects nothing', heading: 'Shh, it is a surprise', message: 'He thinks he is coming over to fix our Wi-Fi. Be behind the sofa before he rings the bell.', date: '2027-08-21', time: '18:45', city: 'Versova, Mumbai' },
    invite: { blessing: '', greeting: 'Dear partners in crime', hosts: 'Farah & Joel (demo)', request: 'need your help to surprise our favourite neighbour', message: 'Do not call him, do not hint, and please do not post anything until the lights are on.' },
    events: [['Everyone in, phones silent', '18:45', '19:10', 'Come up by the back stairs. Pick a spot and a party hat.', 'Bright colours'], ['Lights off', '19:15', '19:30', 'He arrives at half past seven. No giggling.'], ['Surprise!', '19:30', '', 'Lights on, jump up, make a noise. Then cake.'], ['Biryani and games', '20:00', '23:00', 'Dinner, dumb charades and his school videos.']],
    venue: ['Flat 502, Sea Breeze (demo)', 'Yari Road, Versova, Mumbai', 'Use the back gate beside the bakery (demo)'],
    info: [['parking', 'Hide your car', 'Park on the next lane. He knows all our number plates.'], ['clock', 'Running late?', 'After 7:15, wait out of sight at the back gate. Farah will message you.'], ['contact', 'Questions', 'Message Farah only. Never the building group.'], ['gift', 'Presents', 'Leave them in the bathtub. Really.']],
    rsvp: 'Reply here, not in any group he can read.', deadline: '2027-08-16', closing: ['Not a word', 'If he asks about Saturday, you are washing your hair.', 'Farah and Joel']
  }
});
export default config;
