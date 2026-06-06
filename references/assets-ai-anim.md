# Assets: icons, AI hero images, Eraser diagrams, GIF animations

Gather assets ONLY after the vertical slice is approved. Aim for: real logos, cinematic
photos/AI heroes, authentic diagrams, and 1–5 animations for the standout moments.

## 1. Real logos / icons — fetched by TOPIC (nothing hardcoded) ⭐
The skill bundles **no** logos. Given the deck's topic, YOU decide which brand/tech logos are
relevant and pull them from the internet on demand with `engine.ensure_icon(name)`, which fetches
full-colour SVGs from **Iconify** (thousands of brands) into the local `icons/` cache and returns
a key for `icon()`/`logo_chip()`/`badge()`.
```python
from engine import ensure_icon, logo_chip
# a fintech deck:
logo_chip(cx, cy, 110, ensure_icon("stripe"))
logo_chip(cx, cy, 110, ensure_icon("visa"))
# an AI deck:    ensure_icon("openai-icon"), ensure_icon("pytorch"), ensure_icon("huggingface")
# a web deck:    ensure_icon("react"), ensure_icon("nextjs-icon"), ensure_icon("vercel")
# a data deck:   ensure_icon("snowflake-icon"), ensure_icon("postgresql"), ensure_icon("apache-kafka")
```
- **Find the exact name** at https://icon-sets.iconify.design/logos/ (the full-colour `logos:` set).
  Brand marks often end in `-icon` (e.g. `docker-icon`, `openai-icon`, `nextjs-icon`).
- Other collections via the `coll=` arg: `simple-icons` (monochrome, recolour as needed),
  `devicon`, `skill-icons`. `ensure_icon` returns `None` if a name doesn't exist — try another.
- **Workflow:** from the topic, list the 4–10 relevant tools/brands → `ensure_icon` each →
  place with `logo_chip()` (white tile, best for dark wordmarks) or `badge()` (white circle).
- Non-logo art (people, scenes, objects): use AI hero images (§2) or free stock (Openverse).

## 2. Cinematic photos / AI hero images (OpenAI)
- `scripts/aiimg.py` wraps OpenAI image gen (`gpt-image-1`, falls back to `dall-e-3`). It reads
  `OPENAI_API_KEY` from env or a project `.env`, caches by filename, and never prints the key.
- ⭐ **Generate BACKGROUNDS with NO text**, then overlay crisp text with the engine. Always end
  prompts with: *"…NO text, NO letters, NO logos. Negative space on the LEFT for a title. 16:9."*
- Lock a house style across all images (one `STYLE` suffix in aiimg.py): a cinematic grade
  (e.g. "deep navy shadows + molten gold highlights, high contrast, film still") so every image
  feels like one film. For a recurring character, describe them identically every time.
- Sizes: `1536x1024` (gpt-image-1) / `1792x1024` (dall-e-3), quality `high`/`hd`.
- Usage: `python aiimg.py "a prompt" myname` → saves `assets/ai/myname.png`. In a slide:
  `photo_hero(data_uri("assets/ai/myname.png"), kicker, ["Big line"], "sub", scrim="Full")`.
- Free stock alternative (no key): Openverse API `https://api.openverse.org/v1/images/?q=...`.

## 3. Authentic architecture diagrams — two routes
**(a) Compose with real icons in the engine** (always available): build from `card`, `badge`,
`logo_chip`, `arrow`, `rrect`, glyphs. Best when you want the deck's exact cinematic style.

**(b) Eraser MCP** (if connected — `claude mcp add --transport http eraser https://app.eraser.io/api/mcp`):
gives the *official* CNCF/AWS/Docker icon set.
- `create_diagram(text=…, diagramType="cloud-architecture-diagram")` = AI generation (uses Eraser
  AI credits). `manually_create_diagram(fileId, diagramType, code)` writes **Eraser DSL verbatim
  = FREE, no credits** — prefer this once you know the DSL.
- Eraser cloud-architecture DSL:
  ```
  colorMode: bold
  styleMode: shadow      // shadow = more depth; pairs well with dark decks
  typeface: clean
  direction: down
  title My Diagram
  Group [icon: aws, color: orange] { Node A [icon: aws-ec2]  Node B [icon: server] }
  Pod [icon: k8s-pod, color: blue]
  A > B: label           //  >  edge,   <>  bidirectional
  ```
  Icons: `k8s-pod, k8s-node, k8s-control-plane, k8s-api-server, k8s-etcd, docker, aws, aws-ec2,
  aws-elb, server, database, user, users, globe`.
- `export_diagram(fileId, diagramId, format="png", theme="dark", background=false/true)` → PNG
  URL (rendering is FREE). `background:false` = transparent (blends on navy, but plain icons can
  go dark); `background:true` = a panel (icons stay colourful). Download the URL and place it.
- ⚠️ Eraser style differs from the engine's cinematic look — keep Eraser diagrams in a clearly-
  separated section, or restyle (shadow + consistent bg) so they don't look like a foreign doc.

## 4. GIF animations (PowerPoint plays them in Present mode) ⭐
- `scripts/anim.py` renders a list of SVG frames → a looping GIF via Pillow. Each frame is a
  full 1280×720 engine slide (title + the animated stage + a caption that changes per frame).
- Great "wow" moments: a thing crashes → gets replaced (self-healing); a bar rises → boxes
  multiply (auto-scaling); requests flow to free nodes (load-balancing); items swap one-by-one
  (rolling update); a new item is placed (scheduling).
- Embed: in the slide list use `("name", ("__GIF__", "out/anim_x.gif"))`; `build_pptx` places the
  GIF full-bleed. Keep frames ≤ ~16 and tune per-frame durations for readable pacing.
