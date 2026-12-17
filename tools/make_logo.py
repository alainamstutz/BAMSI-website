"""Generate BAMSI logo SVGs (concept A: influenza virion with a forest plot core).
Text is converted to outlines (Figtree, SIL OFL 1.1) so the SVGs need no fonts."""
import sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONT, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)

def load(w):
    return instantiateVariableFont(TTFont(FONT), {"wght": w})

BOLD, SEMI = load(700), load(600)

def text_path(font, s, x, y, size, tracking):
    """Return (svg path d, end x) for string s with baseline at y."""
    gs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
    upm = font["head"].unitsPerEm
    k = size / upm
    pen = SVGPathPen(gs)
    cx = x
    for ch in s:
        g = cmap[ord(ch)]
        tp = TransformPen(pen, (k, 0, 0, -k, cx, y))
        gs[g].draw(tp)
        cx += hmtx[g][0] * k + tracking
    return pen.getCommands(), cx - tracking


def mark(ring, plot, diamond, null):
    """Icon centred on (60, 60) in a 120 x 120 box."""
    spikes = "".join(
        f'<g transform="rotate({a})"><line x1="41.5" y1="0" x2="49.5" y2="0"/>'
        f'<circle cx="54" cy="0" r="4.6" fill="{ring}" stroke="none"/></g>'
        for a in range(0, 360, 36))
    return f'''<g transform="translate(60 60)" stroke-linecap="round">
    <g fill="none" stroke="{ring}">
      <circle r="38" stroke-width="5.5"/>
      <g stroke-width="4.5">{spikes}</g>
    </g>
    <line x1="4" y1="-27" x2="4" y2="27" stroke="{null}" stroke-width="2" stroke-dasharray="3.5 3.5"/>
    <g stroke="{plot}" fill="{plot}" stroke-width="3">
      <line x1="-21" y1="-17" x2="13" y2="-17"/><rect x="-7.5" y="-20.5" width="7" height="7" stroke="none"/>
      <line x1="-12" y1="-5" x2="21" y2="-5"/><rect x="-0.5" y="-10" width="10" height="10" stroke="none"/>
      <line x1="-19" y1="7" x2="9" y2="7"/><rect x="-7" y="4" width="6" height="6" stroke="none"/>
    </g>
    <polygon points="-16,19 -2,13 12,19 -2,25" fill="{diamond}"/>
  </g>'''


PALETTES = {
    # for white / light backgrounds
    "dark":  dict(ring="#1B6F8E", plot="#0E3A47", diamond="#6E44C2", null="#1B6F8E", word="#0E3A47", tag="#1B6F8E"),
    # for the dark-teal navbar and dark backgrounds
    "light": dict(ring="#7CC4DE", plot="#FFFFFF", diamond="#C3A6F5", null="#7CC4DE", word="#FFFFFF", tag="#7CC4DE"),
}

word_d, word_end = text_path(BOLD, "BAMSI", 136, 72, 60, 5)
tag_d, tag_end = text_path(SEMI, "BALOXAVIR META-ANALYSIS IN SEVERE INFLUENZA", 138, 97, 13.2, 0.9)


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h}" '
            f'role="img" aria-label="{title}"><title>{title}</title>\n{body}\n</svg>\n')

TITLE = "BAMSI – BAloxavir Meta-analysis in Severe Influenza"
for name, p in PALETTES.items():
    m = mark(p["ring"], p["plot"], p["diamond"], p["null"])
    # full lockup: mark + wordmark + tagline
    full_w = max(word_end, tag_end) + 14
    body = m + f'\n<path fill="{p["word"]}" d="{word_d}"/>\n<path fill="{p["tag"]}" d="{tag_d}"/>'
    open(f"{OUT}/bamsi_logo_{name}.svg", "w").write(svg(full_w, 120, body, TITLE))
    # compact lockup (navbar): mark + wordmark only
    body = m + f'\n<path fill="{p["word"]}" d="{text_path(BOLD, "BAMSI", 136, 81, 60, 5)[0]}"/>'
    open(f"{OUT}/bamsi_logo_compact_{name}.svg", "w").write(svg(word_end + 14, 120, body, "BAMSI"))
    # icon only
    open(f"{OUT}/bamsi_icon_{name}.svg", "w").write(svg(120, 120, m, "BAMSI"))

print("done", round(word_end), round(tag_end))
