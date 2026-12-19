# NYOTLY Journal — blog, CMS and AI search visibility

Status as of 19 Dec 2026. This file is the persistent checklist for the Journal brief.

## Routes

| Route | What |
|---|---|
| `/blog` | Journal home: masthead, chapters, featured story, sections, practical guides shelf. (Shows an "Opening soon" state when nothing is published.) |
| `/blog/<slug>` | Article |
| `/blog/category/<slug>` (`?page=n`) | Category, 20 per page |
| `/blog/author/<slug>` | Author (ProfilePage) |
| `/blog/feed.xml` | RSS |
| `/hi/blog/<slug>` (also mai, mr, bn, gu, ta, te, pa) | Translations, when they exist (hreflang emitted) |
| `/guides/<slug>` | 301 to the Journal article that supersedes it, once that article is published |

Rendered server-side by the Worker (`src/journal.ts`, `journalPage` in `src/worker.ts`), using `public/journal.html` as the shell. Cache: 5 minutes (edge and data).

## CMS (Command Centre → Journal)

- **Articles**: status tabs and search, plus a calendar view.
- **Editor**:
  - Markdown with snippets.
  - SEO title and description with counters.
  - Hero image upload (resized to WebP into the `journal-media` bucket).
  - Related articles and designs, supersedes, translation of, schedule, featured, noindex and editor notes.
- **Tabs**:
  - Preview.
  - Search & social: a search-result preview and a social card.
  - Checks: lengths, duplicates, author, reviewer for AI-assisted posts, answer block, headings, internal links, alt text and structured data.
- **Actions**:
  - Save, Send to review, Schedule and Publish. Publish is blocked while any check is red.
  - Unpublish, Mark genuinely updated, Archive, and Delete (drafts only).
- **Authors & categories**: manage authors, categories and tags.
- **Content performance**:
  - First-party views, visitors, organic and referral traffic, engaged time, 75% read, CTA clicks and checkouts.
  - Declining articles and articles due for review.
  - Search Console: not connected.

Writes need the owner or admin role with an aal2 session. RLS lets the public read only live posts.

## Database

Migration `20261219000021_journal.sql` (applied). It adds:
- the tables `journal_authors`, `journal_categories`, `journal_tags`, `journal_posts` and `journal_redirects`;
- a trigger that adds a redirect when a published slug changes;
- audit-log triggers;
- the storage bucket `journal-media`;
- the analytics events `article_scroll` and `article_cta`;
- the RPC `admin_journal_performance`.

## Writing format (`public/js/journal-md.js`)

- Headings, lists, `- [ ]` checklists, tables, quotes, bold, italic and links (https, mailto, site paths).
- Blocks:
  - `:::answer` — the short direct answer shown near the top; AI and search engines quote these.
  - `:::tip`, `:::note`, `:::caution`.
  - `:::wording Title` — a message card with a Copy button.
  - `:::faq` with `Q:`/`A:` lines.
  - `:::sources`.
- `::designs <occasion>` shows live designs for that occasion.
- Raw HTML is never rendered.

## Launch articles

30 articles are in `scripts/journal/articles/`. **All 30 were published on 19 Dec 2026 on the owner's instruction, without a named reviewer**; the reviewer to-dos in each article's editor notes still apply. They are loaded with:

```
node scripts/journal/seed.mjs > seed.sql   # then run the SQL against the project
```

The seed inserts them as **review** status, marked AI-assisted, under the NYOTLY Editorial Team. Re-running it updates only posts still in draft or review, so published posts are never overwritten.

### To publish an article (owner / editor)

1. Open Command Centre → Journal → Articles → Review.
2. Read the article in full and check facts, tone and any notes in "Editor notes".
3. Set **Reviewed by** to a real person. AI-assisted posts cannot be published without one.
4. Optionally add a hero image with alt text.
5. Make sure the Checks tab has no red items, then **Publish**. It appears on `/blog` within about 5 minutes.
6. If the article supersedes an old `/guides/…` page, that guide now redirects to it automatically and leaves the sitemap.

## SEO and AI visibility

- Each article has:
  - a canonical URL, meta description, Open Graph and Twitter tags;
  - article published and modified times;
  - JSON-LD for BlogPosting, BreadcrumbList, Organization and WebSite.
- Author pages use ProfilePage.
- FAQPage schema is deliberately **not** emitted, because Google no longer gives most sites FAQ rich results. FAQs remain visible on the page.
- The sitemap includes live posts with lastmod.
- RSS is at `/blog/feed.xml`.
- `llms.txt` lists Journal articles.
- `robots.txt` explicitly allows the AI assistants' search and user agents (ChatGPT-User, PerplexityBot, Claude-SearchBot and others) with the same rules as other crawlers.
- No ranking or AI recommendation is guaranteed.

## Not done / limitations

- **Newsletter**: not built. It needs a consent-based email provider; that is the owner's decision.
- **Google Search Console**: not connected. It needs Google API credentials set up by the owner.
- **Scheduled posts**: go live when first requested after `publish_at`. There is no cron. The cache can add up to 5 minutes.
- **Translations**: Hindi and other URLs are ready, but no translations are written yet.
- **Authors**: only the "NYOTLY Editorial Team" exists. Add real people (with their consent) if wanted.
- **Hero images**: none yet. Articles show a motif ornament instead.
- **External sources**: none are cited in the drafts. Reviewers can add sources with `:::sources`.
- **Reviewer to-dos** are recorded in each article's editor notes. Examples: the WhatsApp broadcast rule in #26, the Marathi lines in #14, and regional ceremony names in #11.
