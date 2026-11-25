# NYOTLY — Data Model (proposed)

**Status:** Proposed for review. This is not yet a migration. Tables are created in version-controlled migrations from Milestone 0 onward, in small steps.
Database: Supabase Postgres (Mumbai). All ids are `uuid` unless stated. All tables have `created_at timestamptz default now()`.

## 1. Access patterns this model is designed for

1. A visitor browses published templates by occasion, theme, format and tier.
2. A host (anonymous or signed-in) creates and edits **their own** draft event, then publishes it.
3. A guest opens `/e/{slug}` (public view) or `/e/{slug}?t={token}` (personal greeting and RSVP).
4. A guest submits an RSVP or a wish **without an account**.
5. A host lists RSVPs, headcounts per function, exports CSV and moderates wishes.
6. A buyer pays. The payment webhook confirms it. The event gets Pro features.
7. A customer later finds their order by order reference plus a verified email.
8. Admins manage catalogue, prices and moderation. Every action is audited.

## 2. Relationships

```mermaid
erDiagram
  profiles ||--o{ events : owns
  occasions ||--o{ templates : categorises
  templates ||--o{ template_themes : "available in"
  themes ||--o{ template_themes : ""
  collections ||--o{ collection_templates : features
  templates ||--o{ collection_templates : ""
  templates ||--o{ events : "designed with"
  themes ||--o{ events : "styled with"
  events ||--o{ event_functions : has
  events ||--o{ event_assets : has
  events ||--o{ guests : invites
  guests ||--o{ guest_links : "reached by"
  events ||--o{ rsvps : receives
  guests ||--o{ rsvps : submits
  event_functions ||--o{ rsvps : "for"
  events ||--o{ wishes : receives
  events ||--o{ event_updates : posts
  products ||--o{ orders : "bought as"
  events ||--o{ orders : "paid by"
  orders ||--o{ payments : "settled by"
  orders ||--o{ entitlements : grants
  events ||--o{ entitlements : "unlocked by"
  events ||--o{ render_jobs : queues
  render_jobs ||--o| generated_files : produces
  events ||--o{ reports : "reported in"
  profiles ||--o{ admin_roles : "may hold"
```

## 3. Tables

### People and access
| Table | Key columns | Notes |
|---|---|---|
| `profiles` | `id` (= `auth.users.id`), `display_name`, `email`, `phone`, `is_anonymous` | Created by trigger on sign-up (including anonymous). Contact details are optional |
| `admin_roles` | `user_id`, `role` (`owner`,`admin`,`editor`,`support`) | **The only source of admin rights.** Writable by `owner` via server only |
| `audit_logs` | `actor_id`, `action`, `entity`, `entity_id`, `meta jsonb` | Append-only. No personal data in `meta` |

### Catalogue (public read when published)
| Table | Key columns | Notes |
|---|---|---|
| `occasions` | `slug` unique, `name`, `name_hi`, `sort`, `is_active` | Wedding, Engagement, Birthday, Puja… Empty occasions stay hidden |
| `themes` | `slug` unique, `name`, `tokens jsonb` | Royal, Traditional, Minimal, Modern, Playful, Luxury, Festive. `tokens` = colours, fonts, ornaments |
| `templates` | `slug` unique, `name`, `occasion_id`, `tier` (`free`,`pro`), `formats text[]`, `status` (`draft`,`published`,`retired`), `content_schema jsonb`, `layout_version`, `preview_key` | `content_schema` defines which form fields the template needs. No customer data is ever stored here |
| `template_themes` | `template_id`, `theme_id`, `is_default` | Which themes a template supports |
| `collections` / `collection_templates` | `slug`, `name`, `sort` / `collection_id`, `template_id`, `sort` | "The Wedding Edit" etc. |

### Events (owner-only, except published public view)
| Table | Key columns | Notes |
|---|---|---|
| `events` | `owner_id`, `template_id`, `theme_id`, `occasion_id`, `slug` unique (nullable until publish), `status` (`draft`,`published`,`archived`), `content jsonb`, `language`, `timezone` default `Asia/Kolkata`, `settings jsonb` (feature toggles: rsvp, wishes, gallery, countdown), `stage_override` (`auto`,`before`,`during`,`after`), `published_at` | **Content is separate from design**: `content` holds names, message and so on, validated against the template's `content_schema`. Switching theme only changes `theme_id` |
| `event_functions` | `event_id`, `name`, `starts_at`, `ends_at`, `venue_name`, `address`, `maps_url`, `notes`, `sort` | Haldi, Sangeet, Wedding… |
| `event_assets` | `event_id`, `kind` (`photo`,`cover`,`audio`), `r2_key`, `mime`, `bytes`, `width`, `height`, `visibility` (`private`,`public`), `status` (`pending`,`ready`,`rejected`) | Private by default. EXIF removed on processing |
| `event_updates` | `event_id`, `body`, `pinned` | "Baraat leaves at 5 PM" |

### Guests (never directly readable by the public)
| Table | Key columns | Notes |
|---|---|---|
| `guests` | `event_id`, `display_name`, `party_size`, `phone`, `email`, `side`, `notes` | Host-only |
| `guest_links` | `event_id`, `guest_id` (nullable = general link), `token_hash` unique, `revoked_at`, `last_opened_at` | Token is random 128-bit, shown once to the host; only the hash is stored |
| `rsvps` | `event_id`, `guest_id` (nullable), `function_id` (nullable = all), `response` (`yes`,`no`,`maybe`), `headcount`, `message`, `guest_link_id`, `updated_at` | Unique on (`guest_id`,`function_id`). Re-submitting updates the answer |
| `wishes` | `event_id`, `guest_id` (nullable), `author_name`, `message` (≤500 chars), `status` (`pending`,`approved`,`hidden`) | Moderated by default |
| `reports` | `event_id`, `reason`, `details`, `status` | Abuse reports from any visitor |

### Commerce
| Table | Key columns | Notes |
|---|---|---|
| `products` | `code` unique (`pro_event`…), `name`, `amount_paise`, `currency` default `INR`, `active` | **Prices live here, editable in admin.** Never hard-coded |
| `orders` | `public_ref` unique (short, non-sequential), `event_id`, `product_id`, `amount_paise`, `currency`, `buyer_email`, `buyer_phone`, `status` (`created`,`paid`,`failed`,`refunded`), `provider`, `provider_order_id` unique | Amount copied from `products` at creation, server-side |
| `payments` | `order_id`, `provider_payment_id` unique, `status`, `amount_paise`, `method` | One row per provider payment |
| `webhook_events` | `provider`, `provider_event_id` unique, `received_at`, `processed_at`, `outcome` | **Idempotency:** a repeated webhook is recognised and ignored |
| `entitlements` | `event_id`, `kind` (`pro`), `order_id`, `granted_at`, `revoked_at` | Features check entitlements, not orders |

### Files and jobs
| Table | Key columns | Notes |
|---|---|---|
| `render_jobs` | `event_id`, `kind` (`card_9x16`,`pdf`,`mp4`), `status` (`queued`,`running`,`done`,`failed`), `attempts`, `error_code`, `input_hash` | Same `input_hash` + done → reuse output |
| `generated_files` | `event_id`, `render_job_id`, `kind`, `r2_key`, `bytes`, `input_hash` | Downloads via signed URL |
| `analytics_events` | `name`, `event_id` (nullable), `session_hash`, `props jsonb` | Funnel: template_viewed, draft_started, published, paid, rsvp_submitted. No personal data |

## 4. Row Level Security (summary)

| Table | anon (logged-out visitor) | authenticated owner (incl. anonymous sign-in) | admin |
|---|---|---|---|
| occasions, themes, templates*, collections | read **published/active** rows | same | full (via server) |
| events | none directly (public view via server RPC) | CRUD where `owner_id = auth.uid()` | read; moderation via server |
| event_functions, event_assets, event_updates | none | CRUD via parent event ownership | read |
| guests, guest_links, rsvps, wishes | **none** | read/update via event ownership | read |
| orders, payments, entitlements | none | read own (via event ownership) | read |
| webhook_events, audit_logs, admin_roles, analytics_events | none | none | read |

Guest and payment writes go through **server routes** using the service role, after validating the token or signature. Policies use `(select auth.uid())` for performance, and every foreign key used in a policy is indexed.

## 5. Indexes and constraints (initial)

- Unique: `events.slug`, `guest_links.token_hash`, `orders.public_ref`, `orders.provider_order_id`, `payments.provider_payment_id`, `webhook_events(provider, provider_event_id)`, `rsvps(guest_id, function_id)`.
- Foreign-key indexes on every `*_id` column.
- `templates(status, occasion_id, tier)`, `events(owner_id, status)`, `rsvps(event_id)`, `wishes(event_id, status)`.
- Check constraints: positive amounts, `headcount between 0 and 50`, text length caps, slug format `^[a-z0-9-]{3,60}$`, reserved slugs blocked (admin, api, hub…).
- `on delete cascade` from `events` to all event children; orders are **kept** (financial record) with `event_id` set to null.

## 6. Open questions

1. Draft retention for anonymous, never-published events: 90 days?
2. Should guests be able to change an RSVP after the event date? (Proposed: no.)
3. How long do we keep published events after the date? (Proposed: 12 months, then archive.)
4. Do we need per-function guest invitations (e.g. some guests only invited to the reception)? It is supported by the model if so.
