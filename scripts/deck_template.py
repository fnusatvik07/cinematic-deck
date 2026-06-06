"""PROJECT DECK SCAFFOLD — copy next to engine.py, fill SLIDES, run:  python deck.py

This captures the whole assemble step: auto-numbered slides (insert anywhere, never renumber),
GIF embedding, contact sheet for QA, and BOTH a full-quality and a compressed .pptx for delivery.
Edit the PALETTE/WORDMARK at the top of engine.py first; gather logos with ensure_icon().
"""
import os
os.environ.setdefault("CINEDECK_WORDMARK", "yourbrand")   # footer wordmark
os.environ.setdefault("CINEDECK_OUT", "out")
import engine as E
from engine import *                       # W,H, colours, layouts, helpers, ensure_icon, …
# import diagrams as D                      # optional: your project diagram builders
# from aiimg import gen                      # optional: AI hero backgrounds (needs OPENAI_API_KEY)

POSTER = None  # e.g. data_uri("assets/poster.png") to frame on the title slide

def hero(name):  # convenience: a data-uri for an AI/stock image in assets/ai or assets/
    return data_uri(os.path.join("assets", name))

# ---- example diagram (replace with your topic's diagrams — see references/diagram-recipes.md) --
def example_diagram():
    return card(440, 250, 400, 200, "A Thing", "one-line description", glyph="box")

# ---- THE DECK (order == page number; insert anywhere, numbering auto-derives) -------------------
SLIDES = [
    ("01_title",  lambda p: title_slide(["YOUR BIG", "HEADLINE"], "a subtitle",
                                         "KICKER · 90 MIN", poster=POSTER, page_no=p)),
    ("02_hook",   lambda p: statement(["You have felt this."],
                                       "one punchy sub-line that sets up the problem.", page_no=p)),
    ("03_div",    lambda p: divider("PART ONE", ["THE", "PROBLEM"],
                                    "one line of context.", page_no=p)),
    ("04_diagram",lambda p: diagram_slide("kicker", "A diagram title",
                                          example_diagram(), "a caption.", page_no=p)),
    ("05_stat",   lambda p: statement(["*97%"], "a stat that lands.", page_no=p)),
    # ("06_anim", ("__GIF__", "out/anim_x.gif")),         # GIF slide (see scripts/anim.py)
    # ("07_photo",lambda p: photo_hero(hero("ai/scene.png"),"kicker",["Big line"],"sub",scrim="Full",page_no=p)),
    ("99_close",  lambda p: statement(["The one", "*sentence."],
                                      "the takeaway they repeat.", page_no=p)),
]

def build():
    items = []
    for i, (name, fn) in enumerate(SLIDES):
        p = i + 1
        if isinstance(fn, tuple) and fn and fn[0] == "__GIF__":
            items.append((name, fn[1], True))
        else:
            items.append((name, render(fn(p), name), False))
        print(p, name)
    stills = [path for _, path, g in items if not g]
    contact_sheet(stills, os.path.join(E.OUT, "_contact_sheet.png"))   # QA first!
    build_pptx(items, os.path.join(E.OUT, "Deck.pptx"))                 # full quality
    build_pptx(items, os.path.join(E.OUT, "Deck_compressed.pptx"), jpeg=82)  # shareable
    print("\nDone -> out/Deck.pptx (+ _compressed) + out/_contact_sheet.png")
    print("Review the contact sheet, then spot-check full-res PNGs before sending.")

if __name__ == "__main__":
    build()
