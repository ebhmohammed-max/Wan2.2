#!/usr/bin/env python3
"""Procedural, code-drawn Game of Thrones map bases (replaces the AI raster bases).

Every pixel of the map is drawn here from vector shapes: parchment, sea, continents,
the Wall, mountains, forests and rivers. Nothing is ever misspelled or misplaced by an
image model, and named locations in got004_maps.py land on coordinates I control, so
pins/labels always line up with the geography.

Canonical canvas: 1536 x 1024 (matches the coordinate space the SCENES use).

    from got004_mapbase import westeros, essos
    im = westeros()          # PIL RGB 1536x1024
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

W, H = 1536, 1024

# palette --------------------------------------------------------------------------------------------
SEA = (96, 132, 162)          # muted parchment-blue sea
SEA_D = (74, 110, 140)        # deeper sea / shading
LAND = (188, 172, 128)        # aged land
LAND_D = (158, 142, 102)      # land shade
LAND_E = (140, 126, 88)       # coastline stroke
ICE = (214, 224, 236)         # the Wall
ICE_D = (150, 170, 190)
MOUNT = (120, 104, 84)        # mountain shading
FOREST = (110, 126, 88)       # forest green-brown
RIVER = (120, 150, 170)       # river blue
SAND = (196, 180, 140)        # Dorne desert tan


def _noise(w, h, rng, sigma):
    return rng.normal(0, sigma, (h, w))


def _polygon(d, pts, fill, outline=None, width=2):
    d.polygon(pts, fill=fill, outline=outline)
    if outline is not None and width:
        d.line(pts + [pts[0]], fill=outline, width=width, joint='curve')


def parchment(w=W, h=H):
    """Warm parchment base with grain + soft vignette + faint stains."""
    rng = np.random.default_rng(11)
    arr = np.full((h, w, 3), (232, 219, 192), np.float32)
    arr += _noise(w, h, rng, 9.0)[..., None]
    # faint large-scale mottling
    mot = np.zeros((h, w), np.float32)
    for _ in range(60):
        cx, cy = rng.integers(0, w), rng.integers(0, h)
        r = rng.integers(80, 260)
        yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
        m = np.clip(1 - np.sqrt(xx ** 2 + yy ** 2) / r, 0, 1)
        x0, y0 = cx - r, cy - r
        x0, y0 = max(0, x0), max(0, y0)
        mx, my = min(w, x0 + 2 * r), min(h, y0 + 2 * r)
        if mx > x0 and my > y0:
            mot[y0:my, x0:mx] += m[:my - y0, :mx - x0] * rng.uniform(0.0, 0.10)
    arr += mot[..., None] * np.array((250, 238, 208), np.float32)
    # warm vignette
    yy, xx = np.mgrid[0:h, 0:w]
    dx = (xx - w / 2) / (w / 2)
    dy = (yy - h / 2) / (h / 2)
    r = np.sqrt(dx ** 2 + dy ** 2)
    vig = np.clip(1 - 0.34 * r ** 2.2, 0.62, 1.0)
    arr *= vig[..., None]
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    return im


def _sea(d):
    """Ocean fill + subtle wave hatching."""
    d.rectangle([0, 0, W, H], fill=SEA)
    rng = np.random.default_rng(5)
    for y in range(40, H, 26):
        for x in range(0, W, 90):
            if rng.random() < 0.5:
                d.arc([x, y, x + 46, y + 12], 180, 360, fill=SEA_D, width=2)
    d.rectangle([0, 0, W, H], fill=None)


def _land_fill(d, pts, fill=LAND, outline=LAND_E, ow=3):
    _polygon(d, pts, fill, outline, ow)


def _mountains(d, pts, color=MOUNT):
    for (x, y, s) in pts:
        s = s * 1.0
        d.polygon([(x, y), (x - s * 0.55, y + s), (x - s * 0.18, y + s),
                   (x + s * 0.18, y + s), (x + s * 0.55, y + s)], fill=color)
        d.line([(x, y), (x - s * 0.18, y + s), (x + s * 0.18, y + s), (x, y)],
               fill=(90, 80, 66), width=1)
        # snow cap
        d.polygon([(x, y), (x - s * 0.16, y + s * 0.45), (x + s * 0.16, y + s * 0.45)],
                  fill=(226, 232, 238))


def _forest(d, pts, color=FOREST):
    for (x, y) in pts:
        d.polygon([(x, y - 7), (x - 6, y + 3), (x + 6, y + 3)], fill=color)


def _river(d, pts, width=4):
    d.line(pts, fill=RIVER, width=width, joint='curve')
    for i in range(0, len(pts) - 2):
        d.line([pts[i], pts[i + 1]], fill=(150, 175, 195), width=1)


def _wall(d, x0, x1, y, th=26):
    """The Wall: a thick pale band with crenellations along the top."""
    d.rectangle([x0, y, x1, y + th], fill=ICE, outline=ICE_D, width=2)
    # shading
    d.rectangle([x0, y, x1, y + th * 0.4], fill=(232, 238, 244))
    # crenellations
    step = 46
    cx = x0
    while cx < x1 - 20:
        d.rectangle([cx, y - 16, cx + 26, y], fill=ICE, outline=ICE_D, width=2)
        cx += step
    # ice glow at the base
    d.rectangle([x0, y + th, x1, y + th + 6], fill=(190, 206, 222))


# Westeros geography (canonical coordinates). Schematic, self-consistent with the
# named-location pins in got004_maps.py. ------------------------------------------------------------
WEST_LAND = [
    (120, 40), (92, 200), (118, 372), (168, 512), (232, 590), (312, 668),
    (448, 772), (588, 742), (668, 664), (722, 560), (762, 442), (772, 300),
    (772, 120), (772, 40),
]
# the north-east finger where the Wall's east end meets the sea
WEST_LAND += [(772, 40), (700, 40)]
# Iron Islands (a blob west of Westeros, in the sea)
IRON_ISLE = [(150, 560), (200, 548), (246, 572), (250, 612), (206, 640), (158, 624)]
# Narrow Sea wedge (overwrites land between Westeros east coast and Essos)
NARROW = [(720, 120), (772, 120), (772, 300), (762, 442), (820, 400),
          (860, 320), (880, 200), (840, 120), (760, 96)]

# Essos geography --------------------------------------------------------------------------------------
ESS_LAND = [
    (900, 40), (860, 240), (884, 420), (940, 520), (1024, 600), (1108, 700),
    (1240, 820), (1380, 890), (1498, 820), (1510, 600), (1470, 400), (1420, 160),
    (1320, 60),
]
# a strait that separates Essos north from the mainland
ESS_STRAIT = [(900, 60), (980, 120), (1000, 220), (940, 260), (884, 200), (884, 120)]


def _coast(d, pts, color=LAND_E):
    d.line(pts + [pts[0]], fill=color, width=4, joint='curve')


def westeros():
    """Full Westeros map: parchment, sea, continents, the Wall, mountains, rivers."""
    im = parchment()
    d = ImageDraw.Draw(im, 'RGBA')
    _sea(d)
    # land
    _land_fill(d, WEST_LAND)
    _land_fill(d, IRON_ISLE)
    # Narrow Sea overwrites the land between Westeros and Essos
    _sea_overlay = Image.new('RGBA', (W, H), SEA + (255,))
    dd = ImageDraw.Draw(_sea_overlay)
    _polygon(dd, NARROW, SEA, SEA_D, 3)
    im = Image.composite(_sea_overlay, im, _sea_overlay.split()[3])
    d = ImageDraw.Draw(im, 'RGBA')
    # Dorne (southern peninsula) re-tan
    _polygon(d, [(300, 690), (448, 772), (588, 742), (520, 700), (400, 690)], SAND, LAND_E, 3)
    # coastline strokes
    _coast(d, WEST_LAND)
    _coast(d, IRON_ISLE)
    # the Wall across the north
    _wall(d, 150, 772, 132)
    # mountains: the North (beyond the Wall) and the Mountains of Dorne
    _mountains(d, [(300, 70, 30), (360, 88, 26), (420, 64, 32), (480, 92, 28),
                   (540, 72, 30), (600, 96, 26), (660, 74, 30), (520, 720, 22),
                   (560, 740, 20), (600, 718, 22)])
    # forests of the haunted forest + westerlands
    _forest(d, [(220, 260), (260, 240), (300, 270), (340, 250), (380, 280), (250, 330),
                (290, 350), (330, 320), (380, 360), (420, 330), (180, 420), (210, 460),
                (240, 430), (270, 480), (460, 560), (490, 590), (520, 555), (550, 600)])
    # rivers
    _river(d, [(470, 132), (470, 220), (480, 300), (470, 420), (460, 520), (470, 640)])
    _river(d, [(620, 620), (580, 560), (540, 500), (500, 460), (460, 430)])
    _river(d, [(300, 600), (340, 640), (380, 700)])
    # the Gift (south of the Wall, a shaded band)
    d.rectangle([150, 160, 772, 232], fill=(214, 204, 176, 90))
    d.line([(150, 232), (772, 232)], fill=LAND_E, width=2)
    # compass rose (decorative, no text)
    cx, cy = W - 100, 104
    d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], outline=(120, 104, 70), width=3)
    d.polygon([(cx, cy - 44), (cx - 12, cy), (cx, cy + 8), (cx + 12, cy)], fill=(150, 128, 80))
    d.polygon([(cx, cy + 44), (cx - 12, cy), (cx, cy - 8), (cx + 12, cy)], fill=(150, 128, 80))
    return im


def essos():
    """Essos map: parchment, sea, continent, Hardhome on the north-west coast."""
    im = parchment()
    d = ImageDraw.Draw(im, 'RGBA')
    _sea(d)
    _land_fill(d, ESS_LAND)
    # the strait
    _sea_overlay = Image.new('RGBA', (W, H), SEA + (255,))
    dd = ImageDraw.Draw(_sea_overlay)
    _polygon(dd, ESS_STRAIT, SEA, SEA_D, 3)
    im = Image.composite(_sea_overlay, im, _sea_overlay.split()[3])
    d = ImageDraw.Draw(im, 'RGBA')
    _coast(d, ESS_LAND)
    # mountains down the middle of Essos
    _mountains(d, [(1040, 220, 34), (1120, 260, 30), (1200, 240, 34), (1280, 280, 30),
                   (1360, 250, 32), (1160, 420, 28), (1240, 460, 26), (1320, 430, 28)])
    _forest(d, [(940, 520), (980, 560), (1020, 540), (1060, 590), (1100, 560),
                (960, 620), (1000, 660), (1040, 640), (1100, 700), (1140, 660)])
    _river(d, [(1080, 260), (1120, 360), (1160, 460), (1180, 560), (1200, 640)])
    _river(d, [(900, 380), (960, 440), (1020, 480)])
    # compass rose (decorative, no text)
    cx, cy = W - 100, 104
    d.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], outline=(120, 104, 70), width=3)
    d.polygon([(cx, cy - 44), (cx - 12, cy), (cx, cy + 8), (cx + 12, cy)], fill=(150, 128, 80))
    d.polygon([(cx, cy + 44), (cx - 12, cy), (cx, cy - 8), (cx + 12, cy)], fill=(150, 128, 80))
    return im


def banner(w=W, h=H):
    """Dark heraldic banner backdrop for the great-house sigil showcase."""
    rng = np.random.default_rng(23)
    arr = np.full((h, w, 3), (22, 17, 14), np.float32)
    arr += _noise(w, h, rng, 7.0)[..., None]
    # deep radial vignette so the centre reads as a lit banner
    yy, xx = np.mgrid[0:h, 0:w]
    dx = (xx - w / 2) / (w / 2)
    dy = (yy - h / 2) / (h / 2)
    r = np.sqrt(dx ** 2 + dy ** 2)
    g = np.clip(1 - 0.55 * r ** 2.0, 0.0, 1.0)
    arr = arr * (1 - g[..., None] * 0.5) + np.array((46, 34, 24), np.float32) * (g[..., None] * 0.5)
    # a soft gold frame inset
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([40, 40, w - 40, h - 40], outline=(196, 150, 60, 220), width=4)
    d.rectangle([52, 52, w - 52, h - 52], outline=(196, 150, 60, 90), width=2)
    return im


if __name__ == '__main__':
    import sys, pathlib
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
    westeros().save(str(out / 'WEST_PROC.jpg'), quality=92)
    essos().save(str(out / 'ESS_PROC.jpg'), quality=92)
    banner().save(str(out / 'BANNER_PROC.jpg'), quality=92)
    print('wrote WEST_PROC.jpg, ESS_PROC.jpg, BANNER_PROC.jpg')
