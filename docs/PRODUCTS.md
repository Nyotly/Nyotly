# NYOTLY Products — Launch Focus & How to Re-activate

**Status (25 Nov 2026):** only **Interactive Invitation Websites** are live. Digital Invitation Cards, Video Invitations and Traditional Print Invitations are **inactive, not deleted**.

## Audit summary (before the change)

| Area | Found |
|---|---|
| Checkout / orders / payments | **None built.** No purchase route exists for any product. |
| Inactive products in the UI | Homepage sections 7 (video), 9 (cards), 10 (print); catalogue `?format=` filter; Finder “How will you share it?” step; “Format:” lines on cards and pages |
| Database | No product concept: templates had no product, so products could not be switched centrally |
| Customer data | 1 invitation (demo), its saved versions, no RSVPs or media |
| Placeholder designs | 3 artwork-only “coming soon” designs (birthday, housewarming, engagement) |

## Central product switch

- **Source of truth:** `public.products` (ids are stable — never rename):
  `interactive-website` (active), `digital-card`, `video`, `print` (inactive).
- **Templates** now have `product_id`, `sort` and status `draft | published | inactive | retired`.
- **Purchase guard:** `public.template_is_purchasable(id)` → true only if the template is *published* and its product is *active*. Any future checkout must call it server-side; `scripts/create-invitation.mjs` already does.
- **Website:** the Worker reads products once (edge-cached) and, on every page,
  - removes any element marked `data-product="<id>"` whose product is inactive,
  - injects `#nyotly-site-data` (products, template status/order, launch categories) used by all page scripts,
  - redirects `/invitations?format=<inactive>` to `/invitations`,
  - builds the sitemap only from active categories/occasions.
- **Admin** (`/admin` → Products, Templates): switch products on/off, set template status and order. At least one product must remain active.

## Launch catalogue

Active categories: **Marriage & Wedding, Birthday, Housewarming & New Beginnings, Puja & Religious Ceremonies, Baby & Children Celebrations.** The other eight remain in the taxonomy (inactive) and can be switched on in Admin → Categories.

Design target: 5 designs × 5 categories = 25. Current state:

| Category | Live | Planned (concept artwork only) |
|---|---|---|
| Marriage & Wedding | Royal Burgundy | — |
| Birthday | — | Midnight Lanterns |
| Housewarming | — | Green Threshold |
| Puja | — | — |
| Baby | — | — |

“Planned” designs are labelled as such and can never be purchased.

## Re-activating a product later

1. Build the product (e.g. card rendering) using the same templates and invitation content.
2. Assign its templates to the product (Admin → Templates).
3. Admin → Products → switch it on. Its homepage section (`data-product="…"`), links and catalogue filter reappear automatically.

Preserved for this: homepage sections 7/9/10 (in source, hidden), the `?format=` links, product ids, artwork, and the invitation engine (content is product-independent).
