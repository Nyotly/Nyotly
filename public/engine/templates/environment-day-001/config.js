import { design } from '../../kit.js';
// Environment Day: a leaf by the main road, brown with dust. The guest wipes it clean with a finger, and it is green underneath (own.js). Artwork: lit pieces made by scripts/art/lit/beej.py.
// Demo date: Saturday 5 June 2027, World Environment Day (5 June every year, United Nations, first marked in 1973).
export const config = design({
  id: 'environment-day-001', name: 'One Seed, One Shower', occasion: 'education', for: ['environment-day'], titleSuffix: 'Environment Day invitation',
  words: { name: 'Event or school name', sub: 'School name or class', date: 'Environment Day date', time: 'Start time' },
  card: { opens: 'Wipe the leaf clean', style: 'Modern', palette: 'light',
    summary: 'An Environment Day invitation: a leaf by the main road, brown with dust. Your guest wipes it clean with a finger, and it is green underneath.',
    features: ['A dusty leaf to wipe clean', 'A sapling to water until the birds come', 'Letter on seed paper that sprouts', 'A caterpillar that eats the days', 'Soil jar, trowel and painted stone', 'Photos a butterfly sits on', 'A snail that shows the way', 'Seed packets that open your notes', 'A name board for the guest’s own tree', 'A sparrow at home'] },
  fonts: ['Caprasimo', 'Figtree:wght@400;600;700'],
  palette: { sky: '#BFE3E6', leaf: '#5FA94E', soil: '#7A4A28', clay: '#C98B55', bird: '#D8452F' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'It has not rained for a while', sayKick: 'Come and plant with us on', prompt: 'Wipe the leaf clean', label: 'Invitation: Environment Day' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'Good company', items: [{ photo: 'asset:vikram', caption: 'Vikram sir, who talks to the worms' }, { photo: 'asset:nandita', caption: 'Nandita, who names every sapling' }] };
config.assets = {
  vikram: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man smiling' },
  nandita: { src: '/assets/nyotly-birthday/04-adults/woman-pink-offshoulder-b.webp', alt: 'A sample photograph of a woman smiling' }
};
export default config;
