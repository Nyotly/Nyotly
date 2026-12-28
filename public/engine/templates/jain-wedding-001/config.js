import { design } from '../../kit.js';
// Jain wedding: carved marble, lit live by one lamp that the guest carries (own.js; the carvings are made by scripts/art/marble2d).
// No Tirthankara image is drawn.
// Order of a Gujarati Jain wedding as printed in "Jain Marriage Ceremony" (jainqq.org/booktext/Jain_Marriage_Ceremony/290008):
// ponkhnu, garlands, chhedabandhan (tying the knot), hasta melap, four mangal pheras, saptapadi, ashirwad.
// Demo date: Thursday 2 December 2027, after Chaturmas and in published 2027 wedding date lists (not 9 December: that is Magshar sud 11,
// Maun Ekadashi, a day of fasting and silence); sunset in Ahmedabad is about
// 5:55 PM, so dinner closes at 5:30 PM.
export const config = design({
  id: 'jain-wedding-001', name: 'Marble Lotus', occasion: 'wedding', wedding: true, price: 999, for: ['jain-wedding'], titleSuffix: 'Jain wedding invitation',
  card: { opens: 'Hold to light the marble', style: 'Luxury', palette: 'royal',
    summary: 'A Jain wedding carved in white marble. Guests hold up a small lamp, the lotus ceiling comes out of the dark, and your names are cut into the stone.',
    features: ['A carved lotus ceiling lit by the guest’s own lamp', 'Your names cut into marble, letter by letter', 'Lamp niches for every hour of the day', 'Portraits and photographs seen through stone', 'Days left, carved fresh each day', 'A wish tree for both families', 'Jain meals before sunset', 'Guest RSVP that carves the guest’s name', 'Elegant music'] },
  fonts: ['Bellefair', 'Commissioner:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { marble: '#F8F5F3', vermilion: '#A8321F', deep: '#6E170F', leaf: '#23602F', brass: '#D9A45A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T00:40:00Z',
  live: true,
  order: ['cover', 'invite', 'couple', 'events', 'countdown', 'story', 'family', 'gallery', 'venue', 'stay', 'info', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  opening: { type: 'own', kickerHi: 'जय जिनेन्द्र', kicker: 'Hold up your lamp', prompt: 'Press and hold', label: 'Invitation: a Jain wedding' },
  music: { mood: 'elegant', optIn: true },
  titles: { countdown: 'Until the mangal pheras', events: 'The wedding day', family: 'With the blessings of', venue: 'The marble hall', info: 'For our guests', rsvp: 'Will you bless them?', closing: 'Jai Jinendra' },
  demo: {
    cover: { partnerA: 'Hetvi', partnerB: 'Moksh', heading: 'With the blessings of our elders', message: '', date: '2027-12-02', time: '13:30', city: 'Ahmedabad, Gujarat' },
    invite: { blessing: '॥ श्री महावीराय नमः ॥', greeting: 'Jai Jinendra', hosts: 'Falguni & Paresh Shah', request: 'request your presence at the wedding of their daughter', message: 'Two families who share one derasar and many friends will now share a daughter and a son. Please come early and stay until dinner.', connector: 'weds' },
    events: [['Baraat and ponkhnu', '12:30', '13:15', 'The groom’s family arrives, and the bride’s mother welcomes him at the door.', 'Silk and bandhani, no leather please'], ['The wedding', '13:30', '16:00', 'Garlands, the tying of the knot, hasta melap, four mangal pheras and the saptapadi.'], ['Ashirwad and dinner', '16:00', '17:30', 'Bless the couple, then sit down to dinner. The last plate is served before sunset.']],
    family: { brideTitle: 'Hetvi’s family', brideFamily: 'Falguni & Paresh Shah', groomTitle: 'Moksh’s family', groomFamily: 'Rupal & Nimesh Sanghvi' },
    venue: ['Shwet Kamal Hall', 'Bopal, Ahmedabad, Gujarat', 'Beside the lake garden'],
    info: [['food', 'Jain food only', 'No onion, garlic, potato or other root vegetables. Boiled water is served all day.'], ['clock', 'Dinner before sunset', 'Dinner opens at 4 PM and closes at 5:30 PM.'], ['diet', 'Fasting or ayambil', 'Tell us in your reply. A separate counter is ready for you.'], ['parking', 'Parking', 'Valets wait at the east gate from noon.']],
    rsvp: 'Please reply so that the kitchen cooks just enough and wastes nothing.', deadline: '2027-11-22', closing: ['Jai Jinendra', 'Your blessings are the best gift. We look forward to seeing you with your family.', 'The Shah and Sanghvi families']
  }
});
// the parts of a wedding that the short form above has no words for
Object.assign(config.demo, {
  couple: { show: true, title: 'By lamplight', nameA: 'Hetvi', bioA: 'Counts to ten before she answers. Usually the answer is yes.', workA: 'Chartered accountant', nameB: 'Moksh', bioB: 'Feeds the birds first, and himself second.', workB: 'Textile designer' },
  story: { show: true, title: 'Four carvings', intro: 'Each one took its time.', milestones: [
    { title: 'A morning at the derasar', when: 'Paryushan, 2023', text: 'Two families asked for forgiveness on the same steps.', photo: '' },
    { title: 'A pot of water', when: 'That summer', text: 'He carried it up the hill for her grandmother, twice.', photo: '' },
    { title: 'An honest answer', when: '2025', text: 'She told him his first design was dull. He started again.', photo: '' },
    { title: 'Side by side', when: 'Akshaya Tritiya, 2027', text: 'Both families said yes over sugarcane juice.', photo: '' } ], coupleMessage: 'The next one is yours to light.' },
  gallery: { show: true, title: 'Behind the stone', items: [{ photo: 'asset:photo-courtyard', caption: 'After the engagement' }, { photo: 'asset:photo-laughing', caption: 'The dull design' }, { photo: 'asset:photo-candle', caption: 'A hundred lamps' }, { photo: 'asset:photo-palace', caption: 'Old pillars, new shoes' }] },
  contacts: { show: true, title: 'Ask us', items: [{ name: 'Jinay', role: 'Travel and rooms', phone: '+91 98765 43210' }] },
  faq: { show: true, title: 'Questions', items: [{ q: 'When is the last meal?', a: 'Dinner closes at 5:30 PM, before the sun goes down.' }, { q: 'Is boiled water served?', a: 'All day, at both counters.' }] }
});
config.demo.family.members = [{ name: 'Kanta', relation: 'Grandmother of the bride', side: 'bride' }, { name: 'Jayantilal', relation: 'Grandfather of the bride', side: 'bride' }, { name: 'Jinay', relation: 'Brother of the bride', side: 'bride' }, { name: 'Vimla', relation: 'Grandmother of the groom', side: 'groom' }, { name: 'Hasmukh', relation: 'Grandfather of the groom', side: 'groom' }, { name: 'Riddhi', relation: 'Sister of the groom', side: 'groom' }];
const P = alt => ({ alt, w: 1400, h: 933 });
config.assets = { 'photo-candle': P('The couple by candlelight'), 'photo-courtyard': P('In the courtyard'), 'photo-laughing': P('Laughing together'), 'photo-palace': P('In an old hall') };
export default config;
