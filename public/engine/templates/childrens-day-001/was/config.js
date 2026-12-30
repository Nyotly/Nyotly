// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Children's Day: a crayon playground. The guest drags a paper plane; it flies two loops over the school, leaves a dotted trail,
// and four more planes rise from behind a fence of crayons. Red roses are a quiet nod to Pandit Nehru, who wore one.
// Art and flight path: scripts/art/d_childrens_day.py. Children's Day (Bal Diwas): 14 November, his birthday. In 2027 it is a Sunday.
export const config = design({
  id: 'childrens-day-001', name: 'Paper Planes', occasion: 'education', for: ['childrens-day'], titleSuffix: 'Children’s Day invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. Children’s Day fair)', date: 'Children’s Day date', time: 'Gates open at' },
  card: { opens: 'Throw the paper plane', style: 'Playful', palette: 'light',
    summary: 'A Children’s Day invitation: guests throw a paper plane, it draws loops over a crayon playground, and more planes follow it into the sky.',
    features: ['Throw-a-plane opening', 'Original crayon artwork', 'Programme with timings', 'What to bring and wear', 'Countdown to the day', 'Map and directions', 'Family RSVP'] },
  fonts: ['Sniglet:wght@400;800', 'Mulish:wght@400;600;700;800'],
  palette: { sky: '#D9F1FE', blue: '#1660A0', red: '#E8432E', sun: '#FFD21F', grass: '#49AE4B', ink: '#23355E' }, coverWide: 'wide.svg',
  look: { foot: 'wide', cover: 'full', cards: 'plain', count: 'big', info: 'grid' },
  live: true, acts: { leave: [200, 470, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 150, dir: 1 }, kicker: 'No lessons today', sayKick: 'Come and play at', prompt: 'Drag the plane to throw it', label: 'Invitation: Children’s Day at school',
    steps: [[1500, 'more']], nameAt: 2300, leaveAt: 5800 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Sleeps to go', events: 'The plan for the day', venue: 'Where the fun is', info: 'Before you come', rsvp: 'Who is coming to play?' },
  demo: {
    cover: { partnerA: 'Neem Tree School', subtitle: 'Children’s Day fair', heading: 'Bal Diwas · Nursery to Class 5', message: 'One morning with no bells and no homework. The teachers perform, the children clap.', date: '2027-11-14', time: '09:30', city: 'Jaipur, Rajasthan' },
    invite: { greeting: 'Dear parents and grandparents', hosts: 'The teachers of Neem Tree School (demo)', request: 'invite you and your child to the Children’s Day fair at', message: 'Children’s Day falls on a Sunday this year, so the whole family can come. We keep it on 14 November, the birthday of Jawaharlal Nehru, whom children called Chacha Nehru.' },
    events: [['The teachers’ show', '09:30', '10:15', 'A short play, two songs and a dance the staff have practised in secret.'], ['Games on the big field', '10:15', '12:00', 'Paper plane contest, lemon and spoon, sack race and a drawing corner.', 'Sports shoes and a cap'], ['Lunch under the neem', '12:00', '13:00', 'Pav bhaji, idli, fruit and kulfi. Every child takes home a box of crayons.']],
    venue: ['Neem Tree School (demo)', 'Malviya Nagar, Jaipur, Rajasthan', 'Green gate beside the park (demo)'],
    info: [['dress', 'Wear', 'Coloured clothes. No uniform today.'], ['gift', 'Bring', 'A water bottle and one old newspaper for planes.'], ['food', 'Food', 'All vegetarian. Tell us about any allergy.'], ['kids', 'Pick-up', 'Children leave only with a parent or guardian.']],
    rsvp: 'Tell us how many of you are coming, so there is enough kulfi.', deadline: '2027-11-10', closing: ['See you on the swings', 'Practise your best paper plane. The longest flight wins a prize.', 'Everyone at Neem Tree School']
  }
});
export default config;
