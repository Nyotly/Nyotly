# Reference breakdown — premium interactive invitations

Two reference videos were analysed frame by frame (1 fps overview, 2.5–3 fps for transitions).
**Verified** = clearly visible in the video. **Assumption** = not provable from a screen recording.

## Video A — “Temple courtyard” scroll-story website (26 s, desktop browser, filmed off a laptop)

| # | Moment | What happens (verified) |
|---|---|---|
| 1 | Load | Pale sky; a golden temple *rises from the bottom edge* into view. |
| 2 | Hero | Painted dawn scene: misty hills, temple centre with saffron flag, **floral garlands and brass bells hanging from the top corners**. Names “Akash weds Drashti” **fade/rise in letter by letter** in a thin Didone-style serif, rose-terracotta colour. |
| 3 | Scroll → camera move | The scene **zooms toward the temple** (layers scale at different rates = depth). Match-cut into a courtyard: the couple (painted, from behind) walks up a white path between flowerbeds. |
| 4 | Path → card | The camera follows the white path until it fills the screen and **becomes the invitation card**: ivory card in a gold, cusped (Mughal arch) frame with Ganesh mark, Sanskrit shloka, parents’ request line, names large. |
| 5 | Garden | Card dissolves into a painted garden: two chhatris, a stone bridge, peacocks. Camera **pushes through the greenery** into a terrace. |
| 6 | Timeline | “Wedding Celebration Timeline” over the terrace; **cusped arch cards** (one per function) enter in sequence. |
| 7 | Mandap | A flower-covered mandap **rises from the bottom**, camera zooms into it until white. |
| 8 | Couple | “Meet the Bride & Groom” in a cusped frame, lotus ornament; story paragraph fades in line by line. |
| 9 | Gallery | Small photos **fly in on a curved arc** around “Almost time to celebrate”, then **one couple photo expands to full width**, then shrinks back into a cusped frame. |
| 10 | Venue + RSVP | “Looking forward to see you”: **embedded map** with a pin, venue card with **location tabs** (one per function), **RSVP form** (name, attendance, submit). |
| 11 | Things to know | Short intro + **icon row** (e.g. dress code, weather, parking, stay). |
| 12 | Countdown | “The countdown begins”, **flowering branches slide in from both sides**, days/hours/minutes/seconds in gold. |
| 13 | Finale | Painted lotus pond with a **decorated elephant holding a lotus**, chhatri and temple behind — slow camera settle. |

Style: painterly illustrations (warm saffron, ivory, garden greens, rose pink), very thin high-contrast serif headings, tiny sans body text, generous white space, every transition scroll-scrubbed.
**Assumptions:** background music (the recording has audio but it may be the video’s soundtrack), exact scroll mechanics (scrubbed vs triggered), mobile layout (only desktop shown).

## Video B — “Glitter & curtain” phone invitation (10 s)

| Moment | Verified |
|---|---|
| Cover | Full-screen **red glitter** with text “An invitation is hiding under the glitter · A & S”, prompt “**Blow on the glitter** — or simply tap”. |
| Interaction | The guest’s finger sweeps; glitter **clears where touched** and then dissolves. |
| Reveal | Glitter fades into **red velvet curtains** that **part to both sides**, revealing a spotlit stage (light beams, haze, sparkles) with the couple dancing. |
| Title | Names **write on stroke by stroke** in a script font (“Aurelia & Sebastian”), then a line fades in: “invite you to celebrate their wedding”. |

**Assumption:** “blow” uses the microphone (a breath detector). Not confirmable from the video.

## Video C — “Key & door” phone invitation (16 s)

| Moment | Verified |
|---|---|
| Cover | Red velvet door, an **antique key hanging on a red ribbon**, an ornate brass keyhole plate, small caps prompt at the bottom (“turn the key”). |
| Interaction | The key is **inserted into the keyhole and turns**; the ribbon hangs from it. |
| Reveal | Continuous **camera dolly forward**: the door opens onto a lit red corridor (sconces, statues), moving through a second doorway into a candlelit room. |
| Title | Names in **wide spaced capitals** (“EVELYN & GRAYSON”) fade in over the scene, then date and venue in small caps. |

**Assumptions:** whether the guest drags the key or simply taps; any sound effect.

## What the three references share

1. A **tactile “unlock” moment** (glitter / key) that the guest performs — not a loading screen.
2. A **continuous camera move** from the unlock into a rich, lit scene — the reveal feels like entering a place.
3. **Names arrive last**, written or faded in over the scene, then date and place.
4. After the opening, A shows how the whole invitation becomes a **scroll-driven journey through illustrated places**.

## Compared with NYOTLY today

| Capability | NYOTLY engine | Gap |
|---|---|---|
| Opening | 3D/CSS four-flap envelope, Skip, keyboard, reduced motion | Only one opening type; no tactile “clear the glitter” or curtain reveal |
| Music | Standard on every template, starts on the tap, pause/mute | — (reuse) |
| Sections | cover, countdown, events, venue, gallery, family, rsvp, closing | No couple story section, no “things to know”, no embedded map / location tabs, no invitation-card section with hosts/shloka |
| Layout | Vertical stack with fade-in | **No scroll-driven scenes** (layered illustrations, camera zooms, match-cuts) |
| Artwork | Small decorative SVG | **No full-scene illustrated backdrops** |
| Editing, links, Save/publish, RSVP storage | Complete | — (reuse unchanged) |

## Architecture (engine stays theme-independent)

1. **Opening registry** — `config.opening.type`: `envelope` (existing) or `door` (new: key into a carved door, doors swing open, camera pushes into the first scene — combines Video C’s interaction with Video A’s world). The glitter opening (Video B) is planned as the next opening type. All openings start music inside the guest’s gesture.
2. **Story layout** — `config.layout = 'story'` + `config.scenes[]`: each scene lists illustrated layers (depth, motion preset) and which content sections sit on it. One generic scroll engine (GSAP ScrollTrigger, loaded lazily) plays presets: `rise`, `zoom-into`, `push-through`, `frame-in`. Reduced motion → static layered backdrops, no pinning.
3. **New reusable sections** — `invite` (blessing, hosts, request line), `couple` (two portraits + story), `info` (things to know with icons), venue **map embed with tabs per function**, gallery variants `arc` and `feature` (expanding photo).
4. **New template** `temple-dawn-wedding-001` (“Mandir Bagh”) using all of the above with original vector-illustrated scenes, rasterised to WebP layers.
5. Owner editor, two-link access, manual Save, RSVP — unchanged; the editor picks up new sections from the template schema automatically.

**Artwork honesty:** the reference uses painterly illustrations. Code-drawn artwork will be original and detailed but *illustrated/vector* in style, not painted. The engine accepts any image layers, so commissioned or AI-assisted painted art can replace the layers later without code changes.

## Implementation status (Mandir Bagh, `temple-dawn-wedding-001`)

| Built | Where |
|---|---|
| Door opening (drag key up, tap, Enter/Space, Skip, Esc; music starts in the same gesture; reduced motion opens instantly) | `public/engine/openings/door.js`, `engine.css` (`.dr-*`) |
| Story layout: scenes with layered art and presets `zoom-into`, `push-through`, `rise`, `frame-in`, `settle` | `render.js` (`buildScene`), `src/client/story.js` (lazy, GSAP ScrollTrigger) |
| New sections: invitation card, meet the couple, things to know, venue tabs + Google map, arc gallery with feature photo | `render.js`, editable through the existing owner editor |
| Faster first screen: opening artwork + theme preloaded by the Worker | `src/worker.ts` (`openingPreloads`) |
| Template + 26 original artwork layers + demo portraits | `public/engine/templates/temple-dawn-wedding-001/`, `scripts/art/mandir_bagh.py` |

## Implementation status (Rangmanch, `velvet-stage-wedding-001`)

| Built | Where |
|---|---|
| Glitter & curtain opening: guest wipes the glitter with a finger (or taps / Enter / Space / Skip / Esc); after ~36% is wiped the rest dissolves, velvet curtains part, spotlights come on and the names are written on, then the invitation fades in. Colours, curtain, stage and texts come from `config.opening`. | `public/engine/openings/glitter.js`, `engine.css` (`.gl-*`) |
| Template with velvet stage cover, invitation card, timeline, couple, gallery, venue tabs, RSVP, things to know, countdown, curtain-call closing | `public/engine/templates/velvet-stage-wedding-001/` |

Differences from Video B (honest): names are revealed with a left-to-right “writing” wipe, not a true pen-stroke animation;
“blow on the glitter” (microphone) is not offered — the site blocks microphone access by policy and asking guests for a
microphone permission would feel intrusive; no dancing couple illustration on the stage yet.
