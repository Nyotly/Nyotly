// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Concert: a giant red guitar on the edge of an arena stage. The guest drags the pick across six strings; every string it crosses
// turns into a beam of light, then the neck fades and the full arena is behind it.
// Art: scripts/art/d_music_concert.py. No fixed date in the year. Demo: Saturday, 20 November 2027, Shillong. Band and artists are invented.
export const config = design({
  id: 'music-concert-001', name: 'Six Beams', occasion: 'entertainment', for: ['music-concert'], titleSuffix: 'Concert invitation',
  words: { name: 'Concert or artist name', sub: 'Line below (e.g. the band and the tour)', date: 'Concert date', time: 'Show starts at' },
  card: { opens: 'Strum strings into light', style: 'Modern', palette: 'dark',
    summary: 'A concert invitation: guests drag a pick across six guitar strings, each string becomes a beam of light, and a packed arena appears behind the name.',
    features: ['Strum-the-strings opening', 'Original guitar and arena artwork', 'Running order with set times', 'Gate, pass and parking details', 'Countdown to the first chord', 'Venue with Google Maps', 'Guest list by RSVP', 'Your own music'] },
  fonts: ['Saira Extra Condensed:wght@700;800;900', 'Saira Semi Condensed:wght@400;500;600;700'],
  palette: { black: '#09060F', violet: '#7A3CFF', red: '#FF2B3D', haze: '#2A1160', white: '#F6F2FF' },
  look: { foot: 'scene', cover: 'poster', cards: 'list', count: 'big', info: 'list', head: 'left' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 215, dir: 1 }, kicker: 'Six strings. Your move.', sayKick: 'Live in concert', prompt: 'Strum to the right', label: 'Invitation: concert',
    steps: [[80, 'ring'], [420, 'arena']], nameAt: 1300, leaveAt: 4700 },
  music: { mood: 'festive' },
  titles: { countdown: 'First chord in', events: 'Running order', venue: 'The venue', info: 'Before you come', rsvp: 'Claim your spot' },
  demo: {
    cover: { partnerA: 'Electric Pines', subtitle: 'The Umiam Line, live in Shillong', heading: 'One night. Two hours. No playback.', message: 'Eleven years of songs written in the rain, played loud on one cold night.', date: '2027-11-20', time: '18:30', city: 'Shillong, Meghalaya' },
    invite: { greeting: 'To everyone who sang along', hosts: 'The Umiam Line and Pinecone Live', request: 'invite you to stand in front of the speakers for', message: 'Banri Lyngdoh on vocals and guitar, Kyrmen Marbaniang on bass, Wanphai Nongrum on drums. The Laitumkhrah choir joins for the last three songs.' },
    events: [['Gates open', '16:30', '18:15', 'Come early for momos, jadoh and the front rail.'], ['Opening act: Tin Roof', '18:30', '19:15', 'Four college friends from Jowai and their first big stage.'], ['The Umiam Line', '19:45', '21:45', 'The full set, with the new record played from first song to last.', 'Warm layers. It drops to 8°C']],
    venue: ['Pinewood Arena Ground', 'Polo Hills, Shillong, Meghalaya', 'Gate 2 for guests with this invitation'],
    info: [['info', 'Your pass', 'Show your RSVP message and a photo ID at Gate 2.'], ['essentials', 'Leave at home', 'Big bags, glass bottles, drones and umbrellas.'], ['accessible', 'Step-free view', 'A raised deck beside the sound desk. Ask any volunteer.'], ['transport', 'Going home', 'Shared cabs to Police Bazar run until 11 PM.']],
    rsvp: 'Tell us how many of you are coming. We hold your places until 6 PM.', deadline: '2027-11-15', closing: ['See you at the rail', 'Rest your voice this week. You will need it on Saturday.', 'The Umiam Line']
  }
});
export default config;
