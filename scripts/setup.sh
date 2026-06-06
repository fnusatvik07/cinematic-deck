#!/usr/bin/env bash
# One-time setup for the cinematic-deck skill: venv, fonts, starter icons.
# Safe to re-run (idempotent-ish). Requires: python3, curl, and rsvg-convert on PATH.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
cd "$HERE"

echo "==> Checking rsvg-convert (required for SVG->PNG)…"
if ! command -v rsvg-convert >/dev/null 2>&1; then
  echo "   MISSING. Install it:  brew install librsvg   (mac)  |  apt-get install librsvg2-bin (linux)"
fi

echo "==> Creating venv with python-pptx + Pillow…"
python3 -m venv .venv
./.venv/bin/pip -q install --upgrade pip
./.venv/bin/pip -q install python-pptx pillow
./.venv/bin/python -c "import pptx,PIL;print('   ok: python-pptx',pptx.__version__,'Pillow',PIL.__version__)"

echo "==> Downloading fonts -> ./fonts and installing for rsvg…"
mkdir -p fonts icons
gf="https://github.com/google/fonts/raw/main"
dl(){ curl -fsSL -o "fonts/$2" "$1" && echo "   $2" || echo "   FAILED $2"; }
dl "$gf/ofl/anton/Anton-Regular.ttf" "Anton-Regular.ttf"
for w in Regular Medium SemiBold Bold; do dl "$gf/ofl/barlow/Barlow-$w.ttf" "Barlow-$w.ttf"; done
for w in Regular SemiBold; do dl "$gf/ofl/ibmplexmono/IBMPlexMono-$w.ttf" "IBMPlexMono-$w.ttf"; done
# install for the system font cache so rsvg-convert can resolve the families
if [ -d "$HOME/Library/Fonts" ]; then cp fonts/*.ttf "$HOME/Library/Fonts/" 2>/dev/null || true; fi
if command -v fc-cache >/dev/null 2>&1; then
  mkdir -p "$HOME/.fonts"; cp fonts/*.ttf "$HOME/.fonts/" 2>/dev/null || true; fc-cache -f >/dev/null 2>&1 || true
fi

echo "==> Icons are NOT bundled — they are fetched on demand by TOPIC."
mkdir -p icons   # local cache; engine.ensure_icon('<name>') fills it from Iconify
echo "   icons/ is just a cache. Per deck, call engine.ensure_icon('stripe'), ('react'),"
echo "   ('openai-icon'), etc. — whatever logos the topic needs (https://icon-sets.iconify.design/logos/)."

echo ""
echo "DONE. In your project build dir:  cp $HERE/engine.py .  (and aiimg.py / anim.py if needed)"
echo "Point engine.FONTS/ICONS at $HERE/fonts and $HERE/icons, or copy them next to engine.py."
