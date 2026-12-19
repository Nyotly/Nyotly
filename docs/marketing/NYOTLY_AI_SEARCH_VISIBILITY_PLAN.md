# NYOTLY — AI Search (AEO / GEO) Visibility Plan

19 Dec 2026. Goal: when someone asks a search engine or an AI assistant “how do I manage RSVPs for an Indian wedding with several functions” or “what is NYOTLY”, the answer it builds from NYOTLY’s pages is accurate.

## What AI systems need to read on nyotly.com

| Question an assistant gets | Where NYOTLY now answers it | Format |
|---|---|---|
| What is NYOTLY? | Home, About, `llms.txt` | Answer-first sentence + facts list |
| What digital invitations does it offer? | `/invitations`, occasion pages, `llms.txt` design list | Lists with names, occasion, style |
| How does personalisation work? | Journey section, builder, FAQ on home | Steps |
| How does guest management work? | `/manage-digital-invitations#guest-list` | Answer paragraph + list |
| How do personal guest links work? | `#guest-links` + comparison table + FAQ | Answer paragraph, table, FAQ |
| How does RSVP management work? | `#rsvp`, `#functions` + FAQ | Answer paragraph, list, table |
| How is engagement counted? | `#engagement` definitions | Definition list |
| What is different from ordinary invitation sites? | General vs personal links table; “Good to know” limits; one dashboard | Table + plain statements |
| What does NYOTLY *not* do? | “Good to know before you start” + FAQ on automatic messages | Plain statements |

## Techniques used on the new page

1. **Answer-first paragraphs**: the first sentence under every H2 answers the heading’s question on its own, so it can be quoted without context.
2. **Descriptive H2/H3s** in customers’ words.
3. **Natural language**, Indian context (Haldi, Mehendi, Sangeet, Griha Pravesh, WhatsApp, Jain meal option).
4. **Comparison table** (general link vs personal links) and a **by-function table**.
5. **Practical examples** with clearly fictional names.
6. **Steps** (edit → save → guests see it).
7. **FAQ** with `FAQPage` structured data that matches the visible text word for word.
8. **Original screenshots** of real NYOTLY pages; dashboard illustrations labelled as sample data.
9. **Internal links** to four Journal articles, pricing and the demo invitation.
10. **Stated limits** (no automatic messages, CSV not .xlsx, tables not a seating chart). Assistants repeat what a page says; saying limits plainly prevents them from promising features that do not exist.

## `llms.txt` changes (branch)

- Price line now shows the real range from the live catalogue (it showed “₹999 per invitation” because it used the first design’s price).
- Added My Invitations and an accurate one-paragraph summary of invitation management, including what is *not* automatic.
- Added the new page to the Pages list.

## Crawl access (checked in `robots.txt`, no change needed)

Googlebot, Bingbot, OAI-SearchBot, GPTBot, ChatGPT-User, PerplexityBot, ClaudeBot, Claude-SearchBot, Applebot and others may crawl public pages; `/api/` and `/lab/` are disallowed. Private pages (`/my-invitations`, `/i/…`, `/manage`, `/preview/…`) carry `noindex` headers.

## Next steps (not done here)

1. **Entity consistency**: use the same one-line description of NYOTLY on Instagram, YouTube and any directory listing as in `llms.txt`.
2. **Listings**: consider honest listings on Indian wedding directories and software directories that already rank for “RSVP management” (owner’s decision; no paid or artificial links).
3. **Check older Journal articles** for wording from before My Invitations existed (for example, replies seen only through the private editing link) and update it (see content roadmap).
4. **Measure**: in Search Console, watch impressions for “digital invitation management”, “RSVP management”, “personalised invitation link” and “guest list management” after the page is indexed. There is no reliable tool to measure AI-answer visibility; a monthly manual check of a fixed list of questions in two or three assistants is the practical option.
5. **No claims without evidence**: never add “best”, ratings, customer counts or reviews to pages or `llms.txt`.
