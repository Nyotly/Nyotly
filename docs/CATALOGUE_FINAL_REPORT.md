# NYOTLY occasion catalogue: final report

23 December 2026. Written for the owner; numbers come from the live database, the tests and the review files in `docs/reviews/`.

## Verdict

**Partially complete against the original list; complete against the agreed plan.** On 22 December the owner decided to make the 25 most useful of the remaining designs and leave 61 occasions for later (`catalogue/NEXT.md`). Everything in that plan is built, reviewed and published.

## Statistics

- 281 designs live (48 before this work, 233 made for it). Target if every listing is ever made: 342.
- 338 listings in 15 categories. 277 have a live design, 61 are kept for later.
- Existing invitations, addresses, product ids and orders were kept. Orders are unchanged at 5.

## By category

| Category | Listings | Had a design before | New designs needed | Built | Live now | Still to do |
|---|---|---|---|---|---|---|
| wedding | 19 | 3 | 16 | 16 | 19 | 0 |
| birthday | 17 | 4 | 13 | 13 | 17 | 0 |
| puja | 36 | 5 | 31 | 31 | 36 | 0 |
| festivals | 33 | 5 | 28 | 28 | 33 | 0 |
| baby | 23 | 15 | 8 | 8 | 23 | 0 |
| education | 40 | 0 | 40 | 40 | 40 | 0 |
| housewarming | 15 | 4 | 11 | 11 | 15 | 0 |
| corporate | 29 | 0 | 29 | 29 | 29 | 0 |
| parties | 24 | 2 | 22 | 22 | 24 | 0 |
| entertainment | 22 | 0 | 22 | 10 | 10 | 12 |
| achievements | 16 | 3 | 13 | 3 | 6 | 10 |
| community | 15 | 0 | 15 | 2 | 2 | 13 |
| seasonal | 19 | 3 | 16 | 6 | 9 | 10 |
| religions-international | 17 | 0 | 17 | 9 | 9 | 8 |
| personal | 13 | 0 | 13 | 5 | 5 | 8 |
| **Total** | 338 | 44 | 294 | 233 | 277 | 61 |

## Quality

- Every new design was scored by an independent reviewer (a separate agent, not a person) after its fixes: averages between 92.4 and 94.0 out of 100 per review, no design on hold. Lowest design: First Curl (first haircut), 89.
- Checked for each design: price, preview, builder, wording, links, pictures, overflow at 360 px on the local site before release and again on nyotly.com after it.
- Automatic duplicate check: no two designs share a name, a summary or an opening line. It caught two repeated names, which were changed.
- Not tested: a real iPhone, and a real payment. No customer payment or order was used in testing.

## Culture and faith

Reviewed from web sources and the reviewer's knowledge, not by community readers. People to ask before relying on them heavily:

- Anand Karaj: a granthi, on the petals laid around the palki sahib.
- Nikah and walima: a family or imam, on the wording and the Bismillah.
- Buddhist wedding: a Navayana family, on the order of garlands. Jain wedding: a Jain family, on the order of steps.
- Baptism, church and Christian wedding: a priest, on the wording.
- Native readers for Punjabi, Tamil, Bengali, Malayalam, Odia, Assamese, Khasi, Gujarati, Marwari and Kannada lines.
- Dates that differ by almanac: Lohri (13 or 14 January), Holika Dahan and Hartalika Teej timings.

## Search and speed

- Every category and every occasion with a live design has its own page, title, description, introduction and breadcrumbs, and is in the sitemap. Occasions without a design are kept out of search until they have one. No ranking claims are made.
- Category pages show every design made for their occasions, also when it is filed elsewhere (nikah appears under weddings and faith ceremonies).
- The browse page shows 24 designs at a time; with 281 designs it loads about 600 KB (uncompressed, phone size).
- Fixed on the way: on occasion pages the phone's bottom menu had a see-through hole beside Home.

## Prices

₹999 for the full marriage ceremonies (including nikah, Anand Karaj, church, Christian, Buddhist, Jain and interfaith weddings, wedding functions and reception). ₹499 for everything else, including walima, engagement, sangeet and save the date. This split is a working decision for the owner to confirm.

## GitHub

Repository Nyotly/Nyotly, released to `main` through the usual Cloudflare deployment. No force push, no destructive database change.

## Skills and agents used

The project's own `nyotly-invitation` playbook, designer agents in batches of 5 or 6 designs, and separate reviewer agents.

## Left for later

- **entertainment** (12): Comedy Show, Poetry Evening, Cultural Performance, Food Festival, Mocktail Event, Restaurant Special Event, Celebrity Meet & Greet, Influencer Meet-up, Fitness Event, Yoga Retreat, Wellness Workshop, Marathon & Charity Run
- **achievements** (10): Degree Completion, Academic Achievement, Scholarship Celebration, Job Promotion Celebration, New Job Celebration, Professional Certification, Business Achievement, Sports Achievement, Competition Winner Celebration, Art Launch
- **community** (13): Charity Gala, Fundraising Event, Charity Dinner, NGO Event, Community Gathering, Cultural Association Event, Residential Society Meeting, Community Festival, Awareness Campaign, Volunteer Appreciation, Social Welfare Event, Religious Community Gathering, Public Meeting
- **seasonal** (10): Easter, Thanksgiving, St. Patrick’s Day, Lunar New Year, Mid-Autumn Festival, Hanukkah, Oktoberfest, Carnival, Spring Festival, Summer Celebration
- **religions-international** (8): Aqiqah, Islamic Naming Ceremony, Christening, First Holy Communion, Confirmation, Bar Mitzvah, Bat Mitzvah, Jewish Wedding
- **personal** (8): Personal Announcement, Special Dinner, Surprise Celebration, Reunion Announcement, Long-distance Reunion, Friendship Celebration, Pet Adoption Celebration, Celebration of Life

Then: PDF and video invitations, to be discussed with the owner.
