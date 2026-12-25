// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Media launch: a film slate on a dark set. The guest pulls the clapper down; it claps, the screen and the lamps come on
// and the title is written on the slate. The channel, film and people are invented.
// Art: scripts/art/d_media_launch.py. Demo date: Saturday 20 November 2027 (clear of the Diwali week).
export const config = design({
  id: 'media-launch-001', name: 'Scene One', occasion: 'corporate', for: ['media-launch'], titleSuffix: 'Media launch invitation',
  words: { name: 'Show, film or channel name', sub: 'Line below the title', date: 'Launch date', time: 'Gates open at' },
  card: { opens: 'Pull the clapper down', style: 'Modern', palette: 'dark',
    summary: 'A media launch invitation: guests pull a film clapper shut, the set lights up with the title on the slate, then see the evening plan and reply.',
    features: ['Film-slate opening', 'Viewfinder cover', 'Evening plan and first screening', 'Big countdown to the launch', 'Press and photo notes', 'Venue with Google Maps', 'Guest RSVP'] },
  fonts: ['Big Shoulders Display:wght@700;800', 'Sora:wght@400;600;700'],
  palette: { black: '#0A1114', teal: '#2EC4BF', orange: '#FF8A3C', slate: '#18242A', cream: '#F4EFE6' },
  coverWide: 'wide.svg',
  look: { foot: 'wide', cover: 'full', cards: 'tag', count: 'big', info: 'list', head: 'left' },
  live: true, acts: { leave: [200, 240, 2.4], rsvp: { cam: [200, 400, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 130, dir: 1 }, kicker: 'Quiet on set', sayKick: 'You are invited to', prompt: 'Pull the clapper down', label: 'Invitation: media launch',
    steps: [[0, 'clap'], [160, 'lit']], nameAt: 900, leaveAt: 4300 },
  music: { mood: 'festive' },
  titles: { countdown: 'We roll in', events: 'Call sheet', venue: 'On location', info: 'Notes from the crew', rsvp: 'Are you on the list?', closing: 'And that’s a wrap' },
  demo: {
    cover: { partnerA: 'Raasta Originals', subtitle: 'A new home for short films', heading: 'Media launch', message: 'Eight young directors, eight short films, one new channel. Watch the first two with us before anyone else does.', date: '2027-11-20', time: '18:00', city: 'Mumbai, Maharashtra' },
    invite: { greeting: 'Dear friend of the movies', hosts: 'Zoya Merchant & Kabir Lobo', request: 'invite you to the launch of', message: 'Raasta Originals (demo) will show short films from small towns, made by people who live there. The directors will be in the room.' },
    events: [['Gates & photo wall', '18:00', '18:45', 'Collect your pass, meet the directors and have a snack.'], ['The launch', '18:45', '19:15', 'The founders open the channel and introduce the eight films.'], ['First screening', '19:15', '20:15', 'Two short films, back to back. Phones off, please.'], ['Questions & dinner', '20:15', '22:00', 'Talk to the directors and the crew over dinner.']],
    venue: ['Stage 5, Lakeside Studios (demo)', 'Goregaon East, Mumbai, Maharashtra', 'Use the crew gate (demo)'],
    info: [['camera', 'Photographs', 'Welcome at the photo wall. No recording during the films.'], ['contact', 'Press', 'Posters, stills and film notes are ready at the desk.'], ['dress', 'Dress', 'Smart and easy. The stage floor is bare concrete.'], ['transport', 'Getting here', 'A shuttle runs from the station every 20 minutes.']],
    rsvp: 'Seats on the stage are few. Tell us your name and your count.', deadline: '2027-11-14', closing: ['And that’s a wrap', 'Thank you for giving new voices an evening. See you on set.', 'Team Raasta']
  }
});
export default config;
