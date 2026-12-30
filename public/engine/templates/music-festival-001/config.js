import { design } from '../../kit.js';
// Music festival in an orange orchard near Nagpur: one enormous orange. The guest pulls the peel down in a long curl; inside is a sun, and a stage with everybody on it (own.js). Bands and people are invented.
// Artwork: lit orange, players, tanpura and basket from scripts/art/lit. No fixed day; sample dates 10 to 12 December 2027.
export const config = design({
  id: 'music-festival-001', name: 'Orange Orchard', occasion: 'entertainment', for: ['music-festival'], titleSuffix: 'Music Festival invitation',
  words: { name: 'Festival name', sub: 'Line below (e.g. days, stages and place)', date: 'First day', time: 'Gates open at' },
  card: { opens: 'Peel the orange', style: 'Playful', palette: 'festive',
    summary: 'A music festival invitation: one enormous orange. Your guest pulls the peel down in one long curl, and inside there is a sun, and a stage with everybody already playing.',
    features: ['An orange to peel', 'A big wheel to turn', 'Your words on a fruit crate', 'Days on the giant orange', 'A brass band, a stage and a morning raga', 'Photos in the tent doors', 'A tractor to the orchard', 'Marmalade jars for your notes', 'The guest’s name at the top of the bill', 'Fruit to pick on the way home'] },
  fonts: ['Bagel Fat One', 'Hanken Grotesk:wght@400;500;600;700;800'],
  palette: { orange: '#FF7A1F', pink: '#FF4F8B', green: '#1F7A4D', plum: '#4A0D33', pith: '#FFF0D2' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T09:44:00Z',
  opening: { kicker: 'In one piece, please', sayKick: 'A festival of music', prompt: 'Pull the peel down', label: 'Invitation: music festival' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Gates open in', events: 'Who plays when', venue: 'Find the festival', info: 'Before you pack', rsvp: 'Are you coming?' },
  demo: {
    cover: { partnerA: 'Santra Fields', subtitle: 'Three days in an orange orchard', heading: 'A small music festival', message: 'Folk at breakfast, bands at sunset and brass after dark.', date: '2027-12-10', time: '15:00', city: 'Near Nagpur, Maharashtra' },
    invite: { greeting: 'Dear music people', hosts: 'The Wankhede family orchard and Loud Fruit Collective', request: 'open the farm gate for the third year of', message: 'Twenty-six acts, eight hundred guests and more oranges than anyone can eat. Come for a day or stay in a tent till Sunday.' },
    events: [['Friday: the first squeeze', '15:00', '22:00', 'Peel Stage: The Sitabuldi Brass Works. Tent Stage: Mitali Raut, folk songs from Vidarbha.'], ['Saturday: all three stages', '11:00', '22:00', 'Slice Stage from sunset: Neerja & the Night Bus, then Kaapi Republic.', 'Orange, or nearly orange', '2027-12-11'], ['Sunday: the slow one', '08:00', '16:00', 'Morning ragas under the trees, a pick-your-own hour and one last song together.', '', '2027-12-12']],
    venue: ['Wankhede Orchard', 'Katol Road, near Nagpur, Maharashtra', 'Turn left at the giant orange'],
    info: [['stay', 'Tents', 'Two-person tents with bedding. Book one in your reply.'], ['transport', 'Shuttle', 'Every hour to and from Nagpur Junction, 7 AM to 11 PM.'], ['weather', 'Cold nights', 'About 12°C after dark. Bring a jacket and a torch.'], ['food', 'Bring a bottle', 'Six free water points. No glass and no single-use plastic.']],
    rsvp: 'Tell us how many of you are coming and which days.', deadline: '2027-11-30', closing: ['See you under the trees', 'Leave some room in your bag. Everyone goes home with oranges.', 'The Santra Fields crew']
  }
});
config.demo.gallery = { show: true, title: 'Two of the tents', items: [{ photo: 'asset:mitali', caption: 'Mitali Raut, folk songs before breakfast' }, { photo: 'asset:kabir', caption: 'Kabir of Kaapi Republic, looking for his drumstick' }] };
config.assets = {
  mitali: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman in a floral top' },
  kabir: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man in a denim shirt' }
};
export default config;
