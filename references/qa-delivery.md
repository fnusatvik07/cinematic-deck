# QA & delivery

## Vertical-slice review (before mass-producing)
1. Render the ~8–10 slice slides; build a contact sheet (`contact_sheet([...], "out/_sheet.png")`).
2. **View the contact sheet** (vision), then open 2–3 full-res PNGs to check detail.
3. Show the user; get explicit sign-off on: palette, type, contrast, tone, logos. Fix, repeat.

## QA checklist (every render pass)
- **Contrast/elevation:** every card/panel clearly lighter than its background; nesting steps up
  in lightness; borders bright enough. No dark-on-dark.
- **Logos:** all on light chips/badges; consistent size; centred (use the ONE `badge` helper).
- **Text legibility:** body text ≥ CAP brightness on dark; captions not muted-into-invisible;
  no clipped lines; mixed-style lines keep their spaces (`rich()` / `xml:space="preserve"`).
- **Overlap:** headlines don't collide with the eyebrow; diagram labels don't overrun cards.
- **Photo slides:** scrim strong enough that text reads over the busy part of the image.
- **Spelling & numbers:** stats/timestamps correct; no em-dashes if the user asked to avoid them.

## How to QA fast
- Always make a **contact sheet** first (4-col grid) — catches systemic issues at a glance.
- Then `Read` 2–4 full-res PNGs of the riskiest slides (densest diagrams, photo+text, stats).
- Fix in the engine/diagram code (one helper change often fixes many slides), re-render.

## Assemble the .pptx
```python
build_pptx(items, "out/Deck.pptx")   # items = [(name, png_or_gif_path, is_gif), …]
```
- 13.333×7.5in (16:9), each image full-bleed, fade transition injected per slide.
- GIF entries embed and auto-play in Present mode.

## Deliver
- **Save to a FRESH filename** when re-rendering (e.g. `Deck_v3_100slides.pptx`) — PowerPoint
  won't reload an already-open file; the user will think nothing changed.
- `open "<path>"` (macOS) to launch it. Tell the user GIFs animate in **Present** mode.
- **Compressed version for sharing** (~100 image slides ≈ 300 MB → ~40–60 MB): re-encode the
  slide PNGs as JPEG (quality ~82) before `add_picture`, or post-process:
  ```python
  from PIL import Image
  Image.open(png).convert("RGB").save(jpg, "JPEG", quality=82, optimize=True)
  ```
  Build a parallel `Deck_compressed.pptx` from the JPEGs (visually near-identical).
- Keep all `.svg`/`.py` sources so any later edit is a 2-second re-render.

## Common failure → fix
| Symptom | Fix |
|---|---|
| Logo invisible on dark card | `logo_chip()` / `badge()` (white tile/circle) |
| Diagram reads as a flat blob | elevation: SURF1<SURF2<SURF3 + brighter borders + drop shadow |
| "wordone wordtwo" no space | `xml:space="preserve"` (use `rich()`) |
| External image won't load in rsvg | embed as base64 `data_uri()` |
| Fonts wrong/missing | run `setup.sh`; SVG uses family names, Pillow measures TTF paths |
| User still sees old deck | save a new filename; PowerPoint caches the open file |
| AI image has garbled words | regenerate background with "NO text"; overlay text in engine |
| Deck too big to share | build the compressed JPEG variant |
