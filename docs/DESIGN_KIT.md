# Making a NYOTLY invitation with the design kit

One design = one folder `public/engine/templates/<slug>-001/` with `config.js`, `theme.css`, `assets/` and one art script `scripts/art/d_<slug>.py` (underscores for hyphens). Nothing else needs editing. **Copy the working example first and read all four files:** `ganesh-chaturthi-001` (`scripts/art/d_ganesh_chaturthi.py`, `config.js`, `theme.css`) plus `scripts/art/kit.py` (the art library; open its contact sheet), `public/engine/kit.js`, `public/engine/kit.css`, `public/engine/openings/scene.js`, `scene.css`.

The bar: a family pays for this and sends it to 300 people. It must look like a premium printed invitation that comes alive, and it must be unmistakably about *this* occasion. A reskin of another design fails.

## 1 · Artwork (`d_<slug>.py`)
- `assets/scene.svg`, 400 × 820: the opening. A phone shows y 0–820 but crops the sides to x 12–388; a small phone shows only y 54–766; a laptop shows y 80–740. Keep what matters inside x 25–375, y 210–690. Leave y 60–205 quiet (calm sky or wall): the plaque and then the name appear there (or move the name with `--sc-say` and keep that area quiet). The prompt pill covers about y 725–775.
- `assets/cover.svg`, 400 × 480 (poster, card, split) or 400 × 820 (full, frame): the first screen of the page. Not a plain copy of the scene: the moment after (lit, open, in bloom), or a closer view. Its background must melt into `--bg`: use the same colour at the bottom edge (poster) or everywhere text sits (full, frame).
- `assets/divider.svg` (about 240 × 40): a small motif between the parts. Change `--dw`/`--dh` to fit, or use `--divider:none` and separate parts another way (colour bands, rules).
- Use the kit's motifs and **draw at least two or three new ones in your own script** that only this occasion has. Compose with depth: far, middle, near; light from one side; gradients, highlights, contact shadows. Fill the scene: no lonely icon on an empty background. Keep `a.sym(...)` around anything repeated many times. All three files together under 300 KB. No text inside pictures except very short, correct words that belong to the object (paths or `<text>` with a font stack; fonts do not load inside `cover.svg`).
- People: only simple, well-drawn silhouettes or hands, and only if they look right. When in doubt use objects.
- Never edit `kit.py`, `kit.css`, `kit.js`, `scene.js`, `scene.css`. If something there is broken, say so in your report.

## 2 · The opening (the moment guests remember)
In the scene, group moving parts with `g('name', …)`; touchable parts with `tap=True` (at least 40 px on a phone: add an invisible `circ(…, fo=0)` if needed). In `theme.css` write what each part does at each stage. `config.opening.act`: `tap`, `each` (touch every part), `hold` (`--p` runs 0→1 while pressed; `holdMs`), `pull` (`--p` follows the finger; `pull:{axis,by,dir}`). Drive parts from `--p` with `calc()`, e.g. `transform:translateX(calc(var(--p)*-60%))`. After the act come your own stages: `steps:[[200,'lamps'],[700,'lit']]` → `.sc.s-lamps …`. `nameAt` ms (default 1500), `leaveAt` (default nameAt+3000).
- Animate only `transform` and `opacity`, nothing else, never `filter`. SVG groups turn around their own centre; use `transform-origin` in % of the part, or `svg_origin=True` in `g()` to use picture coordinates. A `g()` that you transform in CSS must not carry its own `transform` attribute: put `at(...)` inside it.
- Scope every opening rule with `.sc ` and use your own class names and keyframe names (prefix them) because the site may show two designs.
- `--sc-bg` (behind the picture), `--sc-ink`, `--sc-accent`, `--sc-name`, `--sc-say` (top of the name), `--sc-size` (about 9–13cqw), `--sc-weight`, `--sc-pill`, `--sc-pill-ink`. Set them on `body[data-theme="<id>"] .env.sc{…}`. The name must be easy to read over the picture: check a two-line name.
- `bits:{n,cls}` gives small `<i>` particles (petals, sparks) with `--r`, `--q` between 0 and 1. The closed scene may have one very slow idle movement.
- Reduced motion shows the final state at once: every end state must therefore be reachable from the stage classes alone (no state that exists only inside a keyframe; use `both`/transitions to a final value).
- The prompt says what to do in 3–6 words. No names before opening.

## 3 · The page (`config.js`, `theme.css`)
- Vary the layout choices (`look`): `cover` poster|full|frame|card|split · `cards` plain|ticket|path|list|panel|tag · `count` tiles|line|round|strip|big · `info` grid|list|notes|chips · `head` center|left|badge · `side` left|right. Within your batch no two designs may share the same `cover`+`cards`+`count` combination. Then add 10–30 lines of your own CSS so the page belongs to the occasion (section backgrounds, a border, card shapes, the RSVP seal's shape through `--seal`).
- Tokens in `kit.css`. Colours come from the occasion, not from a habit: do not default to cream and gold. Contrast at least 4.5:1 for all text (`--soft` and `--main` on both `--bg` and `--card`, `--on` on `--main`). `--main` is used for text and for buttons, so it must be dark on light pages, or light on dark pages with a dark `--on`.
- Fonts: Google Fonts, one display face and one text face that suit the occasion, different across your batch. Avoid Playfair Display, Cormorant, Great Vibes, Inter, Poppins, Montserrat. Check the display face has the characters you need. For other scripts add the matching Noto or native face, set `kickerLang`.
- Content: write like a warm, clear host. Real, specific, plausible details; Indian names from the right community; varied names (never Amit & Janaki, never a celebrity). Mark demo venues and hosts with "(demo)" once or twice as in the example. Simple English, short sentences, no em dashes, no slogans, no exclamation marks except where people really shout (e.g. Ganpati Bappa Morya!). `summary`: one or two sentences saying truthfully what the guest does and sees (under 190 characters). `opens`: 3–6 words. Each section should fit about one phone screen: 2–4 programme items, 3–4 info items.
- `style`: one of Traditional, Modern, Minimal, Floral, Luxury, Playful. `palette`: festive|pastel|light|dark|royal. `music.mood`: romantic|cheerful|devotional|elegant|festive.
- `words` are the labels the customer sees in the editor. `titleSuffix`: "<Occasion> invitation". `for: ['<slug>']` exactly as given.
- `cover.partnerA` has 30 characters at most, `subtitle` 60, `heading` 80, info `title` 40, event `name` 60.
- Dates: use the real 2027 date of the occasion (look it up; check two sources when it follows the moon). State it in the config's comment.

- `cover: 'full'` or `'frame'`: also draw `assets/wide.svg` (1440 × 900) and set `coverWide: 'wide.svg'`; laptops then show it instead of a stretched phone picture. A `frame` picture needs `preserveAspectRatio="none"` on its `<svg>`.
- The blessing line is Hindi by default; for another language set `blessingLang: 'ur'` (or ta, ar, pa, en …) and add its font.
- `--main-d` sits behind `--on` in the music control: keep that pair readable, also on dark pages.
- A moving part turns around its own centre; set `transform-origin` on its class to change that (in % of the part, or with `svg_origin=True` in SVG units).

## 4 · Getting it right (culture)
Look up what the occasion means, who celebrates it, what is done, and the right words and spelling, before drawing. Use only symbols that belong. Never invent scripture, quotations or rituals; short well-known greetings are fine if you are certain of the spelling in that script. Hindu deities: whole, upright, respectful, never under feet or cropped, never as a toy. No pictures of the Prophet or of any Sikh Guru; no human or animal figures for Islamic occasions. No idols for Jain or Buddhist designs unless you can draw them properly: use their symbols. Food, dress and music must be right for the region (no onion or garlic in Jain and many puja meals, no alcohol at religious events). List your facts and sources in the report.

## 5 · Check
The preview server runs at http://localhost:8790. `export NODE_PATH=$(npm root -g)`; `python3 scripts/art/d_<slug>.py`; quick look: `node scripts/art/view.cjs <svg> /tmp/<slug>.png 400 820`; full test: `node scripts/art/check.cjs <slug>-001` (about 15 s; fix everything it reports) and then **open `/tmp/sheets/<slug>-001.png` and look critically**: is the art beautiful and balanced, does anything overlap or float, is the name readable, does the small phone work, does the laptop look designed, is the page more than a template? Improve until you would buy it. Expect two or three rounds per design. Do not commit, do not run build-registry, do not start servers, do not touch other folders.

- **Icons for `info`** must be one of: dress, parking, stay, transport, weather, food, kids, camera, clock, accessible, gift, diet, medical, essentials, etiquette, contact, info. `check.cjs` now also runs the server's own validation on the demo content.
- On phones the kit shows only the music button (no title) and hides the "Scroll down" cue on `full` and `frame` covers.

**Name in the opening (`--sc-say`).** Give it as a plain percentage of the 820-unit picture height (y / 8.2). The kit keeps it on the same spot of the picture on every screen: short phones tilt the picture down when the name appears, and laptops show the picture whole. Do not add your own media queries or `calc()` for it. Text may sit inside a card or scroll in the art.
