import { design } from '../../kit.js';
// Home Blessing: the guest carries one flame from candle to candle until the room is lit. The page is a sampler, blue tiles, bread and a wind chime.
// The former look stays in was/ for invitations already made. No emblem of any one faith is drawn, so any family can use it.
// Demo date: Saturday 13 November 2027.
export const config = design({
  id: 'home-blessing-001', name: 'The Light Goes Round', occasion: 'housewarming', for: ['home-blessing'], titleSuffix: 'Home Blessing invitation',
  words: { name: 'Family or host name', sub: 'Line below the name', date: 'Date of the blessing', time: 'Blessing time' },
  card: { opens: 'Carry the flame to three candles', style: 'Minimal', palette: 'light',
    summary: 'Guests carry one small flame from candle to candle until the room is lit. The blessing is sewn in cross-stitch, the evening is painted on blue tiles, and there is bread to break and a wind chime by the door.',
    features: ['Candles lit by hand', 'A cross-stitch sampler that sews itself', 'Blue tiles that come together', 'A candle marked with the days', 'Photographs in oval frames', 'A lane sewn in thread', 'Bread to break for the notes', 'A candle with your guest’s name', 'A wind chime to play', 'Venue with Google Maps', 'RSVP with guest count'] },
  fonts: ['Alice', 'Mulish:wght@400;500;600;700;800'], palette: ['#466079', '#E9E1D3', '#7F9570', '#B68A3A'],
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z', live: true,
  opening: { kicker: 'One small flame, a whole house', sayKick: 'Come and bless the home of', prompt: 'Carry the flame to the candles', label: 'Invitation: a home blessing' },
  music: { mood: 'elegant', optIn: true }, blessingLang: 'en',
  order: ['cover', 'invite', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Until we light it', events: 'The evening', venue: 'Our new address', rsvp: 'Will you come and bless our home?' },
  demo: {
    cover: { partnerA: 'The Pinto Family', subtitle: 'at their new home in Kadri Hills', heading: 'Home Blessing', message: 'The walls are painted and the kettle works. One thing is left: a prayer, with the people we love standing in every room.', date: '2027-11-13', time: '17:00', city: 'Mangaluru, Karnataka' },
    invite: { blessing: 'Peace be to this house', greeting: 'Dear family, friends and new neighbours', hosts: 'Joanna & Melwyn Pinto (demo)', request: 'invite you to the blessing of our new home', message: 'We will pray together, walk through the rooms with a lit candle, and then sit down to tea. Friends of every faith are welcome.' },
    events: [['Prayer & blessing', '17:00', '17:40', 'Father Savio (demo) reads from the Bible, leads the prayer and blesses each room with holy water.', 'Smart, comfortable'], ['A candle for each room', '17:40', '18:00', 'The children carry the light. You may add a silent prayer of your own.'], ['Tea on the verandah', '18:00', '20:00', 'Filter coffee, neer dosa, patties and plum cake. Stay as long as you like.']],
    venue: ['The Pinto home (demo)', 'Kadri Hills, Mangaluru, Karnataka', 'Blue gate opposite the park (demo)'],
    info: [['info', 'If this is new to you', 'Simply stand with us. You need not know the words.'], ['etiquette', 'Shoes', 'Please leave them on the rack by the door.'], ['gift', 'Gifts', 'Your blessing is enough. A cutting from your garden is lovely too.'], ['parking', 'Parking', 'Along the lane, on the left side only.']],
    rsvp: 'Tell us how many of you will come, so there is a chair and a cup for each.', deadline: '2027-11-08', closing: ['The door is open', 'Thank you for being part of the first prayer in this house.', 'Joanna, Melwyn, Rhea & Neil']
  }
});
Object.assign(config.demo, {
  gallery: { show: true, title: 'On the sideboard', items: [{ photo: 'asset:us', caption: 'Us, tired and very pleased' }, { photo: 'asset:elders', caption: 'Papa and Mai, who kept every key we ever lost' }, { photo: 'asset:girl', caption: 'Rhea, in charge of flowers' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  us: { src: `${LIB}05-couples/couple-young-laughing-a.webp`, alt: 'A sample photograph of a couple' },
  elders: { src: `${LIB}05-couples/couple-fifties-pastel-c.webp`, alt: 'A sample photograph of parents' },
  girl: { src: `${LIB}32-family-moments/family-flowers-girl.webp`, alt: 'A sample photograph of a girl with flowers' }
};
export default config;
