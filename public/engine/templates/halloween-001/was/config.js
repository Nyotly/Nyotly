// The look this design had until 2026-12-30T11:38:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Halloween: a pumpkin with a grin chalked on it. The guest carves along the line, the face lights up and somebody is home in the old bungalow (own.js). The hosts and the house are invented; everything is funny-scary, never nasty.
// Artwork: lit pumpkin, bottles, broom and cake made by scripts/art/lit/kartik.py. Demo date: Sunday, 31 October 2027.
export const config = design({
  id: 'halloween-001', name: 'Boo Bungalow', occasion: 'parties', for: ['halloween'], titleSuffix: 'Halloween party invitation',
  words: { name: 'Party name', sub: 'Line below (e.g. who is hosting)', date: 'Halloween date', time: 'Party starts at' },
  card: { opens: 'Carve the pumpkin’s grin', style: 'Playful', palette: 'dark',
    summary: 'A Halloween party invitation: a pumpkin with a smile chalked on it. Your guest carves along the line, the face lights up, the bats leave and somebody is home in the old bungalow.',
    features: ['A grin your guest carves', 'Pumpkins on the steps and a shy ghost', 'A letter let down by a spider', 'Nights left, on a full moon', 'Sweets, a corridor of eyes and a green cake', 'Crooked portraits with a visitor behind', 'A broom that knows the lane', 'Bottles for your notes', 'A sweet bag with the guest’s name', 'Two eyes in the dark'] },
  fonts: ['Spicy Rice', 'Quicksand:wght@500;600;700'],
  palette: { midnight: '#1D0F36', violet: '#7450A8', pumpkin: '#FF9A3D', moon: '#FFE6B8', leaf: '#8FA84A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T08:11:00Z',
  opening: { kicker: 'It has no smile yet', sayKick: 'Come if you dare to', prompt: 'Carve along the smile', label: 'Invitation: Halloween party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Nights left to hide', events: 'What happens after dark', venue: 'Find the house', info: 'Survival notes', rsvp: 'Brave enough?', closing: 'Sleep well until then' },
  demo: {
    cover: { partnerA: 'Boo Bungalow', subtitle: 'a Halloween party for all ages', heading: 'Someone left the gate open', message: 'Pumpkins on the steps, sweets in the bowl and one ghost who is more scared of you.', date: '2027-10-31', time: '17:30', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'Dear witches, wizards and small monsters', hosts: 'Tanvi & Joel Mascarenhas', request: 'dare you to visit us at', message: 'It is the Sunday after Diwali, so bring your leftover sweets and your best scary face. Everything here is funny-scary, never nasty.' },
    events: [['Trick or treat', '17:30', '18:30', 'Eight doors in the lane are playing. Look for the orange lantern and knock twice.', 'Any costume you like'], ['Carve a pumpkin', '18:30', '19:30', 'We have the pumpkins and the spoons. Grown-ups hold the knives.'], ['The brave walk', '19:30', '20:00', 'A dark corridor, some cold spaghetti and a lot of giggling. You may turn back at any time.'], ['Monster supper', '20:00', '21:30', 'Mummy rolls, pumpkin soup and a very green cake.']],
    venue: ['The Mascarenhas house', 'Cooke Town, Bengaluru, Karnataka', 'The gate with two pumpkins'],
    info: [['dress', 'Costumes', 'Home-made is best. Please keep masks off on the stairs.'], ['kids', 'Little ones', 'The front room stays bright and quiet for under-fives.'], ['diet', 'Sweets', 'All treats are egg-free. Nuts are in a separate, marked bowl.'], ['essentials', 'Bring', 'A bag for sweets and a small torch.']],
    rsvp: 'Tell us how many of you are coming, and what you will be.', deadline: '2027-10-26', closing: ['Sleep well until then', 'If you hear a tap at the window, it is only the ghost asking what time you will come.', 'Tanvi, Joel & the ghost']
  }
});
config.demo.gallery = { show: true, title: 'The hosts, on a good day', items: [{ photo: 'asset:tanvi', caption: 'Tanvi, who heard nothing' }, { photo: 'asset:joel', caption: 'Joel, who also heard nothing' }] };
config.assets = {
  tanvi: { src: '/assets/nyotly-birthday/04-adults/woman-pink-offshoulder-b.webp', alt: 'A sample photograph of a woman smiling' },
  joel: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
