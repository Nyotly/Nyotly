// The look this design had until 2026-12-30T11:38:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { celebrationSchema } from '../../../library/celebration.js';
// Template: The Enchanted Christmas (enchanted-christmas-001) — Christmas collection, Dec 2026.
// Opening: a fir tree in the dark, dressed but not lit; the guest winds the string of lights round it, side to side (own.js). Artwork: lit pieces made by scripts/art/lit.

export const config = {
  id: 'enchanted-christmas-001',
  name: "The Enchanted Christmas",
  occasion: 'christmas',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'christmas', titleSuffix: 'Christmas invitation',

  catalogue: {
    opening: 'moment', opens: 'Wind the lights on', palette: 'festive', style: "Winter wonderland",
    cover: '/img/designs/enchanted-christmas',
    summary: "A Christmas Eve invitation in ivory and evergreen: a tree in the dark, dressed but not lit. Your guest winds the lights round it, side to side, and the star comes down to meet them.",
    formats: ['Invitation website'],
    features: ["Lights to wind round a tree", "A robin who lives in it", "Letter on cut paper", "Days in an advent calendar", "Candles, cake and a parcel at midnight", "Photos in iced gingerbread", "A sledge up the lane", "Stockings for your notes", "The guest’s name in fresh snow", "A plate left out for a visitor"],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/enchanted-christmas-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Gilda+Display&family=Jost:wght@300;400;500;600&display=swap'
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' },
  decor: { cover: [] }, own: true, since: '2026-12-30T10:23:00Z',   // own.js: the opening and the page
  opening: { type: 'own', kicker: 'Dressed, but not lit', sayKick: 'You are invited to', prompt: 'Wind the lights round the tree', label: 'Invitation: light the Christmas tree' },
  music: { mood: 'festive', volume: .35, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  eyebrows: {"countdown": "Until the evening", "events": "The evening", "venue": "Where", "info": "Good to know", "rsvp": "RSVP"},
  assets: {
    jessica: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
    daniel: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man laughing' }
  },

  schema: celebrationSchema({
    cover: { nameLabel: "Celebration (e.g. Christmas Eve)", subtitleLabel: "Line below (e.g. with Daniel & Jessica)", dateLabel: 'Date', timeLabel: 'Start time' },
    defaults: {"cover.heading": "Join us for", "countdown.title": "The tree is lit in", "events.title": "The evening", "events.layout": "spotlight", "events.timer": "none", "venue.title": "Find your way", "info.title": "Good to know", "rsvp.title": "Will you join us?", "closing.title": "Merry Christmas", "invite.blessing": ""} }),

  demo: {
  "cover": {
    "partnerA": "Christmas Eve",
    "partnerB": "",
    "subtitle": "with Daniel & Jessica",
    "heading": "Join us for",
    "message": "An evening of carols, candlelight and a long table by the tree.",
    "date": "2027-12-24",
    "time": "19:00",
    "city": "Mussoorie, Uttarakhand"
  },
  "invite": {
    "show": true,
    "blessing": "",
    "greeting": "Dear friends & family",
    "hosts": "Daniel & Jessica",
    "request": "would love you to join them on Christmas Eve",
    "message": "Come in from the cold. There is a seat for you by the fire."
  },
  "countdown": {
    "show": true,
    "title": "The tree is lit in",
    "style": "classic"
  },
  "events": {
    "show": true,
    "title": "The evening",
    "layout": "spotlight",
    "timer": "none",
    "items": [
      {
        "name": "Carols by the tree",
        "date": "2027-12-24",
        "start": "19:00",
        "end": "",
        "venue": "The drawing room",
        "description": "Mulled cider, carols and the lighting of the last candles.",
        "style": "classic",
        "tone": "auto",
        "dressCode": "Winter whites"
      },
      {
        "name": "Christmas Eve dinner",
        "date": "2027-12-24",
        "start": "20:30",
        "end": "",
        "venue": "The long table",
        "description": "Roast, plum cake and stories from every year.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      },
      {
        "name": "Midnight gifts",
        "date": "2027-12-24",
        "start": "23:45",
        "end": "00:30",
        "venue": "By the fire",
        "description": "We open one present each as the clock strikes twelve.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      }
    ]
  },
  "venue": {
    "show": true,
    "title": "Find your way",
    "showMap": true,
    "locations": [
      {
        "label": "Home",
        "name": "Pinecrest Cottage",
        "address": "Landour, Mussoorie, Uttarakhand",
        "landmark": "",
        "mapsUrl": ""
      }
    ],
    "parking": "",
    "note": "The venue shown here is illustrative."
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
  "gallery": { "show": true, "title": "Iced this morning", "items": [{ "photo": "asset:jessica", "caption": "Jessica, who iced them" }, { "photo": "asset:daniel", "caption": "Daniel, who ate the broken ones" }] },
  "info": {
    "show": true,
    "title": "Good to know",
    "intro": "",
    "items": [
      {
        "icon": "dress",
        "title": "Dress code",
        "text": "Winter whites, velvet and something that sparkles."
      },
      {
        "icon": "gift",
        "title": "Gifts",
        "text": "Bring one small wrapped gift for the exchange (under ₹1,000)."
      },
      {
        "icon": "clock",
        "title": "Timing",
        "text": "Please arrive by 7 pm. The carols begin at quarter past."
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
    "title": "Will you join us?",
    "note": "Please let us know by 20 December.",
    "deadline": "2027-12-20",
    "allowGuestCount": true,
    "maxGuests": 4
  },
  "closing": {
    "show": true,
    "title": "Merry Christmas",
    "message": "Thank you for making our Christmas brighter.",
    "signature": "Daniel & Jessica"
  }
}
};

export default config;
