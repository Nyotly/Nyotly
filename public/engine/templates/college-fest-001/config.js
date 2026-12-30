import { design } from '../../kit.js';
// College fest: a dark wall and a can of paint. The guest shakes it until it rattles and the whole name goes up in one yellow cloud (own.js). College, crew and bands are invented.
// Artwork: lit can, megaphone, momos, drums and gamepad made by scripts/art/lit/halla.py. No fixed date in the year; sample date Friday, 19 November 2027.
export const config = design({
  id: 'college-fest-001', name: 'Rip It Down', occasion: 'education', for: ['college-fest'], titleSuffix: 'College Fest invitation',
  words: { name: 'Fest name', sub: 'Line below (e.g. your college’s name)', date: 'First day', time: 'Gates open at' },
  card: { opens: 'Shake the can, spray the wall', style: 'Playful', palette: 'festive',
    summary: 'A college fest invitation: a dark wall and a can of paint. Your guest shakes it until it rattles, and the whole name goes up on the wall in one loud yellow cloud.',
    features: ['A can to shake', 'A megaphone with plenty to say', 'A poster with tear-off tabs', 'Days on a basket of momos', 'Drums, masks, a gamepad and a crowd', 'Photos printed in two inks', 'A skateboard to Gate 2', 'Tin badges for your notes', 'A wristband with the guest’s name', 'A group chat that finally replies'] },
  fonts: ['Dela Gothic One', 'Hanken Grotesk:wght@400;500;600;700;800'],
  palette: { pink: '#FF3D8B', blue: '#2A1FC4', yellow: '#FFE600', night: '#171046', white: '#FFFFFF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Shh. Not yet.', sayKick: 'Now showing', prompt: 'Shake the can', label: 'Invitation: college fest' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'Find them at the gate', items: [{ photo: 'asset:tara', caption: 'Tara, sound desk, do not touch it' }, { photo: 'asset:neil', caption: 'Neil, posters, all of them' }] };
config.assets = {
  tara: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman smiling' },
  neil: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
