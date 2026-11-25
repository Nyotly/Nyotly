# NYOTLY — Product Requirements & Sitemap

**Status:** Consolidated from the master brief and the founder's locked decisions (25 Nov 2026).
Where the two conflict, the **later founder decision wins**. Changes are marked ⚑.

## 1. Product in one line

NYOTLY turns a short, friendly form into a beautiful, animated invitation and a personal event page, ready to share on WhatsApp, with no designer and no sign-up. (**Form-to-Magic.**)

## 2. Who it's for

| Person | Wants | Must never have to |
|---|---|---|
| **Host** (family member organising a wedding, puja, birthday…) | A beautiful invitation fast, to share and track RSVPs | Learn design software or create an account to start |
| **Guest** | To open it, see the details, get directions, RSVP | Log in, download an app, or see other guests' details |
| **Admin** (NYOTLY team) | Manage designs, prices, orders and reports | Use the customer site with special powers |

## 3. Scope

### In scope for the first full release
- Discovery: occasions, formats, **Invitation Finder**, featured collections, template details, live preview
- Creation: guided form, multiple functions, photo upload, theme switching without re-typing, save progress
- Guest invitation at `/e/{slug}`: envelope opening, personal greeting, countdown, functions, maps, calendar, RSVP, wishes (moderated)
- Purchase: Free and Pro tier per event, Razorpay checkout, server-verified payment
- My Hub (account-free ⚑): my invitations, orders, favourites, find my order
- Host tools: guest list, personal guest links, RSVP tracking and headcount, CSV export, wishes moderation
- Downloads: 9:16 card (PNG/JPG), PDF
- Legal, support and brand pages
- Internal admin

### Later
- Video invitations (MP4), post-event photo wall, optional accounts for cross-device sync, WhatsApp/SMS codes, international payments, regional languages beyond English and Hindi

### Out of scope
- ⚑ **AI writing and translation**: excluded by founder decision (the original brief had AI Smart-Fill)
- Drag-and-drop editor
- Mandatory registration
- Fake reviews or statistics

## 4. Key requirements

### Creation (Form-to-Magic)
- R1. Every template declares the fields it needs (`content_schema`). The form is generated from it: short, guided and in steps.
- R2. Steps show progress, with **Back**, **Continue** and **Save progress** on every step.
- R3. Switching theme never loses or re-asks for information.
- R4. A draft is saved automatically to the browser's anonymous session. "Save progress" sends a secure link to an email address.
- R5. Live preview reflects every change within about half a second.

### Guest invitation
- R6. Opening animation (envelope or curtain), respecting reduced-motion settings.
- R7. Before, during and after event stages, automatic by date or set by the host.
- R8. Personal greeting from a **secure token link**. The `?to=` name is display-only and grants nothing.
- R9. RSVP per function, no login, editable until the event date, rate-limited.
- R10. Maps as a link, Add to Calendar (.ics and Google Calendar), Share.

### Commerce
- R11. Prices come from the database (admin-editable). The indicative Pro price is ₹299–₹499 per event, **not yet decided**.
- R12. Pro is unlocked only by a verified payment webhook. Callbacks are idempotent.
- R13. No live payments until the founder approves the provider and pricing.

### My Hub (account-free) ⚑
- R14. Favourites and recently viewed items are stored in the browser.
- R15. Orders are found by order reference plus a one-time code sent to the buyer's email.
- R16. Optional account later, for syncing across devices.

### Quality
- R17. Mobile-first. 390 px is the primary design width, with no horizontal scroll and touch targets of at least 44 px.
- R18. WCAG AA contrast, full keyboard support, reduced-motion support.
- R19. Good Core Web Vitals on mid-range Android over 4G (LCP < 2.5 s, CLS < 0.1).

## 5. Sitemap

Legend: ✅ live · 🟡 placeholder on homepage · ⬜ not built

```
nyotly.com
├─ /                         Homepage ✅
├─ Discovery
│  ├─ /explore               All designs, filters (occasion, theme, format, Free/Pro) ⬜
│  ├─ /occasions             All occasions ⬜
│  │  └─ /occasions/[slug]   e.g. /occasions/wedding ⬜
│  ├─ /finder                Invitation Finder (full page) 🟡 (section on homepage)
│  └─ /designs/[slug]        Invitation details + live preview ⬜
├─ Creation
│  ├─ /create                Pick a design to start ⬜
│  └─ /create/[draftId]      Guided form → functions → photos → theme → preview ⬜
├─ Purchase
│  ├─ /pricing               ⬜
│  ├─ /checkout/[orderRef]   ⬜
│  └─ /checkout/[orderRef]/done  Confirmation ⬜
├─ Guest
│  └─ /e/[slug]              Published invitation (?t=token for personal link) ⬜
├─ My Hub (account-free)
│  ├─ /hub                   Overview ⬜
│  ├─ /hub/invitations       My invitations (drafts + published) ⬜
│  ├─ /hub/invitations/[id]  Manage: guests, links, RSVPs, wishes, settings ⬜
│  ├─ /hub/orders            Find my order ⬜
│  └─ /hub/favourites        ⬜
├─ Brand & support
│  ├─ /how-it-works  /about  /help (FAQs)  /contact     ⬜
├─ Legal
│  ├─ /privacy  /terms  /refunds                          ⬜
└─ /admin (protected, not linked publicly)
   ├─ /admin                 Dashboard ⬜
   ├─ /admin/designs  /admin/occasions  /admin/themes     ⬜
   ├─ /admin/pricing  /admin/orders  /admin/customers     ⬜
   └─ /admin/reports  /admin/homepage                     ⬜
```

### Navigation mapping
| Mobile bottom menu | Goes to |
|---|---|
| Home | `/` |
| Explore | `/explore` |
| Create | `/create` |
| Finder | `/finder` |
| My Hub | `/hub` |

Desktop header: Explore · Occasions · Invitation Finder · How it works · Pricing · My Hub · **Create Invitation**.
Footer groups: Explore · Your NYOTLY · Information · Stay connected, plus legal links.

⚑ The brief's `/templates` and `/dashboard` routes are renamed `/designs` and `/hub`, to match the approved navigation names. Old names can redirect.
