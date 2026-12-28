import { celebrationSchema } from '../../library/celebration.js';
// Make a Wish: five candles to blow out, then a bare cake to ice, an evening found by cutting, candles that come back and a last slice with the guest's name on it.

const LIB = '/assets/nyotly-birthday/';

export const config = {
  id: 'make-a-wish-birthday-001',
  name: "Make a Wish",
  occasion: 'birthday',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'birthday', titleSuffix: "Birthday invitation",

  catalogue: {
    opening: 'moment', opens: 'Sweep across five candles to blow them out', palette: 'pastel', style: 'Playful',
    cover: '/img/designs/make-a-wish',
    summary: 'A birthday in a kitchen: blow out five candles, ice a bare cake with a finger, cut into the evening, and claim the last slice.',
    formats: ['Invitation website'],
    features: ['Candles guests blow out by hand', 'A cake to ice with a finger', 'The evening inside cakes that cut open', 'Birthday star as the cake topper', 'Candles that count the days and relight', 'Photographs in a muffin tin', 'Oven timer for directions', 'Notes on the fridge door', 'Your name on the last slice', 'Background music'],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/make-a-wish-birthday-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Chewy&family=Nunito:wght@600;700;800;900&display=swap'
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' },
  own: true, since: '2026-12-28T09:00:00Z', first: '2026-12-25T21:08:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Make a wish', sayKick: 'Come and celebrate', prompt: 'Sweep across to blow them out', label: 'Invitation: blow out the birthday candles' },
  music: { mood: 'cheerful', optIn: true, volume: .32, fadeInMs: 2500 },

  sectionOrder: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: {"countdown": "The candles are lit in", "events": "The party", "venue": "Where", "info": "Good to know", "rsvp": "RSVP"},
  assets: {
    resham: { src: `${LIB}04-adults/woman-floral-top-c.webp`, alt: 'A sample portrait' },
    blow: { src: `${LIB}23-birthday-moments/moment-candle-blowing.webp`, alt: 'Blowing out the candles' },
    cake: { src: `${LIB}23-birthday-moments/moment-cake-cutting.webp`, alt: 'A cake being cut' },
    pop: { src: `${LIB}23-birthday-moments/moment-confetti-poppers.webp`, alt: 'Friends with confetti' },
    gift: { src: `${LIB}23-birthday-moments/moment-gift-opening.webp`, alt: 'A present being opened' }
  },

  schema: celebrationSchema({
    cover: { nameLabel: "Birthday star’s name", subtitleLabel: "Line below the name (e.g. turns 30)", dateLabel: 'Date', timeLabel: 'Start time' },
    defaults: {"cover.heading": "You’re invited to", "countdown.title": "Until the party", "events.title": "How the evening goes", "events.layout": "spotlight", "events.timer": "none", "venue.title": "Find the party", "info.title": "Good to know", "rsvp.title": "Will you be there?", "closing.title": "Thank you for coming!", "invite.blessing": ""} }),

  demo: {
  "cover": {
    "partnerA": "Resham",
    "partnerB": "",
    "subtitle": "turns 30",
    "heading": "You’re invited to",
    "message": "Cake, music, silly games and everyone she loves in one room.",
    "date": "2027-02-14",
    "time": "19:30",
    "city": "Pune, Maharashtra"
  },
  "invite": {
    "show": true,
    "blessing": "",
    "greeting": "Hello, lovely people",
    "hosts": "Sandeep (demo)",
    "request": "is throwing a surprise-not-surprise party for Resham’s 30th",
    "message": "Bring your best wishes and your dancing shoes."
  },
  "countdown": {
    "show": true,
    "title": "Until the party",
    "style": "classic"
  },
  "events": {
    "show": true,
    "title": "How the evening goes",
    "layout": "spotlight",
    "timer": "none",
    "items": [
      {
        "name": "Welcome drinks",
        "date": "2027-02-14",
        "start": "19:30",
        "end": "",
        "venue": "The garden (demo)",
        "description": "Mocktails, music and a photo wall.",
        "style": "classic",
        "tone": "auto",
        "dressCode": "Pastels"
      },
      {
        "name": "Games & toasts",
        "date": "2027-02-14",
        "start": "20:30",
        "end": "",
        "venue": "The garden (demo)",
        "description": "Silly games, sweet speeches.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      },
      {
        "name": "Cake & dinner",
        "date": "2027-02-14",
        "start": "21:30",
        "end": "23:30",
        "venue": "The garden (demo)",
        "description": "Thirty candles, one big wish, then dinner.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      }
    ]
  },
  "venue": {
    "show": true,
    "title": "Find the party",
    "showMap": true,
    "locations": [
      {
        "label": "Party",
        "name": "The Frangipani Garden (demo venue)",
        "address": "Koregaon Park, Pune, Maharashtra",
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
  "star": { "show": true, "title": "On top of the cake", "photo": "asset:resham", "line": "Tap her. She dances.", "text": "", "facts": [{ "k": "Always eats first", "v": "The icing" }, { "k": "Never shares", "v": "The corner piece" }, { "k": "Secret ingredient", "v": "More butter" }] },
  "gallery": {
    "show": true,
    "title": "Fresh from the oven",
    "items": [{ "photo": "asset:blow", "caption": "Practice, last year" }, { "photo": "asset:cake", "caption": "She cuts it crooked" }, { "photo": "asset:pop", "caption": "We cleaned for a week" }, { "photo": "asset:gift", "caption": "It was socks. She cried" }]
  },
  "info": {
    "show": true,
    "title": "Good to know",
    "intro": "",
    "items": [
      {
        "icon": "dress",
        "title": "Dress code",
        "text": "Anything pastel — peach, mint or butter yellow."
      },
      {
        "icon": "gift",
        "title": "Gifts",
        "text": "Your company is the gift. If you insist — books!"
      },
      {
        "icon": "parking",
        "title": "Parking",
        "text": "Street parking along the lane; valet from 7 pm."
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
    "title": "Will you be there?",
    "note": "Please let us know a week before.",
    "deadline": "",
    "allowGuestCount": true,
    "maxGuests": 5
  },
  "closing": {
    "show": true,
    "title": "Thank you for coming!",
    "message": "Here’s to another trip around the sun.",
    "signature": "Sandeep & Resham"
  }
}
};

export default config;
