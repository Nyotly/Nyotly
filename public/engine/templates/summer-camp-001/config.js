import { design } from '../../kit.js';
// Summer camp: a flat stone and a lake at sunrise. The guest flicks it, it skips five times towards the hills and a kingfisher goes after the last ring (own.js). Setting: Wayanad (Kerala),
// tea hills; the bird is the white-throated kingfisher. Artwork: lit pieces made by scripts/art/lit/camp.py. No fixed date; the demo runs Monday 26 to Friday 30 April 2027, in Kerala's summer holidays.
export const config = design({
  id: 'summer-camp-001', name: 'Unzip the Morning', occasion: 'education', for: ['summer-camp'], titleSuffix: 'Summer camp invitation',
  words: { name: 'Camp name', sub: 'Line below (e.g. ages and days)', date: 'First day', time: 'Reporting time' },
  card: { opens: 'Skip a stone on the lake', style: 'Playful', palette: 'light',
    summary: 'A summer camp invitation: a flat stone and a still lake at sunrise. Your guest flicks it, it skips five times towards the hills, and a kingfisher goes after the last ring.',
    features: ['A stone to skip on the lake', 'A kingfisher who fishes', 'Letter on the washing line', 'Days on a compass', 'A stitched badge for every day', 'Photos through binoculars', 'A bus round the hairpin bends', 'Painted signboards for your notes', 'A canoe with your child’s name', 'A campfire with one more song'] },
  fonts: ['Paytone One', 'Outfit:wght@400;500;600;700'],
  palette: { orange: '#FF8A2B', aqua: '#0F9FB0', sun: '#FFD23F', leaf: '#2E8B57', pink: '#E03A72' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T05:23:00Z',
  opening: { kicker: 'Six in the morning', sayKick: 'Good morning from', prompt: 'Flick the stone', label: 'Invitation: summer camp' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The bus leaves in', events: 'Five days by the lake', venue: 'Where the bus waits', info: 'What parents ask us', rsvp: 'Is your child coming?' },
  demo: {
    cover: { partnerA: 'Camp Kingfisher', subtitle: 'Five days in Wayanad for ages 9 to 13', heading: 'Summer camp 2027', message: 'Canoes before breakfast, kites after tea, and no screens in between.', date: '2027-04-26', time: '07:00', city: 'Kozhikode to Wayanad' },
    invite: { greeting: 'Dear parents', hosts: 'Anitha Kurian and Faisal Rahman, camp leads (demo)', request: 'invite your child to five days outdoors', message: 'Forty children, ten trained adults and one patient cook. Everyone learns to paddle, pitch a tent and cook one meal.' },
    events: { show: true, title: 'Five days by the lake', layout: 'spotlight', timer: 'none', items: [
      ['Tents up', '2027-04-26', '14:00', '17:30', 'Each group of five chooses a spot and pitches its own tent.'],
      ['First canoe morning', '2027-04-27', '06:30', '08:30', 'Life jackets on. Two children and one instructor in every canoe.'],
      ['Kite workshop', '2027-04-28', '16:00', '18:00', 'We make paper kites and fly them with cotton thread.'],
      ['Campfire & stories', '2027-04-29', '19:00', '21:00', 'Songs, roasted corn, and the results of the great cooking match.']
    ].map(([name, date, start, end, description]) => ({ name, date, start, end, description, venue: 'Kingfisher lake camp, Wayanad (demo)', style: 'classic', tone: 'auto', dressCode: '' })) },
    venue: ['Lakeside School, main gate (demo)', 'Chevayur, Kozhikode, Kerala', 'Bus leaves 7:15 AM Monday, back by 5 PM Friday (demo)'],
    info: [['medical', 'Safety', 'A nurse stays at camp. Separate tents for girls and boys. The clinic is fifteen minutes away.'], ['food', 'Food', 'Kerala meals, vegetarian or not. Tell us about allergies.'], ['essentials', 'Pack', 'Cap, sunscreen, torch, raincoat, two towels and old clothes.'], ['contact', 'News from camp', 'Photos to parents every night at nine. You can call the camp lead at any time.']],
    rsvp: 'Forty places. Reply with your child’s name and age and we will send the form.', deadline: '2027-04-10', closing: ['Pack the old shoes', 'They will come home muddy, tired and full of stories. We think that is the point.', 'The Camp Kingfisher team']
  }
});
config.demo.gallery = { show: true, title: 'Seen from the far bank', items: [{ photo: 'asset:anitha', caption: 'Anitha miss, camp lead' }, { photo: 'asset:faisal', caption: 'Faisal sir, who burnt the corn' }] };
config.assets = {
  anitha: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
  faisal: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
