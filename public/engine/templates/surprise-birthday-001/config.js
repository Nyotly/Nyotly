import { design } from '../../kit.js';
// Lights Off, Shh: a dark flat, a torch and eyes behind the sofa. Find the switch and everybody jumps up. The page keeps the two times that matter, be hidden by and the arrival, one floor at a time.
export const config = design({
  id: 'surprise-birthday-001', name: 'Lights Off, Shh', occasion: 'birthday', for: ['surprise-birthday'], titleSuffix: 'surprise birthday invitation',
  words: { name: 'Who is the surprise for?', sub: 'Line below the name (e.g. does not know a thing)', date: 'Party date', time: 'Be hidden by' },
  card: { opens: 'Find the switch with a torch', style: 'Playful', palette: 'festive',
    summary: 'A surprise birthday told in the dark: sweep a torch for the light switch, friends leap up behind the sofa, and every guest promises to keep the secret.',
    features: ['A torch to find the light switch', 'Friends who jump up behind the sofa', 'A cord that hides them again', 'An invitation read through a keyhole', 'A secret file with ink to lift', 'The plan, one floor of the building at a time', 'A noise meter to hush', 'Photographs behind curtains', 'An entry phone for directions', 'Whispered rules to promise', 'A party horn for the reply', 'A zip for your lips'] },
  fonts: ['Bagel Fat One', 'Figtree:wght@400;500;600;700;800'],
  palette: { yellow: '#FFE88F', night: '#2A1A5E', pink: '#FF4F8B', teal: '#14B8A6', violet: '#5A2FD6' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T12:00:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Shh. Find the light switch', sayKick: 'Surprise! It is for', prompt: 'Move the torch', label: 'Invitation: a surprise birthday party' },
  music: { mood: 'festive', optIn: true },
  order: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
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
Object.assign(config.demo, {
  star: { show: true, title: 'The target', photo: 'asset:nikhil', line: 'Suspects nothing. Notices nothing', text: '', facts: [{ k: 'He thinks he is here to', v: 'Fix the Wi-Fi' }, { k: 'His only weakness', v: 'Mutton biryani' }, { k: 'Last surprise', v: 'He walked in early' }] },
  gallery: { show: true, title: 'Who is hiding here?', items: [{ photo: 'asset:gift', caption: 'Not a word, she said. Twice' }, { photo: 'asset:squad', caption: 'The people behind the sofa' }, { photo: 'asset:last', caption: 'Last year, badly kept secret' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  nikhil: { src: `${LIB}04-adults/man-denim-shirt-c.webp`, alt: 'A sample portrait' },
  gift: { src: `${LIB}32-family-moments/family-friends-surprise.webp`, alt: 'Friends surprising someone with a present' },
  squad: { src: `${LIB}23-birthday-moments/moment-group-selfie.webp`, alt: 'Friends taking a selfie' },
  last: { src: `${LIB}23-birthday-moments/moment-confetti-poppers.webp`, alt: 'Confetti poppers' }
};
export default config;
