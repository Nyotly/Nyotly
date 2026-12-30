import { celebrationSchema } from '../../library/celebration.js';
// Template: The Midnight Gala (midnight-gala-nye-001) — New Year’s Eve collection, Dec 2026.
// Opening: an orchestra waiting in a dark ballroom; the guest beats time with the baton and desk by desk it comes in, then the chandelier is lit (own.js). The keyboard at the end plays the tune of
// Auld Lang Syne (traditional, 18th century). Artwork: lit pieces made by scripts/art/lit; the gown and tuxedo are
// from the Nyotly birthday library.

export const config = {
  id: 'midnight-gala-nye-001',
  name: "The Midnight Gala",
  occasion: 'new-years-eve',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'new-years-eve', titleSuffix: 'New Year’s Eve invitation',

  catalogue: {
    opening: 'moment', opens: 'Conduct the orchestra in', palette: 'festive', style: "Formal",
    cover: '/img/designs/midnight-gala-nye',
    summary: "A formal New Year’s Eve gala in midnight blue and champagne: the orchestra is waiting. Your guest beats time with the baton, desk by desk they come in, and the chandelier is lit.",
    formats: ['Invitation website'],
    features: ["An orchestra to conduct", "A gown and a tuxedo, already waltzing", "Letter behind a deco fan", "Days on a champagne tower", "A dance card for every hour", "Photos in a powder compact", "A grand piano, running late", "Cloakroom discs for your notes", "A place card with the guest’s name", "A keyboard that plays you out"],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/midnight-gala-nye-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Poiret+One&family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&display=swap'
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' },
  decor: { cover: [] }, own: true, since: '2026-12-30T04:21:00Z',   // own.js: the opening and the page
  opening: { type: 'own', kicker: 'The orchestra is waiting', sayKick: 'You are invited to', prompt: 'Beat time, side to side', label: 'Invitation: conduct the orchestra' },
  music: { mood: 'elegant', volume: .35, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  eyebrows: {"countdown": "The final hours", "events": "Programme", "venue": "The venue", "info": "Please note", "rsvp": "RSVP"},
  assets: {
    naina: { src: '/assets/nyotly-birthday/04-adults/woman-gold-lace-b.webp', alt: 'A sample photograph of a woman smiling' },
    rishabh: { src: '/assets/nyotly-birthday/04-adults/man-maroon-suit-b.webp', alt: 'A sample photograph of a man in a suit' }
  },

  schema: celebrationSchema({
    cover: { nameLabel: "Event title (e.g. The New Year’s Eve Gala)", subtitleLabel: "Line below (e.g. hosted by Rishabh & Naina)", dateLabel: 'Date', timeLabel: 'Start time' },
    defaults: {"cover.heading": "You are cordially invited to", "countdown.title": "Until the stroke of midnight", "events.title": "Programme of the evening", "events.layout": "spotlight", "events.timer": "none", "venue.title": "The Crystal Ballroom", "info.title": "Please note", "rsvp.title": "The favour of a reply", "closing.title": "A very happy New Year", "invite.blessing": ""} }),

  demo: {
  "cover": {
    "partnerA": "The New Year’s Eve Gala",
    "partnerB": "",
    "subtitle": "hosted by Rishabh & Naina",
    "heading": "You are cordially invited to",
    "message": "Dinner, dancing and the stroke of midnight beneath the chandeliers.",
    "date": "2027-12-31",
    "time": "20:30",
    "city": "Jaipur, Rajasthan"
  },
  "invite": {
    "show": true,
    "blessing": "",
    "greeting": "Ladies & gentlemen",
    "hosts": "Rishabh & Naina (demo)",
    "request": "request the pleasure of your company at the New Year’s Eve Gala",
    "message": "Black tie · Dinner · Dancing until two"
  },
  "countdown": {
    "show": true,
    "title": "Until the stroke of midnight",
    "style": "classic"
  },
  "events": {
    "show": true,
    "title": "Programme of the evening",
    "layout": "spotlight",
    "timer": "none",
    "items": [
      {
        "name": "Reception",
        "date": "2027-12-31",
        "start": "20:30",
        "end": "",
        "venue": "The grand foyer (demo)",
        "description": "A welcome drink and a string quartet.",
        "style": "classic",
        "tone": "auto",
        "dressCode": "Black tie"
      },
      {
        "name": "Gala dinner",
        "date": "2027-12-31",
        "start": "21:30",
        "end": "",
        "venue": "The ballroom (demo)",
        "description": "Dinner beneath the chandeliers.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      },
      {
        "name": "Midnight & dancing",
        "date": "2027-12-31",
        "start": "23:50",
        "end": "02:00",
        "venue": "The ballroom (demo)",
        "description": "The orchestra counts us in — then the dance floor opens.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      }
    ]
  },
  "venue": {
    "show": true,
    "title": "The Crystal Ballroom",
    "showMap": true,
    "locations": [
      {
        "label": "Gala",
        "name": "The Crystal Ballroom (demo venue)",
        "address": "Civil Lines, Jaipur, Rajasthan",
        "landmark": "",
        "mapsUrl": ""
      }
    ],
    "parking": "",
    "note": "The venue in this demo is illustrative."
  },
  "family": {
    "show": false,
    "title": "",
    "blessing": "",
    "brideTitle": "",
    "brideFamily": "",
    "groomTitle": "",
    "groomFamily": "",
    "message": ""
  },
  "gallery": { "show": true, "title": "In the powder compact", "items": [{ "photo": "asset:naina", "caption": "Naina, five minutes before the doors" }, { "photo": "asset:rishabh", "caption": "Rishabh, who cannot waltz" }] },
  "info": {
    "show": true,
    "title": "Please note",
    "intro": "",
    "items": [
      {
        "icon": "dress",
        "title": "Dress code",
        "text": "Black tie. Gowns and tuxedos encouraged."
      },
      {
        "icon": "stay",
        "title": "Stay",
        "text": "Rooms are held at the hotel — mention the gala."
      },
      {
        "icon": "parking",
        "title": "Valet",
        "text": "Valet at the porte-cochère from 8 pm."
      }
    ]
  },
  "contacts": {
    "show": false,
    "title": "",
    "items": []
  },
  "faq": {
    "show": false,
    "title": "",
    "items": []
  },
  "custom": {
    "show": false,
    "items": []
  },
  "stay": {
    "show": false,
    "title": "Stay",
    "hotels": [],
    "shuttles": [],
    "contacts": []
  },
  "rsvp": {
    "show": true,
    "title": "The favour of a reply",
    "note": "Please let us know by 20 December.",
    "deadline": "2027-12-20",
    "allowGuestCount": true,
    "maxGuests": 4
  },
  "closing": {
    "show": true,
    "title": "A very happy New Year",
    "message": "We look forward to welcoming you.",
    "signature": "Rishabh & Naina"
  }
}
};

export default config;
