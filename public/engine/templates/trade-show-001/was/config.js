// The look this design had until 2026-12-30T12:08:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Trade show: an empty hall and a roll of red carpet. The guest rolls it up the aisle, a pair of stalls lights up at every step and the name is on the banner at the far end (own.js). The forum and its makers are invented.
// Artwork: lit goods, lathe, hard hat and van made by scripts/art/lit. Demo dates: Thursday 9 to Saturday 11 September 2027.
export const config = design({
  id: 'trade-show-001', name: 'Five Stalls', occasion: 'corporate', for: ['trade-show'], titleSuffix: 'Trade show invitation',
  words: { name: 'Trade show or company name', sub: 'Industry or stall number', date: 'First day', time: 'Hall opens at' },
  card: { opens: 'Roll out the carpet', style: 'Modern', palette: 'festive',
    summary: 'A trade show invitation: an empty hall and a roll of red carpet. Your guest rolls it up the aisle, stalls light up on both sides, and the name is on the banner at the far end.',
    features: ['A carpet that lights the stalls', 'A conveyor of things made nearby', 'A packing slip for your words', 'Days on a machine counter', 'Crates, a lathe and a hard hat', 'Photos under stall awnings', 'A shuttle van to the hall', 'Enamel signs for your notes', 'A stall board with the guest’s name', 'A stamping press'] },
  fonts: ['Saira Condensed:wght@600;700;800', 'Saira:wght@400;600;700'],
  palette: { blue: '#1546D2', yellow: '#FFC91F', orange: '#FF6B3D', white: '#FFFFFF', ink: '#0A1C52' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T07:47:00Z',
  opening: { kicker: 'The hall is empty', sayKick: 'Visit us at', prompt: 'Roll the carpet up the aisle', label: 'Invitation to a trade show' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Hall opens in', events: 'What is on in the hall', venue: 'Getting to the hall', info: 'Plan your visit', rsvp: 'Register to visit' },
  demo: {
    cover: { partnerA: 'Made Nearby Expo', subtitle: '140 small manufacturers under one roof', heading: 'Trade show 2027', message: 'Meet the people who make the parts, the cloth, the jars and the machines you buy.', date: '2027-09-09', time: '10:00', city: 'Coimbatore, Tamil Nadu' },
    invite: { blessing: '', greeting: 'Dear buyer', hosts: 'Kongu Small Makers’ Forum', request: 'invites you to three days of samples, prices and plain talk', message: 'Entry is free for registered trade visitors. Find us at stall C 12, near the coffee counter.' },
    events: [['Buyers’ morning', '10:00', '13:00', 'Quiet hours for registered buyers, with samples ready at every stall.'], ['Live machine floor', '11:00', '17:00', 'See the looms, the packing line and the small robot arm at work.', '', '2027-09-10'], ['Open day', '10:00', '16:00', 'Students and first-time makers are welcome. The forum helps you find a mentor.', '', '2027-09-11']],
    venue: ['Hall B, Trade Grounds', 'Avinashi Road, Coimbatore, Tamil Nadu', 'Gate 3, beside the bus bay'],
    info: [['essentials', 'Entry pass', 'Show your reply on your phone at Gate 3.'], ['transport', 'Shuttle', 'Every 20 minutes from the railway station.'], ['parking', 'Parking', 'Free in lot P2 for visitors.'], ['food', 'Food court', 'Meals, tiffin and good filter coffee.']],
    rsvp: 'Tell us how many are coming from your company. Your pass will be ready at the gate.', deadline: '2027-09-06', closing: ['See you at the stall', 'Bring your questions and a big bag for the samples.', 'Kongu Small Makers’ Forum']
  }
});
config.demo.gallery = { show: true, title: 'Behind the counter', items: [{ photo: 'asset:selvi', caption: 'Selvi, jars that close properly' }, { photo: 'asset:murugan', caption: 'Murugan, gears since 1998' }] };
config.assets = {
  selvi: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  murugan: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
