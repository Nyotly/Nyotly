// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Summer camp: the guest wakes up inside an orange tent. One tap runs the zip up, the flaps swing away, and there is the lake with a
// canoe, two kites and the camp's kingfisher. Setting: Wayanad (Kerala), tea hills and coconut palms.
// Art: scripts/art/d_summer_camp.py. No fixed date; the demo runs Monday 26 April to Friday 30 April 2027, in Kerala's summer holidays.
export const config = design({
  id: 'summer-camp-001', name: 'Unzip the Morning', occasion: 'education', for: ['summer-camp'], titleSuffix: 'Summer camp invitation',
  words: { name: 'Camp name', sub: 'Line below (e.g. ages and days)', date: 'First day', time: 'Reporting time' },
  card: { opens: 'Unzip the tent door', style: 'Playful', palette: 'light',
    summary: 'A summer camp invitation: guests tap the zip inside a tent, the flaps swing away, and a lake with a canoe, kites and a kingfisher appears.',
    features: ['Tent-zip opening', 'Original lake, canoe and kingfisher art', 'Day-by-day camp plan', 'Packing and safety notes', 'Countdown to camp', 'Meeting point with Google Maps', 'Sign-up reply for parents', 'Cheerful music'] },
  fonts: ['Paytone One', 'Outfit:wght@400;500;600;700'],
  palette: { orange: '#FF8A2B', aqua: '#0F9FB0', sun: '#FFD23F', leaf: '#2E8B57', pink: '#E03A72' },
  look: { foot: 'wide', cover: 'full', cards: 'ticket', count: 'round', info: 'grid', head: 'center' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 420, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Good morning, camper', sayKick: 'Wake up at', prompt: 'Tap to unzip the tent', label: 'Invitation: summer camp',
    steps: [[60, 'zip'], [950, 'wide'], [1600, 'day']], nameAt: 1900, leaveAt: 5600 },
  music: { mood: 'cheerful' },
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
export default config;
