import { design } from '../../kit.js';
// Family dinner: a brass pot of curd, a wooden churner and a rope. The guest pulls the rope to one side and then the other until the butter comes up (own.js). The dishes are Mysuru home cooking.
// Artwork: lit pieces made by scripts/art/lit/ajji.py. Demo date: Saturday 12 June 2027.
export const config = design({
  id: 'family-dinner-001', name: 'Oota at Eight', occasion: 'parties', for: ['family-dinner'], titleSuffix: 'Family dinner invitation', single: true,
  words: { name: 'Dinner name or family name', sub: 'Line below the name', date: 'Dinner date', time: 'Dinner time' },
  card: { opens: 'Churn the butter', style: 'Traditional', palette: 'festive',
    summary: 'A family dinner invitation: a brass pot of curd, a wooden churner and a rope. Your guest pulls the rope to one side and then the other, until the butter comes up and dinner can begin.',
    features: ['Butter to churn with a rope', 'Ghee, as much as she decides', 'A stained page from her recipe book', 'Days round a grinding stone', 'Snacks, the brass plate and sweets', 'Photos under steel plates', 'A cat that follows the smell', 'Steel boxes for your notes', 'A plate with the guest’s name in dots', 'Dinner kept covered for the late ones'] },
  fonts: ['Caprasimo', 'Anek Kannada:wght@400;500;600;700'],
  palette: { oxide: '#8A2519', brass: '#F3C65B', leaf: '#2F7D34', rice: '#FFFBEF', ink: '#34130D' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T05:59:00Z',
  opening: { kicker: 'First, the butter', sayKick: 'You are wanted at', prompt: 'Pull the rope', label: 'Invitation: a family dinner' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The rice goes on in', events: 'What comes when', venue: 'Our kitchen', info: 'Before we cook', rsvp: 'How many plates?' },
  demo: {
    cover: { partnerA: 'Dinner at Ajji’s', subtitle: 'all of us, one Saturday night', heading: 'ಊಟಕ್ಕೆ ಬನ್ನಿ · Come and eat', message: 'Ajji is making her huli. Nobody gets away with one helping.', date: '2027-06-12', time: '19:30', city: 'Jayalakshmipuram, Mysuru' },
    invite: { blessing: 'ಊಟಕ್ಕೆ ಬನ್ನಿ', greeting: 'Dear all of you', hosts: 'Ajji, Suma & Raghavendra Bhat (demo)', request: 'want everyone at the same table for', message: 'It has been four months since we all ate together. Come early, sit on the floor or at the table, and let us serve you twice.' },
    events: [['Something hot first', '19:30', '20:00', 'Maddur vade, coconut chutney and lemon sherbet in the verandah.', 'Come in home clothes'], ['Oota on the brass plates', '20:00', '21:30', 'Kosambari, palya, huli, majjige huli, hot rice and as much ghee as Ajji decides.'], ['Holige, then stories', '21:30', '22:30', 'Holige with warm milk, filter coffee, and the old photo albums.']],
    venue: ['Bhat home, Ajji’s kitchen (demo)', 'Jayalakshmipuram, Mysuru, Karnataka', 'Green gate, brass bell. Ring it twice (demo)'],
    blessingLang: 'kn',
    info: [['food', 'All vegetarian', 'Tell us if you want no onion or garlic, or if someone cannot eat nuts.'], ['kids', 'Little ones', 'Curd rice will be ready by half past seven.'], ['accessible', 'Sitting', 'Mats on the floor, and chairs for every knee that asks.'], ['gift', 'Please bring', 'Only empty steel boxes. There will be extra.']],
    rsvp: 'Count the children too. Ajji cooks by the number.', deadline: '2027-06-09', closing: ['Come hungry', 'If you are late we will keep your plate covered.', 'Ajji, Suma & Raghavendra']
  }
});
config.demo.gallery = { show: true, title: 'Under the plates', items: [{ photo: 'asset:suma', caption: 'Suma, second in command' }, { photo: 'asset:raghavendra', caption: 'Raghavendra, official taster' }] };
config.assets = {
  suma: { src: '/assets/nyotly-birthday/04-adults/woman-maroon-saree-b.webp', alt: 'A sample photograph of a woman in a saree' },
  raghavendra: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
