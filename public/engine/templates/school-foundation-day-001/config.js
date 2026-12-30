import { design } from '../../kit.js';
// School foundation day: an old album with one photograph lying loose. The guest puts it back between its corners and the colour comes in (own.js). School and people are invented; children are drawn.
// Artwork: lit school, bell, bench and shields made by scripts/art/lit/ghanti.py, with the owner's painted camera, globe and lunch. Demo date: Saturday, 14 August 2027.
export const config = design({
  id: 'school-foundation-day-001', name: 'The First Bell', occasion: 'education', for: ['school-foundation-day'], titleSuffix: 'School foundation day invitation',
  words: { name: 'School name', sub: 'Line below (e.g. 65th Foundation Day)', date: 'Foundation day', time: 'First bell' },
  card: { opens: 'Put the old photo back', style: 'Traditional', palette: 'light',
    summary: 'A school foundation day invitation: an old album with one photograph lying loose. Your guest puts it back between its corners, the brown fades and the school comes back in colour.',
    features: ['A photograph to put back', 'The school then and now', 'An invitation on a slate', 'Days on number plates', 'Bell, camera, globe and lunch', 'Class photos that find their colour', 'A van up the hill', 'House shields for your notes', 'The old bench with the guest’s name', 'The first bell to ring'] },
  fonts: ['Zilla Slab:wght@500;600;700', 'Karla:wght@400;500;600;700;800'],
  palette: { brick: '#A23E28', green: '#2F7A4F', sky: '#7CC5E6', sepia: '#D9C4A0', leaf: '#F1F8EE' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T06:58:00Z',
  opening: { kicker: 'This one fell out', sayKick: 'Come back to', prompt: 'Put the photo back in place', label: 'Invitation: school foundation day' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The first bell rings in', events: 'The day, bell by bell', venue: 'The same gate', info: 'Good to know', rsvp: 'Will you come back for a day?' },
  demo: {
    cover: { partnerA: 'Sheesham Hill School', subtitle: '65th Foundation Day', heading: 'Since 14 August 1962', message: 'Five rooms, two teachers and one bell. The bell is still here, and so are you.', date: '2027-08-14', time: '09:00', city: 'Dehradun, Uttarakhand' },
    invite: { greeting: 'Dear parents, students and old students', hosts: 'Kamla Negi, Principal, and the school council (demo)', request: 'invite you to our sixty-fifth foundation day', message: 'The youngest child in school and the oldest student present will ring the first bell together.' },
    events: [['First bell & assembly', '09:00', '09:45', 'The bell, the old school song and a garland for the foundation stone.'], ['Then and now walk', '10:00', '11:00', 'Class 9 takes you through the building with photographs from 1962 onwards.'], ['One period with old students', '11:15', '12:00', 'A nurse, a farmer, a pilot and a judge each teach one class.'], ['Lunch in the long hall', '12:30', '14:00', 'Rajma, rice, kheer, and a place next to someone from your batch.']],
    venue: ['Sheesham Hill School (demo)', 'Rajpur Road, Dehradun, Uttarakhand', 'Old brick gate, opposite the post office (demo)'],
    info: [['camera', 'Old photographs', 'Bring them. We scan them at the library desk while you wait.'], ['weather', 'If it rains', 'August is wet here. Everything can move into the long hall.'], ['parking', 'Parking', 'On the lower field. A school van brings you up the hill.'], ['contact', 'Old students', 'Write your batch year with your reply, for your name badge.']],
    rsvp: 'Tell us who is coming, and your batch year if you studied here.', deadline: '2027-08-05', closing: ['Your bench is still there', 'It has been painted green again, but we did not sand away the initials.', 'Sheesham Hill School']
  }
});
config.demo.gallery = { show: true, title: 'Class photographs', items: [{ photo: 'asset:devika', caption: 'Devika, batch of 1998, still first to arrive' }, { photo: 'asset:arjun', caption: 'Arjun, batch of 2006, window seat' }] };
config.assets = {
  devika: { src: '/assets/nyotly-birthday/04-adults/woman-gold-lace-b.webp', alt: 'A sample photograph of a woman smiling' },
  arjun: { src: '/assets/nyotly-birthday/04-adults/man-navy-waistcoat-d.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
