import { design } from '../../kit.js';
// Eid al-Adha: a tiled courtyard in Hyderabad. The guest sets the last three tiles in the star on the wall and it opens on Eid morning:
// a mosque, date palms and potted olive trees (own.js). No animals or people anywhere, on purpose.
// Art: scripts/art/d_eid_al_adha.py and puja_pieces.py. Eid al-Adha (Bakrid) 2027 in India: expected Monday 17 May 2027 (Government of India list), by moon sighting.
export const config = design({
  id: 'eid-al-adha-001', name: 'Sehan', occasion: 'puja', for: ['eid-al-adha'], titleSuffix: 'Eid al-Adha invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you for Eid lunch)', date: 'Eid date', time: 'Guests welcome from' },
  card: { opens: 'Finish the tile star', style: 'Luxury', palette: 'festive',
    summary: 'An Eid al-Adha invitation: guests set the last three tiles in a great star, and it opens on a sunrise courtyard with a mosque and date palms.',
    features: ['Tile star that guests finish', 'Courtyard fountain that starts at a touch', 'Frame laid tile by tile', 'One pierced star for every day left', 'Cloth bundles that untie', 'Photos in star windows', 'Doors to knock at', 'Notes in attar bottles', 'A tile with the guest’s name', 'Three equal shares'] },
  fonts: ['El Messiri:wght@500;600;700', 'Mulish:wght@400;600;700', 'Noto Nastaliq Urdu:wght@500'],
  palette: { terracotta: '#9A3B22', teal: '#1F7A78', sand: '#FBF1E1', apricot: '#E3A548', brown: '#3E1B10' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-29T22:37:00Z',
  opening: { kickerHi: 'عید الاضحیٰ مبارک', kickerLang: 'ur', kicker: 'The star needs three tiles', sayKick: 'Eid al-Adha with', prompt: 'Set a tile in the star', label: 'Invitation: Eid al-Adha at home' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until Eid morning', events: 'How the day goes', venue: 'Our courtyard', info: 'Good to know', rsvp: 'Join us for lunch' },
  demo: {
    cover: { partnerA: 'The Quadri Family', subtitle: 'invites you for Eid lunch', heading: 'Eid al-Adha Mubarak', message: 'Come and sit with us in the courtyard after the morning prayer.', date: '2027-05-17', time: '12:30', city: 'Hyderabad, Telangana' },
    invite: { blessing: 'عید الاضحیٰ مبارک', greeting: 'Assalamu alaikum', hosts: 'Nusrat & Imtiaz Quadri (demo)', request: 'invite you to spend Eid al-Adha with us', message: 'We remember the faith of Prophet Ibrahim, peace be upon him, and we share what we have. The date follows the moon, and we will confirm it ten days before.' },
    events: [['Eid namaz', '06:30', '08:00', 'Meet at our gate. The neighbourhood Eidgah is a short walk away.', 'Clean, simple clothes'], ['Packing the shares', '10:00', '12:00', 'One share for the home, one for relatives and friends, one for people in need. Helping hands are welcome.'], ['Eid lunch', '12:30', '15:30', 'Hyderabadi biryani, mirchi ka salan, bagara baingan and double ka meetha.']],
    venue: ['Quadri house (demo)', 'Toli Chowki, Hyderabad, Telangana', 'The lane beside the park (demo)'],
    info: [['food', 'Food', 'All meat is halal. There is a full vegetarian table too.'], ['etiquette', 'Prayer', 'Zuhr is prayed at home at half past one.'], ['gift', 'Gifts', 'Please bring nothing. Give it to someone who needs it.'], ['transport', 'Getting here', 'Come by cab if you can. The lane is narrow.']],
    rsvp: 'Tell us how many of you will sit down to lunch.', deadline: '2027-05-12', closing: ['Eid Mubarak', 'May Allah accept your prayers and your sacrifice. Our door will be open for you.', 'The Quadris']
  }
});
config.demo.gallery = { show: true, title: 'Last Eid', items: [{ photo: 'asset:elder', caption: 'After namaz, all of us' }, { photo: 'asset:kids', caption: 'Before the biryani' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  elder: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' }
};
export default config;
