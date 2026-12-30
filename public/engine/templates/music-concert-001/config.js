import { design } from '../../kit.js';
// Concert: a cold amp and a loose lead. The guest pushes the jack in; there is a hum, a crack, and the hill lights up red and violet (own.js). Band and venue are invented.
// Artwork: lit amp, jack, stomp box and plectrums made by scripts/art/lit/halla.py. No fixed date in the year. Sample date Saturday, 20 November 2027, Shillong.
export const config = design({
  id: 'music-concert-001', name: 'Six Beams', occasion: 'entertainment', for: ['music-concert'], titleSuffix: 'Concert invitation',
  words: { name: 'Concert or artist name', sub: 'Line below (e.g. the band and the tour)', date: 'Concert date', time: 'Show starts at' },
  card: { opens: 'Plug in the guitar lead', style: 'Modern', palette: 'dark',
    summary: 'A concert invitation: a cold amp and a loose red lead. Your guest pushes the jack in, there is a hum and a crack, and the whole hill lights up red and violet.',
    features: ['A lead to plug in', 'A pine forest that moves to the music', 'Your words on a tour T-shirt', 'Days on a stomp box', 'A gate, a tin roof in the rain, a microphone', 'Photos under drum skins', 'The band’s van on a hill road', 'Plectrums for your notes', 'A flight case with the guest’s name', 'A field of small lights'] },
  fonts: ['Saira Extra Condensed:wght@700;800;900', 'Saira Semi Condensed:wght@400;500;600;700'],
  palette: { black: '#09060F', violet: '#7A3CFF', red: '#FF2B3D', haze: '#2A1160', white: '#F6F2FF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T08:39:00Z',
  opening: { kicker: 'It is very quiet', sayKick: 'Live in concert', prompt: 'Plug it in', label: 'Invitation: concert' },
  music: { mood: 'festive', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'First chord in', events: 'Running order', venue: 'The venue', info: 'Before you come', rsvp: 'Claim your spot' },
  demo: {
    cover: { partnerA: 'Electric Pines', subtitle: 'The Umiam Line, live in Shillong', heading: 'One night. Two hours. No playback.', message: 'Eleven years of songs written in the rain, played loud on one cold night.', date: '2027-11-20', time: '18:30', city: 'Shillong, Meghalaya' },
    invite: { greeting: 'To everyone who sang along', hosts: 'The Umiam Line and Pinecone Live', request: 'invite you to stand in front of the speakers for', message: 'Banri Lyngdoh on vocals and guitar, Kyrmen Marbaniang on bass, Wanphai Nongrum on drums. The Laitumkhrah choir joins for the last three songs.' },
    events: [['Gates open', '16:30', '18:15', 'Come early for momos, jadoh and the front rail.'], ['Opening act: Tin Roof', '18:30', '19:15', 'Four college friends from Jowai and their first big stage.'], ['The Umiam Line', '19:45', '21:45', 'The full set, with the new record played from first song to last.', 'Warm layers. It drops to 8°C']],
    venue: ['Pinewood Arena Ground', 'Polo Hills, Shillong, Meghalaya', 'Gate 2 for guests with this invitation'],
    info: [['info', 'Your pass', 'Show your RSVP message and a photo ID at Gate 2.'], ['essentials', 'Leave at home', 'Big bags, glass bottles, drones and umbrellas.'], ['accessible', 'Step-free view', 'A raised deck beside the sound desk. Ask any volunteer.'], ['transport', 'Going home', 'Shared cabs to Police Bazar run until 11 PM.']],
    rsvp: 'Tell us how many of you are coming. We hold your places until 6 PM.', deadline: '2027-11-15', closing: ['See you at the rail', 'Rest your voice this week. You will need it on Saturday.', 'The Umiam Line']
  }
});
config.demo.gallery = { show: true, title: 'On stage', items: [{ photo: 'asset:banri', caption: 'Vocals and guitar, no set list' }, { photo: 'asset:wanphai', caption: 'Drums, breaks four sticks a night' }] };
config.assets = {
  banri: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man laughing' },
  wanphai: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' }
};
export default config;
