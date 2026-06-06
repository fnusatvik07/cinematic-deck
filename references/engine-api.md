# engine.py — API reference

Design space **1280×720**, rendered at 2× to PNG. Edit the palette/font block at the top, then
build slides by composing layout functions. Each layout returns an SVG string; `render(svg, name)`
writes `out/name.svg` + `out/name.png`.

## Palette & fonts (top of engine.py — edit these)
`INK, NAVY, SURF1, SURF2, SURF3, LINE, BLUE, SKYBLUE, GOLD, CREAM, WHITE, MUTE, CAP, RED, GREEN,
BORDER1, BORDER2, LIGHTCHIP` — semantic colours (elevation: INK < SURF1 < SURF2 < SURF3).
`FAM_DISPLAY="Anton"`, `FAM_BODY="Barlow"`, `FAM_MONO="IBM Plex Mono"`. `FONTS`/`ICONS` dirs.

## Core helpers
- `txt(x,y,s,size,fill,family,weight,anchor,spacing,opacity,filt)` — one text run. `filt` adds a
  glow filter: `"hglow"` (blue), `"hglowG"` (gold), `"hglowR"` (red).
- `rich(x,y,segs,anchor)` — ONE line of **mixed colour/size/weight** text. `segs=[{t,fill,size,
  weight,family,glow}]`. Preserves spaces. Use for spicy emphasis ("the **STORY**…").
- `wrap(text, font_path, size, maxwidth)` → list of lines (Pillow-measured).
- `rrect`, `line`, `pill`, `arrow` — primitives.
- `ensure_icon(name, coll="logos")` — ⭐ **fetch ANY brand/tech logo by name from the internet**
  (Iconify) into the cache and return its key. Pick names by the deck's **topic** (nothing is
  hardcoded): `ensure_icon("stripe")`, `ensure_icon("react")`, `ensure_icon("openai-icon")`.
  Browse names at https://icon-sets.iconify.design/logos/ . Returns `None` if not found.
- `icon(key_or_path, x,y,w,h)` — embed an SVG logo (from a key returned by `ensure_icon`, or path).
- `logo_chip(cx,cy,size,key)` — logo on a **white rounded tile** (use for dark logos like AWS).
- `badge(cx,cy,d,key)` — logo on a **white circle** (use inside pods/boxes; the ONE consistent
  way to place logos in diagrams).
- `stat(cx,y,big,label,color,size)` — huge glowing number + caption (e.g. "10,000").
- `card(x,y,w,h,label,sub,icon_key=,glyph=,accent=)` — elevated card with logo/glyph + labels.
- glyphs (line-art, brand-coloured): `server, cloud, box, thermostat, bulb, lock, counter,
  warning, building, crowd` — call `GLYPH["server"](cx,cy,scale,color)`.

## Cinematic layer (automatic via `page()`)
`page(body, defs="", bg="url(#bg)", glow=True, topic="", page_no=None, cine=True)` wraps a slide
with: gradient background, optional gold **sun glow**, **film grain + vignette + corner frame
ticks** (`cine=True`), and a **brand footer** (`● <wordmark>` + topic + page number). Set the
wordmark in `footer()`. Pass `bg=None` for full-bleed photo slides.

## Layouts (compose these)
- `title_slide(headline_lines, subtitle, kicker, poster=None, topic=, page_no=)` — hero title;
  `poster` (a data-uri) frames an image on the right.
- `divider(part_label, title_lines, blurb="", topic=, page_no=)` — section break.
- `statement(big_lines, sub="", accent=GOLD, page_no=)` — big centred line(s) + sub. Prefix a
  line with `*` to colour it `accent` + glow.
- `statement_icon(big_lines, sub, glyph_svg, page_no=)` — statement with a glowing glyph on top
  (keeps transition beats visual, not bare text). Pass e.g. `GLYPH["bulb"](W/2,288,1.1)`.
- `diagram_slide(kicker, title, diagram_inner_svg, caption="", page_no=)` — header + your
  diagram + caption. Build `diagram_inner_svg` from cards/glyphs/badges/arrows.
- `photo_hero(uri, kicker, big_lines, sub="", align="left|center", scrim="L|R|Full", page_no=)`
  — full-bleed cinematic photo + legibility scrim + headline glow. `uri` = `data_uri(path)`.
- `split_photo(uri, kicker, title, body_paras, photo_side="right", page_no=)` — half photo, half
  text on the brand gradient.

## Build & assemble
- `render(svg, name)` → returns the PNG path.
- `build_pptx(items, out_path)` — `items` = list of `(name, png_or_gif_path, is_gif)`; places each
  full-bleed on a 13.333×7.5in slide, adds a fade transition. GIFs embed and animate in Present mode.
- `contact_sheet(png_paths, out_path, cols=4)` — QA grid.

## Minimal example
```python
import engine as E
from engine import *
S = [
  ("01_title", lambda p: title_slide(["THE STORY","BEHIND X"],"a subtitle","KICKER", page_no=p)),
  ("02_stmt",  lambda p: statement(["You've felt this."], "one punchy sub-line.", page_no=p)),
  ("03_diag",  lambda p: diagram_slide("kicker","A diagram",
       card(440,250,400,200,"Service","one stable address", glyph="box"), "caption", page_no=p)),
]
pngs=[]
for i,(n,fn) in enumerate(S): pngs.append((n, render(fn(i+1), n), False))
build_pptx(pngs, "out/Deck.pptx"); contact_sheet([p for _,p,_ in pngs], "out/_sheet.png")
```
Diagram builders (cluster/flow/comparison/etc.) are project-specific — compose them from
`card`, `badge`, `logo_chip`, `arrow`, `rrect`, glyphs. Keep each diagram simple and readable.
