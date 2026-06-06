# Methodology — the SOP that produces "perfect" decks

This is the end-to-end process. The non-obvious wins are marked ⭐. Read `engine-api.md`,
`assets-ai-anim.md`, and `qa-delivery.md` when you reach those steps.

## 0. Mindset
A great deck is a **story with a single visual thread**, not a pile of slides. Design quality
comes from: one locked look, real assets (logos/photos/diagrams), a cinematic layer, and
ruthless QA. The pipeline (SVG→PNG→pptx) is what lets you hit that quality deterministically.

## 1. Brief & brand (do this before any slide)
- Read everything the user gave: brief, transcript, poster, existing deck, brand site.
- ⭐ **Extract the palette from a poster/logo with Pillow** (don't guess):
  ```python
  from PIL import Image
  im = Image.open("poster.png").convert("RGB").resize((200,200))
  from collections import Counter
  print(Counter(im.getdata()).most_common(12))
  ```
  Pull 2 darks (bg + surface), 1–2 accents, 1 highlight/gold, white, a muted. Put them in
  `engine.py`'s palette block.
- Pick fonts: a **display** face (condensed, high-impact — e.g. Anton) + a clean **body** face
  (Barlow) + a **mono** (IBM Plex Mono) for code/YAML. `setup.sh` installs these.
- ⭐ **Write the narrative spine** — the story in 5–8 beats — and get buy-in on it before
  designing. For explainer/story decks use the storytelling rules below.

## 2. Storytelling rules (for explainer / workshop / keynote decks)
- ⭐ **Feel the problem before naming the solution.** Never define a thing until the room is
  already frustrated it doesn't exist. Pain first, relief second.
- **One running metaphor**, pulled the whole way (e.g. a ship/harbor for "the cloud").
- **One protagonist** with stakes; open a loop early and **call it back** at the end.
- **Rule of three**; **repeat the key line**; have the audience say it once.
- **Build intuition step by step** — each idea is its own slide/beat; don't compress 5 ideas
  onto one slide. Expanding the count to give each beat room is usually right.
- Keep jargon out of the main arc; put deep/technical material in a clearly-marked
  "under the hood / for the curious" section so beginners aren't scared.

## 3. Stand up the engine
- `cp <skill>/scripts/engine.py <project>/build/engine.py` and point `FONTS`/`ICONS` at the
  skill's `fonts/` & `icons/` (or copy them next to engine.py).
- Set the palette + font family names at the top of `engine.py`.
- Design space is **1280×720** (16:9); render at 2× for crispness. See `engine-api.md`.

## 4. ⭐ Vertical slice FIRST (the highest-leverage step)
Build **~8–10 slides covering every layout type** you'll use: title, section divider, big
statement, a diagram, a photo/hero, a stat slide, the closing. Render them, build a contact
sheet, spot-check 2–3 full-res, and **show the user. Get explicit approval on the look.**
- This catches contrast, type, brand, and tone problems before you make 70 slides.
- The slice can use **designed gradient/glyph backgrounds + one sample photo** to test the photo
  layout — do NOT generate the full asset set (all AI images, all diagrams) until approved.
- Only after approval do you gather the rest of the assets and mass-produce.
- Scaffold the build with `scripts/deck_template.py` → `deck.py`; build diagrams from
  `references/diagram-recipes.md`.

## 5. Gather assets (after approval) → see `assets-ai-anim.md`
Real logos (icons on light chips), AI hero backgrounds (NO baked text), authentic architecture
diagrams (Eraser MCP or composed icons), and GIF animations for "wow" moments.

## 6. Mass-produce — auto-numbered slide list ⭐
Define the deck as a list of `(name, fn)` where `fn` takes the page number, so numbering is
positional and inserting a slide never forces a renumber:
```python
SLIDES = [
  ("01_title",  lambda p: title_slide(["BIG", "HEADLINE"], "subtitle", "kicker", page_no=p)),
  ("02_hook",   lambda p: statement(["You've felt this."], "…", page_no=p)),
  ("03_diagram",lambda p: diagram_slide("kicker","Title", my_diagram(), "caption", page_no=p)),
  ("04_anim",   ("__GIF__", "out/anim_x.gif")),   # GIF slide: embed the gif full-bleed
  # …
]
```
Build loop: `for i,(name,fn) in enumerate(SLIDES): p=i+1; render(fn(p), name) unless gif`.

## 7. QA loop & 8. Assemble & deliver → see `qa-delivery.md`

## Principles & gotchas (learned the hard way)
- ⭐ **Elevation system for contrast.** Define `SURF1 < SURF2 < SURF3`, each clearly lighter
  than the background; brighten borders; add a drop shadow. Nesting (e.g. cluster→node→pod)
  must step up in lightness or it reads as a flat blob.
- ⭐ **Logo chips.** Dark-wordmark logos (AWS!) vanish on dark cards — always put logos on a
  light rounded tile (`logo_chip`) or a white circle (`badge`). Standardise ONE badge helper
  and use it everywhere, or icons "slide around" at inconsistent sizes.
- ⭐ **No AI-rendered text.** Image models garble words. Generate AI *backgrounds* with
  "NO text, NO letters, negative space on the left", then overlay crisp text with the engine.
- **SVG whitespace.** Inter-`<tspan>` spaces get trimmed; add `xml:space="preserve"` on
  mixed-style lines (the `rich()` helper does this).
- **rsvg + images.** librsvg blocks external file refs for security — embed images as
  base64 `data:` URIs (the `data_uri()` helper).
- **rsvg + fonts.** Use installed font *family names* in SVG; measure widths in Pillow from the
  *TTF file paths*. `setup.sh` installs both.
- **PowerPoint won't reload an open file.** After re-rendering, save to a **fresh filename**
  (e.g. `Deck_v3_100slides.pptx`) or the user keeps seeing the stale one.
- **Image-slide pptx is not text-editable.** That's the trade for design quality — keep the
  `.svg`/`.py` sources so any edit is a 2-second re-render.
- **File size.** ~100 full-res image slides ≈ 300 MB. Always offer a compressed (JPEG) version
  for sharing (see `qa-delivery.md`).
- **GIFs animate only in slideshow/Present mode**, not the edit thumbnail. PowerPoint plays
  embedded GIFs automatically.
