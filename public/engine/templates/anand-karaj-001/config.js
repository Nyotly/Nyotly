import { design } from '../../kit.js';
// Anand Karaj: a walk through mustard fields at dawn to a white gurdwara (own.js; art: scripts/art/sarson3d). Guests part the stalks, open the
// fields of the morning, walk four round paths clockwise while each laav is explained, and sow a flower with their reply. No Guru, no saroop and
// no sacred text is pictured or touched, and there are no people in the art. The Nishan Sahib is basanti, as the Akal Takht asks. Demo date:
// Sunday 28 November 2027 (two weeks after Guru Nanak Gurpurab, 14 November 2027). The ceremony is in the morning, in a gurdwara.
export const config = design({
  id: 'anand-karaj-001', name: 'Four Laavan', occasion: 'wedding', wedding: true, price: 999, for: ['anand-karaj'], titleSuffix: 'Anand Karaj invitation',
  card: { opens: 'Part the mustard and walk in', style: 'Luxury', palette: 'pastel',
    summary: 'An Anand Karaj invitation in the mustard fields of Punjab: guests part the flowers, a white gurdwara stands in the dawn, and four round paths are walked, one for each laav.',
    features: ['Part the mustard opening', 'Four laavan explained, path by path', 'Every part of the morning as a field to open', 'A Persian wheel that counts the days', 'Your story on one growing stalk', 'Both families as sparrows on a wire', 'Photographs behind the flowers', 'A fingerpost with real directions', 'Turban colours and gurdwara notes', 'A flower grows for every guest who says yes'] },
  fonts: ['Yeseva One', 'Mukta Mahee:wght@500;600;700', 'Noto Serif Gurmukhi:wght@500;600'],
  palette: { blush: '#FDF4EE', royal: '#1F3C88', saffron: '#F29A3C', rose: '#F9C9B4', ink: '#142A63' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T01:08:00Z', blessingLang: 'pa',
  live: true,
  opening: { type: 'own', kickerHi: 'ੴ ਸਤਿਗੁਰ ਪ੍ਰਸਾਦਿ ॥', kicker: 'The way is through the mustard', prompt: 'Part the flowers', label: 'Invitation: an Anand Karaj' },
  music: { mood: 'devotional', optIn: true },
  order: ['cover', 'invite', 'events', 'couple', 'countdown', 'story', 'family', 'gallery', 'venue', 'stay', 'info', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Until the first laav', events: 'The morning', family: 'Our families', venue: 'The Gurdwara', info: 'At the Gurdwara', rsvp: 'Will you sit with us?', closing: 'With folded hands' },
  demo: {
    cover: { partnerA: 'Harleen Kaur', partnerB: 'Gurveer Singh', heading: 'The Anand Karaj of', message: '', date: '2027-11-28', time: '10:00', city: 'Patiala, Punjab' },
    invite: { blessing: 'ੴ ਸਤਿਗੁਰ ਪ੍ਰਸਾਦਿ ॥', greeting: 'Waheguru Ji Ka Khalsa, Waheguru Ji Ki Fateh', hosts: 'Sdn. Manjit Kaur & S. Balwinder Singh Sandhu', request: 'With Waheguru’s grace, we request your presence at the Anand Karaj of our daughter', message: 'Please come and sit in the sangat, listen to the four laavan with us and give the couple your blessings.', connector: '&' },
    events: [['Milni & tea', '08:30', '09:45', 'The two families meet at the gate with ardas and garlands. Tea and breakfast follow.', 'Punjabi suits, pagri or a covered head'], ['Anand Karaj', '10:00', '11:45', 'Kirtan, the four laavan, Anand Sahib, ardas and hukamnama. Karah prasad is given to all.'], ['Guru ka langar', '12:00', '14:00', 'We sit in one line and eat together. Seva is open to everyone.'], ['Doli', '14:30', '15:15', 'We send Harleen to her new home with rice, songs and a few tears.']],
    family: { brideTitle: 'Daughter of', brideFamily: 'Sdn. Manjit Kaur & S. Balwinder Singh Sandhu, Patiala', groomTitle: 'Son of', groomFamily: 'Sdn. Paramjit Kaur & S. Jaswant Singh Grewal, Ludhiana', message: '' },
    venue: ['Gurdwara Sahib, Model Town', 'Model Town, Patiala, Punjab', 'Parking gate on the park side'],
    info: [['dress', 'Cover your head', 'Scarves are kept at the entrance if you need one.'], ['etiquette', 'Shoes', 'Leave them at the jora ghar and wash your hands and feet.'], ['info', 'Please do not carry', 'No tobacco or alcohol, on you or before you come.'], ['accessible', 'Seating', 'We sit on the floor. Benches are kept at the back for elders.']],
    rsvp: 'Tell us how many will come, so that the langar sevadars can plan.', deadline: '2027-11-18', closing: ['With folded hands', 'Your presence in the sangat is our blessing. Please come on time for the first laav.', 'The Sandhu and Grewal families']
  }
});
// the parts of a wedding that the short form above has no words for
Object.assign(config.demo, {
  couple: { show: true, title: 'Harleen and Gurveer', nameA: 'Harleen Kaur', bioA: 'Teaches music. Will correct your tabla, kindly.', workA: 'Kirtan and vocal teacher', nameB: 'Gurveer Singh', bioB: 'Grows wheat, mustard and a very serious beard.', workB: 'Farmer and agronomist' },
  story: { show: true, title: 'From seed', intro: '', milestones: [
    { title: 'A flat tyre', when: 'January 2024', text: 'Her scooter stopped beside his field. He had a pump and no small talk.', photo: '' },
    { title: 'Langar seva', when: 'Vaisakhi 2024', text: 'She rolled the rotis. He burned them. They were asked to swap.', photo: '' },
    { title: 'Two mothers on the phone', when: '2025', text: 'It was supposed to be five minutes about a recipe.', photo: '' },
    { title: 'The families met', when: 'March 2027', text: 'In this field, in flower, exactly as you see it.', photo: '' } ], coupleMessage: 'Come and see it in bloom.' },
  gallery: { show: true, title: 'Our fields', items: [{ photo: 'asset:photo-dawn', caption: 'Half past six' }, { photo: 'asset:photo-above', caption: 'From the neighbour’s drone' }, { photo: 'asset:photo-bloom', caption: 'The first week of bloom' }] },
  faq: { title: 'You may ask', search: false, items: [{ category: '', q: 'I have never been to a gurdwara. Is that all right?', a: 'Yes. Everyone is welcome. Cover your head, take off your shoes, and sit wherever there is space.' }, { category: '', q: 'May I take photographs?', a: 'Please ask the sevadars first, and stay seated during the laavan.' }] },
  contacts: { show: true, title: 'Ask us', items: [{ name: 'Jasleen', role: 'Travel and stay', phone: '+91 98765 43210' }] }
});
config.demo.family.members = [{ name: 'Bibi Surjit Kaur', relation: 'Harleen’s grandmother', side: 'bride' }, { name: 'Jasleen', relation: 'Harleen’s sister', side: 'bride' }, { name: 'Sardar Gurdial Singh', relation: 'Gurveer’s grandfather', side: 'groom' }, { name: 'Fateh', relation: 'Gurveer’s brother', side: 'groom' }];
config.assets = { 'photo-dawn': { alt: 'A white gurdwara beyond a field of mustard at dawn', w: 1600, h: 900 }, 'photo-above': { alt: 'A mustard field from above, with four round paths', w: 1200, h: 900 }, 'photo-bloom': { alt: 'Mustard in flower', w: 1200, h: 900 } };
export default config;
