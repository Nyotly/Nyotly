import { design } from '../../kit.js';
// Makar Sankranti in Maharashtra: the sun leaves Dhanu (Sagittarius) and enters Makar (Capricorn) and the days grow longer.
// The guest carries the sun along the zodiac wheel into Makar above the Godavari ghats and the river lights up (own.js). Black clothes, sugar-bead jewellery (halwyache dagine), sugad pots and haldi-kunku belong to this festival.
// The former look stays in was/ for invitations already made. Art: scripts/art/d_makar_sankranti.py, puja_pieces.py. 2027: the sun enters Makar at about 9:10 pm on 14 January, after sunset, so the
// festival is Friday 15 January (Drik Panchang, Prokerala). Haldi-kunku goes on until Rath Saptami.
export const config = design({
  id: 'makar-sankranti-001', name: 'Tilgul', occasion: 'festivals', for: ['makar-sankranti'], titleSuffix: 'Makar Sankranti invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you for til-gul and haldi-kunku)', date: 'Sankranti date', time: 'Guests welcome from' },
  card: { opens: 'Carry the sun into Makar', style: 'Luxury', palette: 'dark',
    summary: 'Guests carry the sun along the wheel into Makar and the Godavari lights up. Down the page there is a necklace of sugar beads that swings, sugad pots that fill, a sundial and a til-gul with a sweet word.',
    features: ['A sun you carry into Makar', 'A river that shines', 'A sugar-bead necklace that swings', 'Sugad pots that fill', 'A sundial for the countdown', 'Photographs to swipe', 'A boat across the river', 'Haldi-kunku boxes for the notes', 'A leaf bowl with your guest’s name', 'Til-gul with a sweet word', 'Venue with Google Maps', 'RSVP with guest count'] },
  fonts: ['Vesper Libre:wght@400;500;700;900', 'Mukta:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { black: '#141014', cotton: '#FBF7EF', orange: '#F26A1B', til: '#E3A65A', kunku: '#A83208' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { kickerHi: 'मकर संक्रांत', kickerLang: 'mr', kicker: 'Makar Sankranti', sayKick: 'Til-gul is ready with', prompt: 'Carry the sun into Makar', label: 'Invitation: Makar Sankranti' },
  music: { mood: 'elegant' },
  titles: { countdown: 'Longer days begin in', events: 'The day with us', venue: 'Come home', info: 'Small things to know', rsvp: 'May we expect you?' },
  demo: {
    cover: { partnerA: 'The Phadke Family', subtitle: 'invites you for til-gul and haldi-kunku', heading: 'Tilgul ghya, god god bola', message: 'Take a til-gul, speak sweetly. The laddus are rolled and the sugad pots are full.', date: '2027-01-15', time: '10:30', city: 'Nashik, Maharashtra' },
    invite: { blessing: 'तिळगूळ घ्या, गोड गोड बोला', greeting: 'Dear family and friends', hosts: 'Mrunal & Sanket Phadke (demo)', request: 'invite you to celebrate Sankranti at our home', message: 'This is Mrunal’s first Sankranti after the wedding, so she will wear the black Chandrakala sari and the sugar-bead jewellery her aunts have made.' },
    events: [['Sugad puja', '10:30', '11:30', 'Small clay pots filled with sugarcane, carrot, ber, green gram and wheat.'], ['Tilgul & lunch', '12:30', '14:30', 'Gulachi poli with ghee, khichdi, and bhogichi bhaji made once more.', 'Black, for this one day of the year'], ['Haldi-kunku', '17:00', '20:00', 'For all the women of the family and the lane. Every guest takes home a small vaan.']],
    venue: ['Phadke Wada (demo)', 'Panchavati, Nashik, Maharashtra', 'Five minutes from Ramkund (demo)'],
    info: [['dress', 'Wear black', 'We avoid it on most festivals. Today it keeps us warm.'], ['gift', 'Vaan', 'Please do not bring gifts. The small gift goes from us to you.'], ['food', 'Food', 'Vegetarian Maharashtrian lunch, no onion or garlic.'], ['parking', 'Parking', 'By the river road. Rickshaws reach the door.']],
    rsvp: 'Tell us how many are coming, so we can roll enough laddus.', deadline: '2027-01-12', closing: ['Tilgul ghya, god god bola', 'May your days grow longer, warmer and sweeter from here.', 'The Phadkes']
  }
});
Object.assign(config.demo, {
  gallery: { show: true, title: 'Who you will meet', items: [{ photo: 'asset:pair', caption: 'Mrunal and Sanket, their first Sankranti' }, { photo: 'asset:aai', caption: 'Aai and Baba, chief laddu rollers' }, { photo: 'asset:kids', caption: 'The til-gul delivery team' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  pair: { src: `${LIB}05-couples/couple-young-laughing-a.webp`, alt: 'A sample photograph of a couple' },
  aai: { src: `${LIB}06-seniors/couple-sixties-laughing-a.webp`, alt: 'A sample photograph of parents' },
  kids: { src: `${LIB}32-family-moments/family-siblings-hug.webp`, alt: 'A sample photograph of a brother and sister' }
};
export default config;
