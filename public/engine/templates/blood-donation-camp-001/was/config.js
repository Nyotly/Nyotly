// The look this design had until 2026-12-30T06:08:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Blood donation camp: a gulmohar tree with a drop-shaped crown. While the guest holds, it flowers from the bottom up; then a heart of
// cream petals opens and the windows of the town light. No needles, no drips, no cross emblem (the Red Cross emblem is protected by law).
// Art: scripts/art/d_blood_donation_camp.py. Demo date: Sunday, 13 June 2027, the day before World Blood Donor Day (14 June every year).
// Donor rules: NBTC donor selection guidelines and e-RaktKosh (18 to 65 years, first-time donors up to 60, 45 kg, 12.5 g/dL, whole blood gap 90 days men, 120 days women).
export const config = design({
  id: 'blood-donation-camp-001', name: 'Gulmohar Heart', occasion: 'community', for: ['blood-donation-camp'], titleSuffix: 'Blood donation camp invitation',
  words: { name: 'Name of the camp or organiser', sub: 'Line below (e.g. voluntary blood donation camp)', date: 'Camp date', time: 'Camp opens at' },
  card: { opens: 'Hold until it blooms', style: 'Modern', palette: 'light',
    summary: 'A blood donation camp invitation: guests press and hold a drop-shaped gulmohar tree until it flowers. A heart of petals opens and the town’s windows light up.',
    features: ['Hold-to-bloom opening', 'Original gulmohar artwork', 'Camp timings, step by step', 'Clear donor checklist', 'Countdown to the camp', 'Venue with Google Maps', 'Donor and volunteer RSVP', 'Gentle music'] },
  fonts: ['Young Serif', 'Figtree:wght@400;500;600;700'],
  palette: { red: '#C01B2A', flame: '#F4583F', cream: '#FFF3DC', leaf: '#1F6B5B', white: '#FFFFFF' },
  look: { foot: 'scene', cover: 'split', cards: 'tag', count: 'line', info: 'list', head: 'left', side: 'right' },
  live: true, acts: { leave: [200, 420, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 2600, kicker: 'It begins with one person', sayKick: 'You are invited to', prompt: 'Hold until the tree blooms', label: 'Invitation: blood donation camp',
    steps: [[150, 'beat'], [900, 'homes'], [1300, 'drift']], nameAt: 1700, leaveAt: 5200, bits: { n: 16, cls: 'gh-petals' } },
  music: { mood: 'elegant' },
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
export default config;
