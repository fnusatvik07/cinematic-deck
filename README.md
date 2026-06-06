# 🎬 Cinematic Deck

A **Claude Code skill** that builds genuinely beautiful, **story-first** slide decks as real
`.pptx` files — on *any* topic, with real logos, AI hero images, architecture diagrams, embedded
GIF animations, and a consistent cinematic style.

The core trick (and why it beats stock PowerPoint):

> **Author each slide as an SVG → render to a crisp PNG with `rsvg-convert` → place it full-bleed
> into a `.pptx` with `python-pptx`.**

This gives total design control (gradients, glow, film grain, real logos, diagrams, animations)
and pixel-perfect, on-brand slides. Logos are **fetched per topic** from the internet — nothing
is hardcoded.

## Install
```bash
# 1) install as a Claude Code skill (clone into your skills dir)
git clone https://github.com/fnusatvik07/cinematic-deck ~/.claude/skills/cinematic-deck

# 2) optional: enable the /perfect-deck slash command
mkdir -p ~/.claude/commands && cp ~/.claude/skills/cinematic-deck/commands/perfect-deck.md ~/.claude/commands/

# 3) one-time setup (venv + fonts; icons are fetched on demand)
bash ~/.claude/skills/cinematic-deck/scripts/setup.sh
```

**Requirements**
- `rsvg-convert` — `brew install librsvg` (macOS) / `apt-get install librsvg2-bin` (Linux)
- Python 3 (the setup script makes a venv with `python-pptx` + `Pillow`)
- *Optional:* `OPENAI_API_KEY` for AI hero images; the **Eraser MCP** for official-icon diagrams

## Use
Inside Claude Code, either run:
```
/perfect-deck a 90-minute beginner workshop on <your topic>
```
…or just ask: *“make me a cinematic deck about X”* — the skill triggers automatically.

It will: extract the brand + write a narrative spine → stand up the engine → build a small
**vertical slice for your approval** → gather assets (topic logos, AI backgrounds, diagrams,
animations) → mass-produce → QA → assemble the final `.pptx` (plus a compressed version).

## How it works
1. **Brief & brand** — palette from a poster/logo (Pillow), fonts, narrative spine first.
2. **Engine** — `scripts/engine.py`: layouts, helpers, glyphs, and the cinematic layer
   (grain · vignette · frame · headline glow · stat callouts · mixed-weight type).
3. **Vertical slice → approve → mass-produce** — never build 70 slides before the look is locked.
4. **Assets** — `ensure_icon("stripe")` pulls any logo from Iconify; `aiimg.py` makes AI
   backgrounds (no baked text); `anim.py` builds GIFs that play in PowerPoint.
5. **Assemble** — full-bleed PNGs (+ GIFs) into `.pptx` with fade transitions, plus a compressed
   variant for sharing.

## Repo layout
```
SKILL.md                  # the skill entry (progressive disclosure)
references/               # methodology · engine-api · diagram-recipes · assets-ai-anim · qa-delivery
scripts/
  engine.py               # SVG→PNG→pptx engine (copy into a project)
  deck_template.py        # runnable project scaffold (→ deck.py)
  aiimg.py · anim.py       # AI hero images · GIF animations
  setup.sh                # venv + fonts (fonts/icons are gitignored; fetched at setup)
commands/perfect-deck.md  # /perfect-deck slash command
```

## Credits
- Fonts: **Anton**, **Barlow** (OFL) and **IBM Plex Mono** (OFL) via Google Fonts — fetched by `setup.sh`.
- Logos: fetched on demand from **Iconify** (`logos` set).

## License
MIT — see [LICENSE](LICENSE).
