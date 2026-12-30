import { design } from '../../kit.js';
// Father's Day: his old scooter, which only starts for people who mean it. The guest kicks the lever down three times and the engine runs (own.js). Below it, his denim shirt pocket.
// Artwork: lit pieces made by scripts/art/lit/papa.py. Third Sunday of June: 20 June 2027.
export const config = design({
  id: 'fathers-day-001', name: 'Papa’s Shirt Pocket', occasion: 'seasonal', for: ['fathers-day'], titleSuffix: 'Father’s Day invitation',
  words: { name: 'Father’s name', sub: 'Line below the name', date: 'Date of the breakfast', time: 'Arrival time' },
  card: { opens: 'Kick-start the scooter', style: 'Playful', palette: 'light',
    summary: 'A Father’s Day invitation: Papa’s old scooter, which only starts for people who mean it. Your guest kicks the lever, it coughs twice, and on the third kick it runs. Then comes his shirt pocket.',
    features: ['A scooter to kick-start', 'His pocket, with a toffee in it', 'The Sunday paper as your letter', 'Days on a speedometer', 'Chai, parathas and a helmet', 'Photos from his wallet', 'A ride up the hill road', 'Tools on their nails for your notes', 'A number plate with the guest’s name', 'One last carrom shot'] },
  fonts: ['Zilla Slab:wght@500;600;700', 'Karla:wght@400;500;700'],
  palette: { sand: '#F6E7CF', denim: '#2B4F74', tan: '#C98548', stitch: '#F0A24A', brick: '#D8452F' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T06:08:00Z',
  opening: { kicker: 'It starts for some people', sayKick: 'This Father’s Day is for', prompt: 'Kick it down', label: 'Invitation: a Father’s Day breakfast' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Till Papa’s Sunday', events: 'The plan', venue: 'Where to park the scooter', info: 'He would remind you', rsvp: 'Are you riding with us?' },
  demo: {
    cover: { partnerA: 'Girish Rawat', subtitle: 'our Papa, on his day off', heading: 'Father’s Day breakfast for', message: 'He taught us to ride, to check the tyres twice and to be early. So please be early.', date: '2027-06-20', time: '08:30', city: 'Dehradun, Uttarakhand' },
    invite: { blessing: '', greeting: 'Dear family and old friends', hosts: 'Naina & Kartik Rawat (demo)', request: 'invite you to a Father’s Day breakfast for', message: 'Thirty years, one scooter and a shirt pocket that always had what we needed. Come and have chai with him before he starts fixing something.' },
    events: [['Chai on the porch', '08:30', '09:15', 'Ginger chai and the morning paper, read aloud with comments.'], ['A big breakfast', '09:15', '10:30', 'Aloo parathas, white butter, aloo ke gutke and hot jalebi.', 'His kind of dressy: a clean shirt'], ['A short scooter ride', '10:30', '11:30', 'A slow loop through the sal trees and back. Helmets for everyone.']],
    venue: ['Rawat home (demo)', 'Rajpur Road, Dehradun, Uttarakhand', 'Blue door, opposite the bakery (demo)'],
    info: [['essentials', 'Wear a helmet', 'Two wheels or not, he will ask to see it.'], ['weather', 'Rain is likely', 'If it pours we skip the ride and play carrom.'], ['gift', 'No new shirts', 'He has eleven. Bring an old photo instead.'], ['food', 'Food', 'Everything is vegetarian. Tell us about allergies.']],
    rsvp: 'Tell us how many parathas to roll.', deadline: '2027-06-16', closing: ['Be on time. He will be', 'Come for the chai and stay for the same three jokes.', 'Naina & Kartik']
  }
});
config.demo.gallery = { show: true, title: 'From his wallet', items: [{ photo: 'asset:naina', caption: 'Naina, who inherited the scooter key' }, { photo: 'asset:kartik', caption: 'Kartik, who inherited the jokes' }] };
config.assets = {
  naina: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  kartik: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
