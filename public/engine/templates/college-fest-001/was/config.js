// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// College fest: a wall of pasted posters at night. The top one is a teaser with zipped lips; the guest drags it down, it tears off
// and the two-colour riso print underneath shows what is on: music, theatre, photography and gaming.
// Art: scripts/art/d_college_fest.py. No fixed date in the year; most campus fests fall between October and March. Demo: Friday, 19 November 2027.
export const config = design({
  id: 'college-fest-001', name: 'Rip It Down', occasion: 'education', for: ['college-fest'], titleSuffix: 'College Fest invitation',
  words: { name: 'Fest name', sub: 'Line below (e.g. your college’s name)', date: 'First day', time: 'Gates open at' },
  card: { opens: 'Rip the top poster down', style: 'Playful', palette: 'festive',
    summary: 'A college fest invitation: guests rip a zipped-lips teaser off a wall at night, and a loud pink, blue and yellow line-up poster appears underneath.',
    features: ['Rip-the-poster opening', 'Original riso-style artwork', 'Two-day line-up as tickets', 'Entry and ID rules', 'Big countdown', 'Venue with Google Maps', 'Pass request by RSVP', 'Festive music'] },
  fonts: ['Dela Gothic One', 'Hanken Grotesk:wght@400;500;600;700;800'],
  palette: { pink: '#FF3D8B', blue: '#2A1FC4', yellow: '#FFE600', night: '#171046', white: '#FFFFFF' },
  look: { foot: 'scene', cover: 'poster', cards: 'ticket', count: 'big', info: 'notes', head: 'badge' },
  live: true, acts: { leave: [200, 420, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 240, dir: 1 }, kicker: 'Shh. Not yet.', sayKick: 'Now showing', prompt: 'Rip this poster down', label: 'Invitation: college fest',
    steps: [[60, 'rip'], [420, 'show']], nameAt: 1100, leaveAt: 4700, bits: { n: 18, cls: 'cf-bits' } },
  music: { mood: 'festive' },
  titles: { countdown: 'Doors in', events: 'The line-up', venue: 'Find the noise', info: 'Small print', rsvp: 'Get your pass' },
  demo: {
    cover: { partnerA: 'Halla Gulla 27', subtitle: 'The annual fest of Honge Arts College', heading: 'College fest', message: 'Two nights, four stages and one very long queue for momos. Every college is welcome.', date: '2027-11-19', time: '16:00', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'Hey, you', hosts: 'The Student Council, Honge Arts College', request: 'is making a lot of noise and wants you at', message: 'We built the stage, borrowed the lights and promised the warden it ends at ten. Bring your band, your crew or just your voice.' },
    events: [['Battle of the bands', '16:30', '19:00', 'Six campus bands, twenty minutes each. You vote.'], ['Street play and stage play', '11:00', '14:00', 'Nukkad on the main steps, then one-act plays inside.', '', '2027-11-20'], ['Photo walk and game room', '14:30', '17:30', 'Shoot the campus, or defend the high score.', '', '2027-11-20'], ['Last night concert', '18:30', '22:00', 'Folk, hip-hop and one surprise. Come early.', 'Loud colours', '2027-11-20']],
    venue: ['Honge Arts College, Main Ground', 'Jayanagar, Bengaluru, Karnataka', 'Gate 2, beside the bus stop'],
    info: [['info', 'College ID', 'No ID, no entry. Any college is fine.'], ['etiquette', 'Clean fest', 'No alcohol, smoking or drugs on campus.'], ['transport', 'Getting home', 'Shared cabs leave Gate 2 until 10:45 PM.'], ['contact', 'Feel unsafe?', 'Look for a volunteer in a yellow band.']],
    rsvp: 'Tell us your name and how many friends you are bringing. Passes are free.', deadline: '2027-11-15', closing: ['Tell everyone', 'Send this to the group that never replies. They will this time.', 'Halla Gulla crew']
  }
});
export default config;
