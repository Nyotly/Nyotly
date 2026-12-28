import { design } from '../../kit.js';
// Church wedding: a stone nave with a rose window in stained glass. The guest turns the rings of the window until they agree and the light comes
// through (own.js; art: scripts/art/rose3d).
// Demo: a Protestant (Church of North India style) service in Kolkata, in the usual order: entrance, hymn, reading, sermon, vows and
// rings, blessing, signing of the register. Demo date: Saturday 20 November 2027 (before Advent, which begins on 28 November 2027).
// Verse: 1 Corinthians 13:8, World English Bible (public domain), opening words quoted exactly.
export const config = design({
  id: 'church-wedding-001', name: 'Rose Window', occasion: 'wedding', wedding: true, price: 999, for: ['church-wedding'], titleSuffix: 'Church wedding invitation',
  card: { opens: 'Turn the rose window', style: 'Luxury', palette: 'jewel',
    summary: 'A church wedding invitation in stained glass: guests turn the rings of a rose window until the light comes through and falls in colours down the aisle.',
    features: ['A rose window that turns', 'A stone nave in 3D with candles and flowers', 'Coloured light that moves as you scroll', 'A hymn board that counts the days', 'An organ with a pipe for every part of the day', 'Your story in four stained glass windows', 'Both families in their pews', 'Photographs behind leaded glass', 'A clear pane that takes your guest’s name', 'Elegant music'] },
  fonts: ['Goudy Bookletter 1911', 'Source Sans 3:wght@400;600;700'],
  palette: { limestone: '#F6F3EF', ruby: '#8E1733', cobalt: '#2A55B0', amber: '#EFA92B', ink: '#2B2238' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T01:33:00Z', blessingLang: 'en',
  live: true,
  opening: { type: 'own', kicker: 'Turn the window to the light', prompt: 'Turn the glass', label: 'Invitation: a church wedding' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'story', 'events', 'countdown', 'family', 'couple', 'venue', 'stay', 'info', 'gallery', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Until the first hymn', events: 'Order of the day', family: 'Our families', venue: 'The church', info: 'Notes for guests', rsvp: 'Shall we save you a pew?', closing: 'Until we meet in church' },
  demo: {
    cover: { partnerA: 'Sharon', partnerB: 'Nathaniel', heading: 'The marriage of', message: '', date: '2027-11-20', time: '16:00', city: 'Kolkata, West Bengal' },
    invite: { blessing: '“Love never fails.” First Corinthians 13:8', greeting: 'Dear family and friends', hosts: 'Sudeshna & Prabir Biswas', request: 'request the pleasure of your company at the marriage of their daughter', message: 'Please join us in church to sing, to pray and to witness the promises they make to each other.', connector: '&' },
    events: [['Arrival', '15:30', '16:00', 'The organ plays. Ushers will show you to your pew.', 'Formal'], ['The service', '16:00', '17:15', 'Entrance, hymn, reading, sermon, vows and rings, the blessing, and the signing of the register.'], ['Lawn tea', '17:15', '18:15', 'Sandwiches, fruit cake and family photographs by the west door. It will be dusk, so the lawn is lit.'], ['Dinner', '19:00', '22:30', 'Dinner, toasts and the first dance in the parish hall.', 'Evening formals']],
    family: { brideTitle: 'Daughter of', brideFamily: 'Sudeshna & Prabir Biswas, Kolkata', groomTitle: 'Son of', groomFamily: 'Anita & Samuel Sarkar, Ranchi', message: '' },
    venue: ['St Barnabas Church', 'Ballygunge, Kolkata, West Bengal', 'West door, through the garden gate'],
    info: [['clock', 'Please be early', 'Please be in your pew by 3:50 PM, before the entrance.'], ['camera', 'Phones away', 'The service is photographed. Please watch it with your own eyes.'], ['accessible', 'Step-free entry', 'There is a ramp at the south door and space for wheelchairs.'], ['gift', 'Gifts', 'If you wish to give, a box for the parish school stands by the door.']],
    rsvp: 'Kindly reply so that we can keep a pew for your family.', deadline: '2027-11-08', closing: ['Until we meet in church', 'Your voice in the hymns and your prayers are what we would love most.', 'Sharon & Nathaniel']
  }
});
Object.assign(config.demo, {
  couple: { show: true, title: 'S and N', nameA: 'Sharon', bioA: 'Teaches physics. Explains rainbows without being asked.', workA: 'Physics teacher', nameB: 'Nathaniel', bioB: 'Mends old clocks, and is never late.', workB: 'Conservation architect' },
  story: { show: true, title: 'Four windows', intro: 'Each one lights as you reach it.', milestones: [
    { title: 'Second row, left', when: 'Easter 2023', text: 'The organist lost his page. Two people in the choir stood up to help.', photo: '' },
    { title: 'The power cut', when: 'July 2024', text: 'Three hours, one candle, and the longest talk of their lives.', photo: '' },
    { title: 'The Ranchi train', when: 'Christmas 2025', text: 'Overnight, to meet his parents. She took fruit cake. They had baked one too.', photo: '' },
    { title: 'Yes', when: 'February 2027', text: 'He had a speech. She answered in the middle of it.', photo: '' } ], coupleMessage: 'The light has been kind to us.' },
  gallery: { show: true, title: 'Through the glass', items: [{ photo: 'asset:photo-nave', caption: 'Half past three' }, { photo: 'asset:photo-flowers', caption: 'Flowers for every pew' }, { photo: 'asset:photo-window', caption: 'The west window' }] },
  faq: { title: 'You may ask', search: false, items: [{ category: '', q: 'I don’t know the hymns. Is that all right?', a: 'Yes. The words are printed for you, and humming is welcome.' }, { category: '', q: 'May we bring the children?', a: 'Please do. There is a play corner beside the vestry.' }] },
  contacts: { show: true, title: 'Ask us', items: [{ name: 'Daniel', role: 'Travel and stay', phone: '+91 98765 43210' }] }
});
config.demo.family.members = [{ name: 'Mary', relation: 'Sharon’s grandmother', side: 'bride' }, { name: 'Daniel', relation: 'Sharon’s brother', side: 'bride' }, { name: 'Joseph', relation: 'Nathaniel’s grandfather', side: 'groom' }, { name: 'Esther', relation: 'Nathaniel’s sister', side: 'groom' }];
config.assets = { 'photo-nave': { alt: 'A stone church with a glowing rose window', w: 1200, h: 900 }, 'photo-flowers': { alt: 'White roses on the end of an oak pew', w: 1200, h: 900 }, 'photo-window': { alt: 'A rose window in ruby, blue and amber glass', w: 1200, h: 900 } };
export default config;
