# NYOTLY — Content Cluster Roadmap (invitation management)

19 Dec 2026. Hub page: `/manage-digital-invitations`. The Journal (`/blog`) already has 30 published articles; **most of the ten proposed topics already exist**. Writing them again would create duplicate pages that compete with each other, so the plan is to strengthen and link what exists, and add only the gaps.

## The ten proposed topics against the live Journal

| # | Proposed article | Already on the site? | Action |
|---|---|---|---|
| 1 | How to Manage Wedding Invitations Online | Partly: *How to Create a Beautiful Online Wedding Invitation*, *The Complete Guide to Digital Wedding Invitations in India* | **New, narrow article** on the *after sending* part (tracking, follow-ups, updates, the day). Links hub ↔ article |
| 2 | How to Create and Manage a Wedding Guest List | Yes: *Wedding Guest List Management: A Practical System* (`/blog/wedding-guest-list-management`) | Refresh: add a short “Doing this in NYOTLY” box linking `#guest-list` |
| 3 | Wedding RSVP Management: A Complete Guide | Yes: *The Complete Guide to Wedding RSVP Management* (`/blog/wedding-rsvp-management-guide`) | Refresh: link `#rsvp` and `#functions`; check wording matches the matrix |
| 4 | How Personalised Wedding Invitation Links Work | Yes: *How to Manage Wedding Guests with Personalised Invitation Links* (`/blog/personalised-guest-invitation-links`) | Refresh: link `#guest-links`; add the general-vs-personal table idea |
| 5 | How to Track Wedding Invitation Responses | Mostly: *How to Collect Wedding RSVPs Online* covers follow-ups | **New article**, angle: what “opened”, “visits” and “unique visitors” really mean, and how to follow up politely (links `#engagement`) |
| 6 | How to Manage Multiple Wedding Functions | Yes: *How to Plan Multiple Wedding Functions Without Confusing Guests* | Refresh: add function-wise RSVP and per-function check-in, linking `#functions` |
| 7 | Digital Wedding Invitations vs Traditional Invitations | Yes: *Digital Wedding Invitations vs Traditional Wedding Cards* | No new article. Add one paragraph on guest management |
| 8 | How to Organise Guest Responses for a Wedding | Overlaps 3 and 5 | **Do not write.** Fold into 3 (catering counts, meals) |
| 9 | How to Share Wedding Invitations on WhatsApp | Yes: *How to Share Your Wedding Invitation on WhatsApp* | Refresh: personal links + “WhatsApp opens with the message ready; you press send” |
| 10 | A Complete Guide to Managing a Digital Invitation | Overlaps 1 | **Merge with 1** into one new article |

## Gaps worth new articles (in order)

| Order | Working title | Target query (unverified volume) | Why |
|---|---|---|---|
| 1 | After You Send the Invitation: Managing Guests, Replies and Changes | manage wedding invitations online | The one stage no existing article covers end to end |
| 2 | Opened, Visited, Replied: How to Read Your Invitation’s Responses | wedding invitation tracking | Explains counts honestly; strong AI-answer material |
| 3 | Event-Day Check-In for Indian Weddings: QR Passes, Codes and Helpers | wedding guest check-in QR | NYOTLY genuinely supports it; few India-specific answers rank |
| 4 | Meal Counts and Dietary Needs: Giving Your Caterer a Final Number | wedding caterer headcount / meal RSVP | Practical; uses meal options and catering report |
| 5 | Griha Pravesh and Puja Guest Lists: A Simpler System for Home Celebrations | housewarming guest list | Extends management beyond weddings |

## Every article must

- Answer the query in the first two sentences.
- Give practical steps that work with any tool, then one short, clearly marked “How NYOTLY helps” box linking the hub section.
- Use original examples (fictional names, marked as examples).
- End with 3–5 FAQs (no `FAQPage` markup needed on articles that already use `BlogPosting`).
- Have its own title and description, `BlogPosting` and breadcrumb data (the Journal already adds these), author and publication date.
- Contain no figures, reviews or claims that are not verifiable; feature mentions follow `NYOTLY_FEATURE_MARKETING_MATRIX.md`.

## Publishing roadmap

| When | What |
|---|---|
| Week 1 after the page goes live | Refresh articles 2, 3, 4, 6 and 9 above (links + one accurate box each). Small, safe edits in the Journal CMS |
| Week 2 | New article 1 |
| Week 4 | New article 2 |
| Week 6 | New article 3 |
| Week 8 | New articles 4 and 5, then review Search Console before planning more |

One article at a time, reviewed by the owner before publishing. No batch of weak articles.

## Who does it

Journal articles live in the database (Journal CMS in the admin Command Centre), not in the repository. This work changed no articles. Drafts can be prepared as documents for the owner to paste into the CMS, or written directly once database access is set up.
