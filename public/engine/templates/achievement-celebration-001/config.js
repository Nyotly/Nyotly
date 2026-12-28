import { design } from '../../kit.js';
// Flag on the Summit: haul a rope until the flag is up, turn a paper mountain, and climb the page past camps, snow and a cairn to the top.
export const config = design({
  id: 'achievement-celebration-001', name: 'Flag on the Summit', occasion: 'birthday', for: ['achievement-celebration'], titleSuffix: 'Achievement Celebration invitation',
  words: { name: 'Name of the person', sub: 'The achievement (e.g. finished her first marathon)', date: 'Party date', time: 'Starts at' },
  card: { opens: 'Haul the rope until the flag is up', style: 'Modern', palette: 'light',
    summary: 'An achievement told as a climb: haul up the flag, turn a paper mountain in your hand, pass the lit camps and the cairn, and shout from the top.',
    features: ['A flag to haul up by hand', 'A paper mountain that turns', 'A map that unfolds', 'A medal for the hero of the day', 'Camps that light up at night', 'A cairn guests add stones to', 'Photographs on a climbing rope', 'A zip line to the venue', 'A backpack to pack', 'Clip on to the rope to reply', 'An echo from the summit'] },
  fonts: ['Big Shoulders Display:wght@700;800;900', 'Albert Sans:wght@400;500;600;700;800'],
  palette: { vermilion: '#D63C1E', snow: '#FBFCFD', ice: '#C9D8E4', ink: '#1B2A3A', flag: '#FFC53A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'The last stretch', sayKick: 'All the way to the top', prompt: 'Pull the rope down', label: 'Invitation: achievement celebration' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Days to the summit lunch', events: 'The easy part', venue: 'Base camp', info: 'Pack light', rsvp: 'Are you climbing with us?' },
  demo: {
    cover: { partnerA: 'Kavita Negi', subtitle: 'finished her first marathon at 46', heading: 'Achievement celebration', message: 'Forty-two kilometres, two old knees and one stubborn woman. Come and eat with her.', date: '2027-11-20', time: '11:00', city: 'Shimla, Himachal Pradesh' },
    invite: { greeting: 'Dear friends and family', hosts: 'Rajeev, Tanya & Kabir Negi (demo)', request: 'invite you to celebrate', message: 'Three years ago she could not run to the bus stop. She trained at five every morning, stopped for a bad ankle, and started again. If you ever held a water bottle or minded the shop for her, this lunch is for you too.' },
    events: [['One slow kilometre', '11:00', '11:45', 'An easy walk together through the deodars. Running is not allowed.', 'Walking shoes'], ['Lunch in the garden', '12:30', '14:30', 'Chana madra, siddu with ghee, rice and warm meetha.'], ['Thank you, one by one', '14:30', '15:30', 'Kavita has a list of names and a few words for each.']],
    venue: ['Deodar House (demo)', 'Mashobra, Shimla, Himachal Pradesh', 'Five minutes above the bus stop (demo)'],
    info: [['weather', 'Cold after three', 'Bring a warm layer, even if the sun is out.'], ['accessible', 'Not walking?', 'Come straight for lunch at 12:30. The garden is level.'], ['gift', 'No gifts', 'Bring a story from the training days.'], ['parking', 'Parking', 'Small cars only. Please share a ride.']],
    rsvp: 'Tell us how many plates, and whether you will walk the kilometre.', deadline: '2027-11-14', closing: ['See you at the top', 'Nobody gets up a hill alone. Thank you for every push.', 'Kavita, Rajeev, Tanya and Kabir']
  }
});
Object.assign(config.demo, {
  star: { show: true, title: 'The climber', photo: 'asset:kavita', line: 'Slow is still a speed', text: '', facts: [{ k: 'First run', v: '400 metres, then tea' }, { k: 'Alarm set for', v: '4:45 AM, three years' }, { k: 'At the finish line', v: 'Asked for pickle' }] },
  gallery: { show: true, title: 'On the way up', items: [{ photo: 'asset:team', caption: 'The support team, very loud' }, { photo: 'asset:hug', caption: 'Kilometre forty-two' }, { photo: 'asset:cake', caption: 'Recovery food' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  kavita: { src: `${LIB}04-adults/woman-maroon-saree-b.webp`, alt: 'A sample portrait' },
  team: { src: `${LIB}23-birthday-moments/moment-confetti-poppers.webp`, alt: 'Friends with confetti' },
  hug: { src: `${LIB}32-family-moments/family-mother-hug.webp`, alt: 'A mother and daughter hugging' },
  cake: { src: `${LIB}23-birthday-moments/moment-family-cake.webp`, alt: 'A family with a cake' }
};
export default config;
