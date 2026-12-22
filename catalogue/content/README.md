# Website text for occasions
One file per category: `catalogue/content/<category slug>.md`. `scripts/catalogue-sql.py` turns these files into the database migration.
Read `catalogue/master.txt` for the exact names and slugs. Write an entry for EVERY line of the category except lines with `>` (shared with another category). Lines with `=` need an entry too.

```
# <category slug>
name: Weddings & Relationships
title: ≤ 60 characters, ends with " · NYOTLY"
desc: 110 to 155 characters, plain sentence with a reason to open the page
h1: ≤ 45 characters
blurb: ≤ 150 characters, one sentence shown under the name
intro: 2 short paragraphs (90 to 140 words in all), separated by " || "

## <slug>
name: Annaprashan
aliases: Mukhe Bhaat; Bhaatkhulai            (real alternative names or spellings only; may be empty)
title: Annaprashan Invitation with RSVP · NYOTLY       (≤ 60 characters, unique, natural)
desc: 110 to 155 characters, unique
h1: Annaprashan Invitations                (≤ 45 characters)
blurb: one sentence, ≤ 150 characters: what this occasion is
intro: 2 short paragraphs, 70 to 110 words in all, separated by " || "
tips: three things worth putting on this invitation, separated by "; " (each 4 to 14 words, specific to the occasion)
region: india | north | south | east | west | punjab | … (one or more, comma) or global
religion: hindu | muslim | christian | sikh | jain | buddhist | jewish | any
audience: family | friends | parents | students | colleagues | clients | community | faith | public (one or two)
season: any | month name(s) in small letters, when the date is seasonal
related: 3 or 4 slugs from master.txt that a visitor would really want next
```

Rules
- Original, useful, specific. Paragraph 1: what the occasion is and who hosts it. Paragraph 2: how an online invitation helps with THIS occasion (real NYOTLY features only: interactive opening, date and countdown, programme with several functions, Google Maps directions, RSVP with guest count, photos, music, one link for WhatsApp, edit after sharing). Never the same sentence twice across entries; a reader who opens five pages must not feel a template.
- Facts must be correct. Search the web when unsure (dates, spellings, customs). Dates that move every year: say so ("the date follows the moon"), do not give a year. Respect regional differences ("in many Bengali homes…").
- No invented numbers, ratings, reviews, quotes, scripture or superlatives ("best", "number one"). No prices in text. Do not name other companies.
- Simple English, short sentences, British/Indian spelling. No em dashes. Brand is written NYOTLY.
- Gender reveal: in India it is illegal to reveal the sex of an unborn baby (PCPNDT Act); describe it as a party held after the birth.
- School, corporate and charity pages speak to the organiser. Memorial pages are quiet and kind.
