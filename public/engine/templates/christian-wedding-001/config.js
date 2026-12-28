import { design } from '../../kit.js';
// Christian wedding: a white church by the Kerala backwater, cut out of paper, sheet behind sheet, with the light inside. Two paper bells open it
// (own.js; art: scripts/art/paper2d). The sample family is Syro-Malabar Catholic: the evening of madhuramveppu, then the wedding within the Holy
// Qurbana with the minnu and the manthrakodi. The artwork itself suits any church.
// Demo date: Saturday 24 April 2027, in Eastertide (Easter is 28 March 2027; Lent and Advent are avoided).
// Verse: Song of Solomon 8:7, King James Version (public domain), opening words quoted exactly.
export const config = design({
  id: 'christian-wedding-001', name: 'Two Bells', occasion: 'wedding', wedding: true, price: 999, for: ['christian-wedding'], titleSuffix: 'Christian wedding invitation',
  card: { opens: 'Ring the two bells', style: 'Luxury', palette: 'pastel',
    summary: 'A Christian wedding invitation cut entirely out of paper: guests ring two paper bells and pass through the layers of a glowing light box, to a white church beside the water.',
    features: ['Two bells that swing and ring', 'A paper light box with real depth', 'Three small boxes that light up, one for each day', 'The days left, cut through five sheets', 'Your story on one folded strip', 'The families as a hanging paper mobile', 'Photographs under cut lace', 'A paper lake with a boat that sails to the church', 'A rose that opens for every yes', 'Romantic music'] },
  fonts: ['Gilda Display', 'Albert Sans:wght@500;600;700'],
  palette: { white: '#FFFFFF', mist: '#F1F8F5', seagreen: '#17544D', aqua: '#9CCFC2', bronze: '#C39A4B' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z', blessingLang: 'en',
  live: true,
  opening: { type: 'own', kicker: 'Two bells, one wedding', prompt: 'Ring the bells', label: 'Invitation: a church wedding' },
  music: { mood: 'romantic', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'couple', 'story', 'gallery', 'family', 'venue', 'stay', 'info', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Until the bells ring', events: 'The wedding days', family: 'With our parents', venue: 'Across the water', info: 'Good to know', rsvp: 'Will you be with us?', closing: 'See you by the water' },
  demo: {
    cover: { partnerA: 'Annmary', partnerB: 'Jithin', heading: 'Together with their parents', message: '', date: '2027-04-24', time: '10:30', city: 'Alappuzha, Kerala' },
    invite: { blessing: '“Many waters cannot quench love …” Song of Solomon 8:7', greeting: 'Dear family and friends', hosts: 'Lissy & Kurian Pulickal', request: 'With joy and thanks to God, we invite you to the wedding of our daughter', message: 'Come early if you can. The church is at its loveliest when the morning boats go by.', connector: 'and' },
    events: [['Madhuramveppu', '18:30', '21:00', 'The evening before: elders and family give the bride a taste of something sweet, then supper.', 'Bright and easy', '2027-04-23'], ['Holy Matrimony', '10:30', '12:00', 'Within the Holy Qurbana the couple give their consent, the minnu is tied and the manthrakodi is given.', 'Formal, light colours'], ['Lunch & cake', '12:30', '15:00', 'Appam and stew, fish molee, a vegetarian table, and a plum cake cut by the water.']],
    family: { brideTitle: 'Daughter of', brideFamily: 'Lissy & Kurian Pulickal, Alappuzha', groomTitle: 'Son of', groomFamily: 'Mercy & Babu Tharayil, Thrissur', message: '' },
    venue: ['St Mary’s Lakeside Church', 'Punnamada, Alappuzha, Kerala', 'Next to the ferry steps'],
    info: [['transport', 'By boat or road', 'A boat leaves the town jetty at 9:45 AM.'], ['weather', 'April mornings', 'It is warm by noon. Fans and lime water are ready.'], ['camera', 'In church', 'Please leave photographs to our photographer.'], ['parking', 'Parking', 'In the parish school ground, across the road.']],
    rsvp: 'Please tell us how many will join us for lunch.', deadline: '2027-04-10', closing: ['See you by the water', 'Please keep us in your prayers until the day. We cannot wait to see you at the church door.', 'Annmary & Jithin']
  }
});
config.demo.events.items[0].venue = 'The Pulickal home';   // the evening before is at the bride's home
Object.assign(config.demo, {
  couple: { show: true, title: 'The two of us', nameA: 'Annmary', bioA: 'Sings alto. Hums the rest of the day.', workA: 'Paediatric nurse', nameB: 'Jithin', bioB: 'Builds boats, and is late only on land.', workB: 'Boat designer' },
  story: { show: true, title: 'Fold by fold', intro: 'Unfold it slowly.', milestones: [
    { title: 'The wrong hymn', when: 'Christmas 2023', text: 'The choir began one carol and he began another. She laughed first.', photo: '' },
    { title: 'The last ferry', when: 'June 2024', text: 'They missed it twice. The second time was on purpose.', photo: '' },
    { title: 'Sunday lunch', when: '2025', text: 'Her mother served him fish molee. He asked for the recipe, and then for her daughter.', photo: '' },
    { title: 'The betrothal', when: 'January 2027', text: 'Two rings, two families, and one small church.', photo: '' } ], coupleMessage: 'There is one more fold. We saved it for you.' },
  gallery: { show: true, title: 'Under the lace', items: [{ photo: 'asset:photo-lake', caption: 'The ferry steps' }, { photo: 'asset:photo-spires', caption: 'Both bells, freshly painted' }, { photo: 'asset:photo-roses', caption: 'Four hundred paper roses' }] },
  faq: { title: 'You may ask', search: false, items: [{ category: '', q: 'I am not Christian. May I come to the church?', a: 'Yes, please do. You may sit with us through the whole service.' }, { category: '', q: 'Is there a bus from the station?', a: 'Yes. It leaves Alappuzha station at 9:30 AM.' }] },
  contacts: { show: true, title: 'Ask us', items: [{ name: 'Tony', role: 'Travel and stay', phone: '+91 98765 43210' }] }
});
config.demo.family.members = [{ name: 'Mariamma', relation: 'Annmary’s grandmother', side: 'bride' }, { name: 'Tony', relation: 'Annmary’s brother', side: 'bride' }, { name: 'Varghese', relation: 'Jithin’s grandfather', side: 'groom' }, { name: 'Rosmy', relation: 'Jithin’s sister', side: 'groom' }];
config.assets = { 'photo-lake': { alt: 'A paper boat beside a white church', w: 1200, h: 900 }, 'photo-spires': { alt: 'Two white church towers cut from paper', w: 1200, h: 900 }, 'photo-roses': { alt: 'Paper roses in white and coral', w: 1200, h: 900 } };
export default config;
