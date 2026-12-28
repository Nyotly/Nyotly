import { design } from '../../kit.js';
// Bridal shower: one peony that opens under the finger (own.js; renders: scripts/art/peony3d), lace that crochets itself, macarons, pearls, hat boxes, sugar and a parasol.
// Demo date: Saturday 6 February 2027, a cool Bengaluru morning (a shower has no fixed calendar date).
export const config = design({
  id: 'bridal-shower-001', name: 'Lace & Peonies', occasion: 'engagement', for: ['bridal-shower'], titleSuffix: 'Bridal shower invitation',
  words: { name: 'Bride’s first name', sub: 'Line below the name', date: 'Shower date', time: 'Start time' },
  card: { opens: 'Open a peony', style: 'Floral', palette: 'pastel',
    summary: 'A garden bridal shower invitation: guests open a peony petal by petal, then find macarons, pearls, hat boxes and a cup of tea on the way to the reply.',
    features: ['A peony that opens under the finger', 'Lace that crochets itself', 'The morning inside macarons', 'One pearl for every day left', 'Photographs in hat boxes', 'Notes with sugar', 'A parasol that turns to show the way', 'A bud that blooms for every yes', 'Romantic music'] },
  fonts: ['Chonburi', 'Wix Madefor Text:wght@500;600;700;800'],
  palette: { peony: '#B3244F', blush: '#FBD9D9', petal: '#EE8197', leaf: '#2F5D42', pistachio: '#D5E4BB' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Help her bloom', prompt: 'Draw the petals outwards', label: 'Invitation: a bridal shower' },
  music: { mood: 'romantic', optIn: true },
  order: ['cover', 'invite', 'events', 'countdown', 'gallery', 'couple', 'info', 'story', 'venue', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Tea is poured in', events: 'The morning', venue: 'The garden', info: 'Little notes', rsvp: 'Shall we save you a chair?', closing: 'See you among the peonies' },
  demo: {
    cover: { partnerA: 'Naina', subtitle: 'is getting married, and we are celebrating her', heading: 'A garden bridal shower', message: 'Tea, small cakes and all the people who knew her before the ring.', date: '2027-02-06', time: '10:30', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'Dear friends, sisters and aunties', hosts: 'Ritika, Zara & Meghna, her bridesmaids', request: 'invite you to a brunch in honour of', message: 'She thinks we are meeting for coffee. Please be seated at half past ten, and keep it our secret until she walks in.' },
    events: [['Naina walks in', '10:45', '11:15', 'We hide, she finds us, everyone cries a little.', 'Blush, sage or anything floral'], ['Garden brunch', '11:15', '12:30', 'Appam and stew, finger sandwiches, macarons and rose lemonade.'], ['Games & bouquets', '12:30', '13:30', 'Tie a small bouquet to take home and guess who told which story.']],
    venue: ['The Glasshouse Garden', 'Indiranagar, Bengaluru, Karnataka', 'Green gate behind the bookshop'],
    info: [['gift', 'A page for her', 'Bring one old photograph of you two for her scrapbook.'], ['food', 'At the table', 'Eggless and vegetarian plates have a sage ribbon. Tell us about any allergy.'], ['camera', 'Photographs', 'Post them only after eleven. She checks her phone.'], ['parking', 'Parking', 'Leave cars on 12th Main so she does not spot them.']],
    rsvp: 'We are tying one bouquet for each guest, so please tell us soon.', deadline: '2027-01-30', closing: ['See you among the peonies', 'Come with a story. We have the cake and the tissues.', 'Ritika, Zara & Meghna']
  }
});
Object.assign(config.demo, {
  couple: { show: true, title: 'About the bride', nameA: 'Naina', bioA: 'Cries at adverts. Laughs at funerals. Never late for cake.', nicknameA: 'Nani, since nursery', workA: 'Children’s book illustrator', hobbiesA: 'Stealing flowers over walls' },
  gallery: { show: true, title: 'From the hat shelf', items: [{ photo: 'asset:photo-jar', caption: 'Her first attempt at a bouquet' }, { photo: 'asset:photo-cake', caption: 'Eleven on the lower plate. There were twelve.' }, { photo: 'asset:photo-cup', caption: 'Rose tea, her way' }] },
  faq: { title: 'Between us', search: false, items: [{ category: '', q: 'Is this really a surprise?', a: 'Yes. If she asks, you are at the dentist.' }, { category: '', q: 'May I bring my little one?', a: 'Please do. There is a table for drawing and a very patient aunt.' }] },
  contacts: { show: true, title: 'Whisper to us', items: [{ name: 'Ritika', role: 'Bouquets and secrets', phone: '+91 98765 43210' }] }
});
config.assets = { 'photo-jar': { alt: 'Peonies in a white jar', w: 900, h: 900 }, 'photo-cake': { alt: 'Macarons on a two-tier stand', w: 900, h: 900 }, 'photo-cup': { alt: 'A cup of rose tea with petals', w: 900, h: 900 } };
export default config;
