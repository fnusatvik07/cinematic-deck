---
name: cinematic-deck
description: Use when the user wants a polished, cinematic, on-brand slide deck or PowerPoint (.pptx) built from a brief, topic, transcript, or poster — especially story-driven explainer / workshop / keynote decks, or any time they say "make it beautiful / cinematic / not generic / not basic". Produces pixel-perfect branded slides via an SVG→PNG→.pptx pipeline with real logos, AI hero images, architecture diagrams, embedded GIF animations, and a consistent cinematic style. Not for quick throwaway bullet decks.
license: MIT
metadata: {"emoji":"🎬","platforms":["macos","linux"],"requires":{"bins":["rsvg-convert"],"python":["python-pptx","Pillow"]},"optional":{"env":["OPENAI_API_KEY"],"mcp":["eraser"]},"tags":["pptx","powerpoint","slides","deck","presentation","design","svg","cinematic","story"]}
---

# Cinematic Deck Builder

A repeatable SOP for building genuinely beautiful, **story-first** slide decks as real `.pptx`
files. The core trick that makes this work and beats native PowerPoint:

> **Author each slide as an SVG → render it to a crisp PNG with `rsvg-convert` → place it
> full-bleed into a `.pptx` with `python-pptx`.**

This gives total design control (gradients, glow, film grain, real logos, diagrams, embedded
GIF animations) and pixel-perfect, previewable, on-brand slides — far beyond stock layouts.
Text is rendered into the image, so keep the editable `.svg`/`.py` sources for re-rendering.

## When to use
- Story / explainer / workshop / keynote decks where **design quality matters**.
- Built from a brief, topic, transcript, or an existing poster/brand to match.
- Any time the user says "make this beautiful / cinematic / premium / not generic".
- NOT for a quick 5-bullet internal deck — use plain `python-pptx` text layouts for that.

## Prerequisites (run once per machine)
```
bash <skill>/scripts/setup.sh        # venv (python-pptx, Pillow) + fonts.  Logos are NOT bundled —
                                     # they're fetched per-topic via engine.ensure_icon("<name>").
```
Also needs **`rsvg-convert`** on PATH (`brew install librsvg` / `apt install librsvg2-bin`).
Optional: **`OPENAI_API_KEY`** (env or project `.env`) for AI hero images; the **Eraser MCP**
for authentic, logo-accurate architecture diagrams.

## The workflow — follow in order
1. **Brief & brand.** Read the source (brief/transcript/poster). Extract a palette from any
   poster/logo with Pillow; pick fonts. Write the **narrative spine first** — never jump to
   slides. → `references/methodology.md`
2. **Stand up the engine.** Copy `scripts/engine.py` + `scripts/deck_template.py` (→ `deck.py`)
   into the project build dir; set the brand palette + fonts at the top of `engine.py`.
   → `references/engine-api.md`
3. **Vertical slice FIRST.** Build ~8–10 slides covering every layout type, render to PNG, QA
   visually (contact sheet + a few full-res), and **get approval. Lock the look before mass-
   producing.** This single step prevents almost all wasted work.
4. **Gather assets** (only after the look is approved): real logos/icons, AI hero images
   (backgrounds with NO text), diagrams, animations. → `references/assets-ai-anim.md`
5. **Mass-produce.** Define the full deck as a list of `(name, fn)` where `fn = lambda p: ...`
   takes the page number — so numbering auto-derives and inserting slides never renumbers.
6. **QA loop.** Render a contact sheet → spot-check full-res → fix contrast/overlap/spacing →
   re-render. → `references/qa-delivery.md`
7. **Assemble & deliver.** Full-bleed PNGs (+ GIFs) into `.pptx` with fade transitions; offer a
   compressed version; open with a **fresh filename** (PowerPoint won't reload an open file).

## Read on demand (progressive disclosure — keep context light)
- **`references/methodology.md`** — full SOP, the narrative-spine method, principles, gotchas.
- **`references/engine-api.md`** — engine layouts, helpers, glyphs, cinematic effects, palette.
- **`references/assets-ai-anim.md`** — icons, AI images (OpenAI), Eraser MCP, GIF animations.
- **`references/qa-delivery.md`** — vertical slice, QA checklist, assembly, compression, delivery.
- **`references/diagram-recipes.md`** — copy-paste diagram patterns (flow, comparison, nested,
  grid, radial, stat-row, timeline, stack) for ANY topic. **Read this whenever you build a diagram.**
- **`scripts/engine.py`** — the reusable SVG→PNG→pptx engine (copy into the project build dir).
- **`scripts/deck_template.py`** — runnable project scaffold (auto-numbered slides + GIF embed +
  contact sheet + full & compressed `.pptx`). **Copy this as the project's `deck.py` and fill it.**
- **`scripts/aiimg.py`** — OpenAI hero-image generation (art-directed, cached, no baked text).
- **`scripts/anim.py`** — SVG-frames → looping GIF (PowerPoint plays GIFs in Present mode).

## Principles that make decks land (the *why*)
- **Feel the problem before the solution** (story decks): each concept arrives as relief.
- **Elevation system for contrast:** every surface clearly lighter than the one beneath. Never dark-on-dark.
- **Topic-driven logos:** never hardcode logos — from the topic, `ensure_icon("<name>")` pulls the relevant ones from the internet; place them on light chips so dark wordmarks read.
- **No AI-rendered text:** generate AI *backgrounds* without text; overlay crisp text in the engine.
- **Cinematic layer:** film grain + vignette + corner frame + headline glow + glowing stat callouts + mixed-weight/mixed-color type.
- **Vertical slice → approve → mass-produce.** Never build 70 slides before the look is locked.
- **Auto-number slides** (lambdas) so inserts never break page numbers.
