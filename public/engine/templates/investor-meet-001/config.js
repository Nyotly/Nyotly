import { design } from '../../kit.js';
// Investor meet: a water company opens a valve. The guest turns the hand wheel, brown water in the sight glass runs clear, the light comes up through it and the name appears (own.js).
// It shows no money, no returns and no scale. The company and its people are invented. Artwork: lit wheel, hard hat, microphone and telescope made by scripts/art/lit/kala.py. Demo date: Thursday, 16 September 2027.
export const config = design({
  id: 'investor-meet-001', name: 'The Long View', occasion: 'corporate', for: ['investor-meet'], titleSuffix: 'Investor Meet invitation',
  words: { name: 'Event or company name', sub: 'Line below (e.g. company and occasion)', date: 'Date of the meet', time: 'Starts at' },
  card: { opens: 'Turn the valve open', style: 'Luxury', palette: 'light',
    summary: 'An investor meet invitation: a red hand wheel and a round window full of brown water. Your guest turns the wheel, the water runs clear, rises through the page and brings up the name.',
    features: ['A valve that clears the water', 'Three tanks, murky to clear', 'A bolted acrylic sheet for your words', 'Days on a water meter', 'Hard hat, water columns, microphone, telescope', 'Photos in portholes', 'A water tanker to the door', 'Drops for your notes', 'A pressure gauge with the guest’s name', 'A telescope and a clearing sky'] },
  fonts: ['Familjen Grotesk:wght@500;600;700', 'Figtree:wght@400;600;700'],
  palette: { midnight: '#070F24', blue: '#17325C', mint: '#7CF0C8', mist: '#C3D2EA', pale: '#E4FFF5' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T07:47:00Z',
  opening: { kicker: 'It runs brown at first', sayKick: 'You are invited to', prompt: 'Turn the wheel, clockwise', label: 'Invitation: Investor Meet' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until we meet', events: 'The evening', venue: 'Where we meet', info: 'Before you come', rsvp: 'Reserve your seat', closing: 'Bring your hardest question' },
  demo: {
    cover: { partnerA: 'The Long View', subtitle: 'Investor Meet, Dhruvani Water (demo)', heading: 'By invitation', message: 'An evening with the founders: what we built, what went wrong, and what we plan next.', date: '2027-09-16', time: '17:00', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'Dear investors and friends', hosts: 'Savita Hegde and Imran Qureshi, founders (demo)', request: 'invite you to an evening called', message: 'We clean and reuse water for small factories. Come and see the working plant, read the year with us and ask anything.' },
    events: [['See the plant', '17:00', '17:45', 'A short walk with the engineers through the working unit behind the hall.'], ['The year, plainly told', '18:00', '19:00', 'The founders present the business, the delays and the plan.'], ['Your questions', '19:00', '19:45', 'An open floor with the full leadership team.'], ['Dinner under the sky', '20:00', '21:30', 'On the covered terrace. If the clouds part, two telescopes and an astronomer are ready.']],
    venue: ['Terrace Hall, Dhruvani Campus (demo)', 'Whitefield, Bengaluru, Karnataka', 'Visitor entrance, Gate 3 (demo)'],
    info: [['info', 'Please note', 'This page is only an invitation. It is not an offer or investment advice, and it promises no returns.'], ['essentials', 'Entry', 'Bring a photo ID. Your badge is at the front desk.'], ['camera', 'Recording', 'Please do not record the presentation.'], ['dress', 'Shoes', 'Flat, closed shoes for the plant walk.']],
    rsvp: 'Seats are limited. Tell us your name and if a colleague is coming with you.', deadline: '2027-09-09', closing: ['Bring your hardest question', 'We would rather hear it over dinner than guess it later.', 'Savita, Imran and the team']
  }
});
config.demo.gallery = { show: true, title: 'Who you will meet', items: [{ photo: 'asset:savita', caption: 'Savita Hegde, who drew the first filter' }, { photo: 'asset:imran', caption: 'Imran Qureshi, who answers the hard ones' }] };
config.assets = {
  savita: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman smiling' },
  imran: { src: '/assets/nyotly-birthday/04-adults/man-navy-suit-a.webp', alt: 'A sample photograph of a man in a suit' }
};
export default config;
