# First Puja and Baby designs

| Design | ID | Occasion | Opening | Artwork (original NYOTLY vectors) |
|---|---|---|---|---|
| **Diya Aarti** | `diya-aarti-puja-001` | Puja & religious ceremonies (Satyanarayan Katha, Ganesh/Lakshmi/Saraswati/Durga Puja, havan, kirtan, jagran, path…) | Saffron & vermilion envelope | brass temple bells on a marigold string, a glowing brass diya with a breathing flame, a lotus |
| **Moon Cradle** | `moon-cradle-baby-001` | Baby & children (Naamkaran, naming ceremony, Annaprashan, cradle ceremony, Mundan, welcome party) | Sky-blue & blush envelope | a crescent-moon cradle with a sleeping baby elephant among clouds, a hanging mobile of stars, clouds and hearts |

Both use the Celebration library (single name: the puja, or the little one’s name), the guided builder steps for puja and baby,
devotional / cheerful music, ₹499. Demo content uses Janaki & Amit as hosts. Card and cover images: `public/img/designs/diya-aarti*`, `moon-cradle*` (closed opening screens).
Database: migration `20261202000012_puja_baby_templates.sql` (added as drafts) and `20261202000013_publish_puja_baby.sql` (published 2 Dec 2026 on the founder’s instruction).
Occasion landing content for `/occasions/puja` and `/occasions/baby` is in `src/seo.ts` and appears only once a design is live.
