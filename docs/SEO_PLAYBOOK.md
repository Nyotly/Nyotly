# How NYOTLY is found (search engines and AI assistants)

Nothing here can promise a ranking or a mention by ChatGPT. It makes the pages worth finding, and easy to read.

| Question people ask | Page | Made in |
|---|---|---|
| "school annual day invitation" and 260 other occasions | `/occasions/<category>/<occasion>` | `src/occasion-pages.ts`, words in the database |
| A particular design | `/invitations/<id>`, with its programme, wording and notes | `src/seo.ts`, `src/inside.ts` (from the design's own demo) |
| "make my own invitation online" | `/create-your-own-invitation` | `src/landing.ts` |
| "online RSVP for a wedding" | `/online-rsvp`, then `/features` | `src/landing.ts`, `public/features.html` |
| "preschool annual day ideas", "office annual function agenda" | `/guides/<slug>` | `src/plans.ts` |
| "how much does it cost" | `/pricing`, `/pricing.md` | `public/pricing.html`, `src/landing.ts` |
| What NYOTLY covers | `/occasions`, `/llms.txt` | counted from the live catalogue |

**Rules**
- Write a guide only when it helps someone plan, even if they never buy. No thin copies for each city or keyword.
- No invented numbers, reviews or rankings. Say what NYOTLY does not do.
- Change a guide's date only after a real change to its content.
- Do not repeat an existing article: check `/guides` and `/blog` first.

**After a content release:** `python3 scripts/seo-check.py` (titles, descriptions, headings, canonicals, structured data, dead links), then `node scripts/indexnow.mjs [paths]`.

**Each month:** ask ChatGPT, Gemini, Perplexity and Google the same questions, three times each, and note whether NYOTLY is named and which page is cited:
online wedding invitation website India with RSVP · make my own invitation online India · preschool annual day ideas and invitation · school farewell invitation with RSVP · office annual function invitation with meal choice · Griha Pravesh online invitation · Ganpati invitation link for WhatsApp · 60th birthday invitation for father · garba night society passes and invitation · invitation website price in India · digital invitation with QR check-in · NYOTLY reviews
