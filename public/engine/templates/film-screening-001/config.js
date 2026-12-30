import { design } from '../../kit.js';
// Film screening: a projector that has not been threaded. The guest takes the loose end of the film across to the empty reel; the reels turn, three, two, one, and the title is on the screen (own.js). Cinema, club and films are invented.
// Artwork: lit pieces made by scripts/art/lit/reel.py, with the owner's curtains, clapper and popcorn. Demo date: Saturday 17 July 2027.
export const config = design({
  id: 'film-screening-001', name: 'Single Screen', occasion: 'entertainment', for: ['film-screening'], titleSuffix: 'Film screening invitation',
  words: { name: 'Film or festival name', sub: 'Line below (e.g. four short films)', date: 'Date of the screening', time: 'First show' },
  card: { opens: 'Thread the film', style: 'Luxury', palette: 'dark',
    summary: 'A film screening invitation: a projector waits with its film loose. Your guest threads it across to the empty reel, the countdown runs, and the title lights up the screen.',
    features: ['A film to thread', 'A popcorn tub in a lit hall', 'An invitation like a silent-film title', 'Days on a countdown leader', 'Bulb-lit boards for every show', 'Photos on a strip of film', 'A tram in the rain', 'Film cans for your notes', 'A cinema seat with the guest’s name', 'An iris that closes and opens'] },
  fonts: ['Limelight', 'Josefin Sans:wght@400;500;600;700'],
  palette: { teal: '#0A3C44', coral: '#E8604C', screen: '#FFF3E2', bulb: '#F5B84B', ink: '#1D2430' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T06:47:00Z',
  opening: { kicker: 'The hall is waiting', sayKick: 'Coming to the big screen', prompt: 'Thread the film', label: 'Invitation to a film screening' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'First reel in', events: 'The shows', venue: 'The cinema', info: 'At the counter', rsvp: 'Shall we keep your seat?', closing: 'See you in the dark' },
  demo: {
    cover: { partnerA: 'Monsoon Reel', subtitle: 'Four short films in one evening', heading: 'Rainlight Film Club (demo) presents', message: 'New films from four first-time directors, shown the old way, on one big screen.', date: '2027-07-17', time: '18:30', city: 'Kolkata, West Bengal' },
    invite: { blessing: '', greeting: 'Dear film lover', hosts: 'Rainlight Film Club (demo)', request: 'invites you to', message: 'Leave the phone in your pocket, shake off your umbrella and sit with two hundred strangers who came for the same story.' },
    events: [['Doors and chai', '18:00', '18:30', 'Pick your seat, then tea and singara in the lobby.'], ['First half: two films', '18:30', '19:35', 'The Last Tram Home and Umbrella Number Nine.'], ['Interval', '19:35', '19:55', 'Fish fry, popcorn and arguments about the ending.'], ['Second half: two films', '19:55', '21:15', 'Then the four directors take your questions on stage.']],
    venue: ['Nilima Talkies (demo)', 'Bhowanipore, Kolkata, West Bengal', 'Five minutes from the metro (demo)'],
    info: [['info', 'Languages', 'Bengali and Hindi, with English subtitles.'], ['kids', 'Age', 'Suitable for ages twelve and above.'], ['weather', 'Rain', 'Umbrella stand and dry mats at the door.'], ['parking', 'Getting here', 'Metro is easiest. Street parking is limited.']],
    rsvp: 'Tell us how many seats to hold. Entry is free with this invitation.', deadline: '2027-07-14', closing: ['See you in the dark', 'Stay for the last credit. Someone’s mother is waiting to clap.', 'Rainlight Film Club']
  }
});
config.demo.gallery = { show: true, title: 'In the credits', items: [{ photo: 'asset:ruma', caption: 'Ruma, first film, no nerves at all' }, { photo: 'asset:anik', caption: 'Anik, who always sits in the third row' }] };
config.assets = {
  ruma: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman smiling' },
  anik: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
