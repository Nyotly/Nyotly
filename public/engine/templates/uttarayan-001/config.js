import { design } from '../../kit.js';
// Uttarayan in Ahmedabad: the whole old city is on its terraces. The guest pulls the string down; our kite climbs from the
// parapet, crosses the string of a violet kite and cuts it. "Kai po che!" is what the terrace shouts when a string is cut.
// Cut-paper style, because kites are paper. Shaking minarets, carved pol houses, the tree jaali of the old city and the evening
// tukkal lanterns are the local details. Different from patang-birthday-001 (one child's kite, no city, no cut).
// Art: scripts/art/d_uttarayan.py. Uttarayan in Gujarat is kept on 14 January every year (Thursday in 2027), Vasi Uttarayan on the 15th.
export const config = design({
  id: 'uttarayan-001', name: 'Kai Po Che', occasion: 'festivals', for: ['uttarayan'], titleSuffix: 'Uttarayan invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you to our terrace)', date: 'Uttarayan date', time: 'Terrace opens at' },
  card: { opens: 'Climb four floors to the kites', style: 'Playful', palette: 'light',
    summary: 'Guests climb an old Ahmedabad house, floor by floor, until the terrace opens on a sky full of kites. They can cut a kite, turn up the loudspeakers, change the light over the roofs and hang lanterns at the end.',
    features: ['A pol house to climb', 'A sky of kites to cut', 'Loudspeakers that shake the page', 'One roof in four lights', 'A sun in dark glasses', 'Photographs flown as kites', 'A walk through the lanes', 'Chalk notes on the terrace wall', 'A paper cap with your guest’s name', 'Lanterns to hang', 'Venue with Google Maps', 'RSVP with guest count'] },
  fonts: ['Mogra', 'Mukta Vaani:wght@400;500;600;700'],
  palette: { sky: '#EAF6FB', blue: '#125390', kite: '#E63B2E', marigold: '#FFC21F', manja: '#F0569B' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-29T12:24:00Z',
  live: true,
  opening: { kickerHi: 'ઉત્તરાયણની શુભકામનાઓ', kickerLang: 'gu', kicker: 'Uttarayan', sayKick: 'Fly from the terrace of', prompt: 'Tap to climb the stairs', label: 'Invitation: Uttarayan on our terrace' },
  music: { mood: 'cheerful' },
  titles: { countdown: 'First kite goes up in', events: 'On the terrace', venue: 'Which terrace?', info: 'Before you climb up', rsvp: 'Are you on our side?' },
  demo: {
    cover: { partnerA: 'The Parikhs of Khadia', subtitle: 'invite you up to their terrace', heading: 'Uttarayan 2027', message: 'Four hundred kites, two loudspeakers and one very serious grandfather on the firki. Come and take his side.', date: '2027-01-14', time: '09:00', city: 'Ahmedabad, Gujarat' },
    invite: { blessing: 'જય શ્રી કૃષ્ણ', greeting: 'Dear friends, cousins and rivals', hosts: 'Zankhana & Mehul Parikh (demo)', request: 'invite you to spend Uttarayan on our roof', message: 'Our family has flown from this terrace since 1962. There is a kite with your name on it. If somebody cuts it, there are more.' },
    events: [['First wind', '09:00', '12:30', 'Tea, chikki, bor and sugarcane while the sky fills up.', 'Bright cotton, cap and sunglasses'], ['Undhiyu lunch', '12:30', '14:30', 'Hot undhiyu, puri and jalebi, eaten in turns so nobody leaves the firki.'], ['Tukkal evening', '19:00', '20:30', 'The kites are down and the birds are home. Paper lanterns with small LED lights go up along the parapet.'], ['Vasi Uttarayan', '09:00', '13:00', 'One more morning for everyone who still has kites left.', '', '2027-01-15']],
    venue: ['Parikh ni Haveli (demo)', 'Desai ni Pol, Khadia, Ahmedabad, Gujarat', 'Blue door, then four floors up (demo)'],
    info: [['gift', 'Kites', 'Kites and firkis are ready. Bring only your luck.'], ['info', 'Safe string', 'Plain cotton string only. No glass-coated manja and no nylon, please.'], ['weather', 'Birds first', 'We fly only between 9 and 5. Early morning and dusk belong to the birds.'], ['parking', 'Parking', 'Leave the car at Raipur Gate. The pol is for feet.']],
    rsvp: 'Tell us how many are coming. We are counting puris and kites.', deadline: '2027-01-11', closing: ['See you on the roof', 'Bring a loud voice. You will need it when we cut the first one.', 'The Parikhs']
  }
});
Object.assign(config.demo, {
  gallery: { show: true, title: 'Team Parikh', items: [{ photo: 'asset:dada', caption: 'Dada, forty years on the firki' }, { photo: 'asset:pair', caption: 'Zankhana and Mehul, who never agree on a kite' }, { photo: 'asset:kids', caption: 'The lookouts' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  dada: { src: `${LIB}06-seniors/couple-seniors-laughing-b.webp`, alt: 'A sample photograph of grandparents' },
  pair: { src: `${LIB}05-couples/couple-young-laughing-a.webp`, alt: 'A sample photograph of a couple' },
  kids: { src: `${LIB}32-family-moments/family-siblings-hug.webp`, alt: 'A sample photograph of a brother and sister' }
};
export default config;
