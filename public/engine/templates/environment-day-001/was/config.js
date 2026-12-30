// The look this design had until 2026-12-30T05:38:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Environment Day: the ground cut open like a science drawing, in recycled cut paper. Press and hold to rain on a seed; roots go
// down, a sprout comes up, and it becomes a tree with birds. Art: scripts/art/d_environment_day.py.
// Demo date: Saturday 5 June 2027, World Environment Day (5 June every year, United Nations, first marked in 1973).
export const config = design({
  id: 'environment-day-001', name: 'One Seed, One Shower', occasion: 'education', for: ['environment-day'], titleSuffix: 'Environment Day invitation',
  words: { name: 'Event or school name', sub: 'School name or class', date: 'Environment Day date', time: 'Start time' },
  card: { opens: 'Hold to rain on a seed', style: 'Modern', palette: 'light',
    summary: 'An Environment Day invitation: guests press and hold to rain on a seed, roots reach down, and it grows into a tree full of birds.',
    features: ['Hold-to-water opening', 'Original cut-paper earth and tree', 'Planting plan with timings', 'Plastic-free notes', 'Countdown', 'School location with Google Maps', 'RSVP that counts saplings'] },
  fonts: ['Caprasimo', 'Figtree:wght@400;600;700'],
  palette: { sky: '#BFE3E6', leaf: '#5FA94E', soil: '#7A4A28', clay: '#C98B55', bird: '#D8452F' },
  look: { foot: 'wide', cover: 'full', cards: 'path', count: 'strip', info: 'chips' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 360, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 2600, kicker: 'There is a seed under here', sayKick: 'Come and plant with us on', prompt: 'Hold to water the seed', label: 'Invitation: Environment Day',
    steps: [[80, 'tree'], [900, 'birds']], nameAt: 1700 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Until we start digging', events: 'From seed to shade', venue: 'Where we plant', info: 'Come prepared', rsvp: 'How many saplings?' },
  demo: {
    cover: { partnerA: 'Environment Day', subtitle: 'Jamun Lane School (demo)', heading: '5 June, World Environment Day', message: 'Forty saplings, one bare fence and a lot of mud.', date: '2027-06-05', time: '08:30', city: 'Bengaluru, Karnataka' },
    invite: { blessing: '', greeting: 'Dear parents and neighbours', hosts: 'Vikram Hegde and the Eco Club (demo)', request: 'invite you to plant a tree with your child on', message: 'We have chosen honge, neem and jamun, because they belong here and the birds know them. Each tree gets a family who will water it.' },
    events: [['Soil first', '08:30', '09:00', 'The Eco Club shows the earth layers, the compost pit and the worms who run it.', 'Old clothes'], ['Planting', '09:00', '10:15', 'One pit and one sapling for each family. The gardeners will help.'], ['Name your tree', '10:15', '10:45', 'Children paint a name on a stone and place it at the root.'], ['Breakfast in the shade', '10:45', '11:30', 'First we all wash our hands. Then idli and chutney on areca plates, under the old rain tree.']],
    venue: ['Jamun Lane School (demo)', 'Jayanagar, Bengaluru, Karnataka', 'East fence, behind the playground'],
    info: [['essentials', 'Your own bottle', 'We have water to refill, and no plastic cups.'], ['transport', 'Come together', 'Walk, cycle, take the metro or share a car.'], ['weather', 'If it rains', 'We plant in light rain and wait indoors if there is thunder.'], ['gift', 'Take one home', 'A paper packet of seeds for your balcony.']],
    rsvp: 'One sapling for each family. Tell us how many are coming, so we can dig enough pits.', deadline: '2027-05-31', closing: ['Come and get muddy', 'Then come back in July and see how much it has grown.', 'The Eco Club']
  }
});
export default config;
