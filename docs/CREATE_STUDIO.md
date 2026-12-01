# Create — the NYOTLY Studio (`/create`)

Explore is for **discovering** designs (browse, search, filter, compare, preview, Buy). Create is for **starting a new invitation**.
They used to be the same page because the bottom-menu “Create” linked to `/invitations`; Create now has its own page, script and styles.

| Step | URL | What happens |
|---|---|---|
| 1 Celebration | `/create` | “Let’s create something beautiful.” The five launch occasions (names from `/api/catalogue`), each with its real design screens, number of designs and price. Occasions with no published design show “First designs coming soon” and cannot be chosen. |
| 2 Design | `/create/<occasion>` | Only that occasion’s published designs (catalogue.js): name, real price, availability, **Preview** (`/preview/<id>`), **Choose this design**. Own URL — browser back/forward work (history.pushState); the last choice is remembered for the session. |
| 3 Your details | `/build#new=<id>` | The existing guided builder with the design loaded (same hand-off as Buy in Explore, `openCreate`). Drafts, events, photos, music, preview unchanged. |
| 4 Review & publish | builder → Final Review | Summary card (design, names, date, city, real price) + the existing publish step (email to publish; no online payment yet, never a fake confirmation). |

Files: `public/create.html`, `public/js/studio.js`, `public/studio.css`; worker route `/create/<occasion>` (noindex, follow); `/create` in the sitemap.

Bottom menu: Home · Explore · **Create** · Finder · My Hub. **My Invites** (`/my-invites`, the invitations on this device + private-link opener) is reached from the menu drawer and the Invitations shortcut in My Hub.
Finder is in the bottom menu and the menu drawer, and linked from Create and Explore.
