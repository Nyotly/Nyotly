import { design } from '../../kit.js';
// Training workshop: one badly tangled ball of string. The guest pulls the end, hand over hand, until only a straight line is left (own.js). Company, trainers and venue are invented. Artwork: lit
// pieces made by scripts/art/lit/shop.py. Demo date: Saturday 8 May 2027.
export const config = design({
  id: 'workshop-001', name: 'Whiteboard', occasion: 'corporate', for: ['workshop'], titleSuffix: 'Training workshop invitation',
  words: { name: 'Workshop or company name', sub: 'What people will learn', date: 'Workshop date', time: 'Start time' },
  card: { opens: 'Untangle the string', style: 'Modern', palette: 'light',
    summary: 'A training workshop invitation: one badly tangled ball of string. Your guest pulls the end, hand over hand, until there is nothing left but a straight, simple line.',
    features: ['A tangle to pull straight', 'A basket for first drafts', 'Letter in a spiral pad', 'Days in pencil, with a rubber', 'A marker for every part of the plan', 'Photos that start as sketches', 'A pencil that draws the way', 'Ideas that light up your notes', 'A pencil with the guest’s name', 'A board to wipe clean'] },
  fonts: ['Bricolage Grotesque:wght@500;700;800', 'Atkinson Hyperlegible:wght@400;700'],
  palette: { board: '#FFFFFF', green: '#0C7A4C', mint: '#C7EBD5', note: '#FBE58A', graphite: '#2A3134' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T05:23:00Z',
  opening: { kicker: 'This looks complicated', sayKick: 'Save your seat for', prompt: 'Pull the string out', label: 'Invitation: training workshop' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Markers out in', events: 'Plan for the day', venue: 'Where we meet', info: 'Before you come', rsvp: 'Book your seat', closing: 'Bring a real problem' },
  demo: {
    cover: { partnerA: 'Clear by Design', subtitle: 'A one-day workshop on explaining ideas simply', heading: 'Training workshop', message: 'Bring one idea you find hard to explain. Leave with a drawing that does it for you.', date: '2027-05-08', time: '09:30', city: 'Pune, Maharashtra' },
    invite: { greeting: 'Hello team leads', hosts: 'Tarang Learning Studio (demo)', request: 'invites you to a small, practical workshop', message: 'There are twenty-four seats and very few slides. You will work in groups of four, on paper and at the board. No drawing skill is needed.' },
    events: [['Ask: find the real question', '09:30', '11:00', 'Mrunal Kelkar helps each group turn a long brief into one clear question.'], ['Sketch: draw three versions', '11:20', '13:00', 'Quick drawings on paper. The first one is allowed to be bad.'], ['Test: explain it to a stranger', '14:00', '15:45', 'Joel D’Mello leads. Another group reads your drawing back to you.'], ['Your plan for Monday', '16:00', '16:45', 'Write down one change for your own team, then tea.']],
    venue: ['Tarang Studio, Floor 2 (demo)', 'Baner Road, Baner, Pune, Maharashtra', 'Above the stationery shop (demo)'],
    info: [['essentials', 'Bring', 'One real brief from work. We supply paper and markers.'], ['dress', 'Wear', 'Something comfortable. We stand up a lot.'], ['food', 'Lunch & tea', 'Vegetarian lunch. Tell us about any allergy.'], ['accessible', 'Access', 'There is a lift, and seats for those who need them.']],
    rsvp: 'Please tell us your name and how many seats you need.', deadline: '2027-04-30', closing: ['Bring a real problem', 'We will email the photographs of every board to you on Monday.', 'Mrunal, Joel and the Tarang team']
  }
});
config.demo.gallery = { show: true, title: 'First sketch, final version', items: [{ photo: 'asset:mrunal', caption: 'Mrunal, who asks why five times' }, { photo: 'asset:joel', caption: 'Joel, who draws the bad version first' }] };
config.assets = {
  mrunal: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  joel: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man in a denim shirt' }
};
export default config;
