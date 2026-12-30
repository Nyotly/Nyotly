import { celebrationSchema } from '../../library/celebration.js';
// Template: The Golden Christmas Soirée (soiree-christmas-001) — Christmas collection, Dec 2026.
// Opening: a clear glass bauble on a thread above a bowl of gold; the guest lowers it in and lets it rise, gilded (own.js). Artwork: lit pieces made by scripts/art/lit.

export const config = {
  id: 'soiree-christmas-001',
  name: "The Golden Christmas Soirée",
  occasion: 'christmas',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'christmas', titleSuffix: 'Christmas invitation',

  catalogue: {
    opening: 'moment', opens: 'Dip the bauble in gold', palette: 'festive', style: "Contemporary",
    cover: '/img/designs/soiree-christmas',
    summary: "A Christmas party in emerald and champagne: a clear glass bauble on a thread, and a bowl of gold. Your guest lowers it in, lets it rise, and it comes up gilded.",
    formats: ['Invitation website'],
    features: ["A bauble to dip in gold", "Five baubles that keep time", "Letter shaped like an ornament", "Days cut into an emerald", "A glass, a table and a trumpet", "Photos under gold leaf", "A drive over the sea bridge", "Golden pears for your notes", "A satin ribbon with the guest’s name", "A box of chocolates"],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/soiree-christmas-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Italiana&family=Outfit:wght@300;400;500;600&display=swap'
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' },
  decor: { cover: [] }, own: true, since: '2026-12-25T20:50:00Z',   // own.js: the opening and the page
  opening: { type: 'own', kicker: 'It is still plain glass', sayKick: 'You are invited to', prompt: 'Lower the bauble into the gold', label: 'Invitation: dip the bauble in gold' },
  music: { mood: 'elegant', volume: .35, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  eyebrows: {"countdown": "Doors open in", "events": "The evening", "venue": "The venue", "info": "Good to know", "rsvp": "RSVP"},
  assets: {
    tanya: { src: '/assets/nyotly-birthday/04-adults/woman-gold-lace-b.webp', alt: 'A sample photograph of a woman smiling' },
    kunal: { src: '/assets/nyotly-birthday/04-adults/man-navy-suit-a.webp', alt: 'A sample photograph of a man in a suit' }
  },

  schema: celebrationSchema({
    cover: { nameLabel: "Party title (e.g. The Christmas Soirée)", subtitleLabel: "Line below (e.g. Kunal & Tanya invite you)", dateLabel: 'Date', timeLabel: 'Start time' },
    defaults: {"cover.heading": "Champagne, dinner and dancing", "countdown.title": "Until the soirée", "events.title": "The evening", "events.layout": "spotlight", "events.timer": "none", "venue.title": "The Emerald Room", "info.title": "Good to know", "rsvp.title": "Will you join us?", "closing.title": "Here’s to the season", "invite.blessing": ""} }),

  demo: {
  "cover": {
    "partnerA": "The Christmas Soirée",
    "partnerB": "",
    "subtitle": "Kunal & Tanya invite you",
    "heading": "Champagne, dinner and dancing",
    "message": "An evening in emerald and gold. Dress to shine.",
    "date": "2027-12-26",
    "time": "20:00",
    "city": "Bandra, Mumbai"
  },
  "invite": {
    "show": true,
    "blessing": "",
    "greeting": "Darling friends",
    "hosts": "Kunal & Tanya",
    "request": "invite you to a Christmas soirée",
    "message": "Champagne, dinner and dancing. Dress in emerald and gold."
  },
  "countdown": {
    "show": true,
    "title": "Until the soirée",
    "style": "classic"
  },
  "events": {
    "show": true,
    "title": "The evening",
    "layout": "spotlight",
    "timer": "none",
    "items": [
      {
        "name": "Champagne reception",
        "date": "2027-12-26",
        "start": "20:00",
        "end": "",
        "venue": "The terrace",
        "description": "Bubbles, canapés and a string quartet.",
        "style": "classic",
        "tone": "auto",
        "dressCode": "Emerald & gold"
      },
      {
        "name": "Dinner",
        "date": "2027-12-26",
        "start": "21:00",
        "end": "",
        "venue": "The salon",
        "description": "A long table under a canopy of ornaments.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      },
      {
        "name": "Dancing",
        "date": "2027-12-26",
        "start": "22:30",
        "end": "01:00",
        "venue": "The salon",
        "description": "The band plays until one.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      }
    ]
  },
  "venue": {
    "show": true,
    "title": "The Emerald Room",
    "showMap": true,
    "locations": [
      {
        "label": "Party",
        "name": "The Emerald Room",
        "address": "Bandstand, Bandra West, Mumbai",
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
  "gallery": { "show": true, "title": "Under gold leaf", "items": [{ "photo": "asset:tanya", "caption": "Tanya, already in gold" }, { "photo": "asset:kunal", "caption": "Kunal, who chose the music" }] },
  "info": {
    "show": true,
    "title": "Good to know",
    "intro": "",
    "items": [
      {
        "icon": "dress",
        "title": "Dress code",
        "text": "Cocktail. Emerald, gold or black."
      },
      {
        "icon": "parking",
        "title": "Valet",
        "text": "Valet parking at the entrance."
      },
      {
        "icon": "gift",
        "title": "Gifts",
        "text": "Your company is the gift."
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
    "title": "Here’s to the season",
    "message": "See you under the ornaments.",
    "signature": "Kunal & Tanya"
  }
}
};

export default config;
