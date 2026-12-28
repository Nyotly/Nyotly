import { design } from '../../kit.js';
// Sagai: one pierced brass lamp lights the whole invitation (own.js, light.js; renders: scripts/art/jali3d). The number of days is thrown on the wall as live text.
// Demo date: Akshaya Tritiya, Sunday 9 May 2027 (Drik Panchang, Prokerala; 8 May in some countries).
export const config = design({
  id: 'sagai-001', name: 'Jali Pendant', occasion: 'engagement', for: ['sagai'], titleSuffix: 'Sagai invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Sagai date', time: 'Welcome time' },
  card: { opens: 'Close the lamp', style: 'Luxury', palette: 'royal',
    summary: 'A sagai invitation lit by one pierced brass lamp. Guests close its two halves round the flame, and its light turns on the walls behind every page.',
    features: ['A lamp that throws real patterns of light', 'Spin it with a finger', 'The wall goes from sunset to night with your evening', 'Two coloured lights that meet', 'The days left, thrown on the wall', 'A magic lantern for photographs', 'Brass stencils with moving shadows', 'A chain of lamps for the way there', 'A guest’s name in light for every yes', 'Elegant music'] },
  fonts: ['Eczar:wght@600;800', 'Catamaran:wght@500;600;700'],
  palette: { rose: '#C9604F', dusk: '#7A5296', night: '#4A54AC', leaf: '#33866A', brass: '#FFC873' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T02:59:00Z',
  live: true,
  opening: { type: 'own', kickerHi: 'सगाई', kicker: 'Close the lamp', prompt: 'Bring the halves together', label: 'Invitation: a sagai ceremony' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'events', 'couple', 'countdown', 'gallery', 'info', 'story', 'family', 'venue', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Until we meet', events: 'The celebration', venue: 'The haveli', info: 'For our guests', rsvp: 'Will you bless them?' },
  demo: {
    cover: { partnerA: 'Nandini', partnerB: 'Devansh', subtitle: 'invite you to their sagai', heading: 'With the blessings of our elders', message: 'On Akshaya Tritiya, two families become one.', date: '2027-05-09', time: '18:00', city: 'Mandawa, Rajasthan' },
    invite: { blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family and friends', hosts: 'The Poddar & Saraf families', request: 'request the pleasure of your company at the sagai of', message: 'We have chosen Akshaya Tritiya for the day. Come early to see the painted walls in the evening light.', connector: '&' },
    events: [['Welcome and sherbet', '18:00', '18:45', 'Khus and rose sherbet in the first courtyard.', 'Jewel colours'], ['Tilak and rings', '19:00', '20:00', 'The families exchange tilak and gifts, then Nandini and Devansh exchange rings.'], ['Dinner and folk music', '20:15', '23:00', 'Dal baati churma, gatte and ker sangri, with Manganiyar singers.']],
    venue: ['Poddar Haveli', 'Mandawa, Jhunjhunu, Rajasthan', 'Second lane after the clock tower'],
    info: [['weather', 'May evenings', 'It is hot until sunset. Light silk or cotton is best.'], ['transport', 'Travel', 'A coach leaves Jaipur at 1 PM. Please book a seat in your reply.'], ['stay', 'Stay', 'Rooms are kept for guests from outside Mandawa.'], ['food', 'Food', 'All food is vegetarian. Jain meals on request.']],
    rsvp: 'Tell us if you need a room or a seat in the coach.', deadline: '2027-04-25', closing: ['Padharo sa', 'The doors will be open and the lamps will be lit for you.', 'The Poddar & Saraf families']
  }
});
Object.assign(config.demo, {
  couple: { show: true, title: 'Where the lights meet', nameA: 'Nandini', bioA: 'Restores old walls. Talks to them, too.', workA: 'Conservation architect', nameB: 'Devansh', bioB: 'Proposed on a roof, in a power cut.', workB: 'Documentary film-maker' },
  gallery: { show: true, title: 'Magic lantern', items: [{ photo: 'asset:photo-wall', caption: 'The lamp from her nani’s house' }, { photo: 'asset:photo-rings', caption: 'His and hers' }, { photo: 'asset:photo-arch', caption: 'The corridor, half past seven' }] },
  faq: { title: 'You may ask', search: false, items: [{ category: '', q: 'Is the haveli easy to walk in?', a: 'There are steps. Tell us in your reply and we will seat you on the ground floor.' }, { category: '', q: 'May we bring the children?', a: 'Yes. The roof is closed to them, the kulfi is not.' }] },
  contacts: { show: true, title: 'Ask us', items: [{ name: 'Tarini', role: 'Coach and rooms', phone: '+91 98765 43210' }] }
});
config.assets = { 'photo-wall': { alt: 'A pierced brass lamp throwing stars on a rose wall', w: 1200, h: 1200 }, 'photo-rings': { alt: 'Two linked rings under patterned light', w: 1200, h: 1200 }, 'photo-arch': { alt: 'A lamp in an arched corridor at night', w: 1200, h: 1200 } };
export default config;
