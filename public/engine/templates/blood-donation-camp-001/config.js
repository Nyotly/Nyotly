import { design } from '../../kit.js';
// Blood donation camp: the soft ball every donor holds in one hand. The guest squeezes it five times and a heart made of glass fills up (own.js). No needles, no drips, no cross emblem (the Red Cross emblem is protected by law).
// Artwork: lit pieces made by scripts/art/lit/khoon.py. Demo date: Sunday, 13 June 2027, the day before World Blood Donor Day (14 June every year).
// Donor rules: NBTC donor selection guidelines and e-RaktKosh (18 to 65 years, first-time donors up to 60, 45 kg, 12.5 g/dL, whole blood gap 90 days men, 120 days women).
export const config = design({
  id: 'blood-donation-camp-001', name: 'Gulmohar Heart', occasion: 'community', for: ['blood-donation-camp'], titleSuffix: 'Blood donation camp invitation',
  words: { name: 'Name of the camp or organiser', sub: 'Line below (e.g. voluntary blood donation camp)', date: 'Camp date', time: 'Camp opens at' },
  card: { opens: 'Squeeze the ball', style: 'Modern', palette: 'light',
    summary: 'A blood donation camp invitation: your guest squeezes the soft ball that every donor holds, slowly, five times, and a heart of glass fills up. Then a gulmohar lane lights its windows, one home at a time.',
    features: ['A soft ball to squeeze', 'A heart of glass that fills', 'A gulmohar lane with windows to light', 'A letter held by a plaster', 'Days in a single drop', 'The morning, step by step', 'Photos with a heartbeat', '“Can I donate?” cards to tick', 'A donor card with the guest’s name', 'A biscuit to dunk afterwards'] },
  fonts: ['Young Serif', 'Figtree:wght@400;500;600;700'],
  palette: { red: '#C01B2A', flame: '#F4583F', cream: '#FFF3DC', leaf: '#1F6B5B', white: '#FFFFFF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Make a fist', sayKick: 'You are invited to', prompt: 'Squeeze and let go', label: 'Invitation: blood donation camp' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The camp opens in', events: 'How the morning goes', venue: 'Where to come', info: 'Can I donate?', rsvp: 'Shall we expect you?', closing: 'Thank you for thinking of it' },
  demo: {
    cover: { partnerA: 'The Gulmohar Camp', subtitle: 'Voluntary blood donation camp', heading: 'On the eve of World Blood Donor Day', message: 'Somewhere in our city, a family is waiting for a person they have never met. This Sunday, that person could be you.', date: '2027-06-13', time: '09:00', city: 'Kothrud, Pune' },
    invite: { greeting: 'Dear neighbours and friends', hosts: 'Gulmohar Lane Residents’ Group (demo)', request: 'invite you to give blood, or simply to give a hand, at', message: 'The camp is run by the doctors and nurses of Arunima Blood Centre (demo). Please keep about an hour free. Donation is voluntary and unpaid.' },
    events: [['Registration', '09:00', '13:00', 'Bring a photo ID. Our volunteers will help you fill in the donor form.'], ['Health check & donation', '09:15', '13:30', 'A private talk with the doctor and a quick check come first. You can change your mind at any time.'], ['Rest & refreshments', '09:30', '14:00', 'Sit with us for a while. There is nimbu pani, fruit, poha and good company.']],
    venue: ['Gulmohar Lane Community Hall (demo)', 'Kothrud, Pune, Maharashtra', 'Ground floor, step-free entrance (demo)'],
    info: [['info', 'Age and weight', 'You are 18 to 65 years old (up to 60 for a first donation) and weigh at least 45 kg.'], ['essentials', 'Haemoglobin', 'At least 12.5 g/dL. The team tests it at the camp before you donate.'], ['clock', 'Since your last donation', 'At least 90 days for men and 120 days for women.'], ['food', 'On the day', 'Sleep well, eat a proper breakfast and drink water. Please do not come fasting.'], ['contact', 'The medical team decides', 'These are only the basic rules. Tell the doctor about any illness, medicine or recent tattoo. They decide on the day.']],
    rsvp: 'A reply helps the medical team plan the morning. If you cannot donate, come as a volunteer. We need those too.', deadline: '2027-06-10', closing: ['Thank you for thinking of it', 'Whether you donate, volunteer or bring a friend along, you are part of this morning.', 'Your neighbours on Gulmohar Lane']
  }
});
config.demo.gallery = { show: true, title: 'Who will meet you', items: [{ photo: 'asset:meera', caption: 'Meera, at the front desk' }, { photo: 'asset:arjun', caption: 'Arjun, donating for the ninth time' }] };
config.assets = {
  meera: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
  arjun: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
