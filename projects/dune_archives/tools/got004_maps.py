#!/usr/bin/env python3
"""GOT004 code-animated maps (M01-M05) and in-world document mockups (K01-K05).

Base art is text-free (19_batches/GOT004/maps_base/*.jpg, copied from the GOT003 base set); EVERYTHING
readable - names, routes, pins, ink writing - is drawn here, so nothing is ever misspelled by an image model.

Beats are timed to the narration: a cue is either seconds from the shot start (float) or a spoken word
('Winterfell', 'Wall#2' = 2nd occurrence, 'dragon+0.4' = offset) resolved against GOT004_timeline.json words
inside that shot's window. Clip length = the shot's on-screen length (+0.4 s), so render_v2.py streams it 1:1.

  EP=GOT004 python tools/got004_maps.py            # render all to 19_batches/GOT004/maps/
  EP=GOT004 python tools/got004_maps.py M02 K03    # render some
  EP=GOT004 python tools/got004_maps.py --frames M02   # QC contact sheet only (6 frames), no mp4
"""
import functools, json, math, os, pathlib, re, subprocess, sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'data'))
import got004 as D  # noqa: E402

try:
    import imageio_ffmpeg
    FF = imageio_ffmpeg.get_ffmpeg_exe()
except Exception:  # pragma: no cover
    FF = 'ffmpeg'

BASE = ROOT / '19_batches/GOT004/maps_base'
SIGIL_DIR = ROOT / '19_batches/GOT004/sigils'
OUT = ROOT / '19_batches/GOT004/maps'
FD = ROOT / 'templates/fonts'
TL = json.load(open(ROOT / '22_edit/GOT004/GOT004_timeline.json'))
W, H, FPS, SS = 1920, 1080, 24, 1.5

INK = (52, 34, 18)
BROWN = (96, 62, 30)
RED = (150, 22, 18)
BLOOD = (120, 10, 10)
GOLD = (196, 150, 60)
GREEN = (40, 110, 52)
BLACK = (18, 14, 12)
HALO = (238, 224, 190)
ICE = (150, 180, 210)
PALE = (228, 236, 244)
PROV_MAP = 'SCHEMATIC  ·  AFTER THE MAPS IN THE BOOKS'
PROV_DOC = 'RECONSTRUCTED DOCUMENT  ·  ILLUSTRATIVE'


@functools.lru_cache(None)
def font(name, size):
    f = {'cinzel': 'Cinzel-VF.ttf', 'corm': 'CormorantGaramond-Italic-VF.ttf'}[name]
    ft = ImageFont.truetype(str(FD / f), max(6, int(round(size))))
    if name == 'cinzel':
        try:
            ft.set_variation_by_axes([600])
        except Exception:  # noqa
            pass
    return ft


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


# ----------------------------------------------------------------------------------------------- cues
def norm(w):
    w = re.sub(r"[^a-z0-9']", '', w.lower())
    return w[:-2] if w.endswith("'s") else w.rstrip("'")


class Cues:
    def __init__(self, key):
        sh = [s for s in TL['shots'] if s['key'] == f'MAP:{key}']
        if not sh:
            raise KeyError(f'{key}: not in timeline')
        self.t0 = sh[0]['t0']
        self.dur = max(s['t1'] - s['t0'] for s in sh) + 0.4
        self.words = [(norm(w), a - self.t0) for w, a, b in TL['words'] if self.t0 - 0.05 <= a < self.t0 + self.dur]

    def __call__(self, c):
        if c is None or isinstance(c, (int, float)):
            return c
        m = re.match(r"^(.+?)(?:#(\d+))?([+-][\d.]+)?$", c)
        word, nth, off = norm(m.group(1)), int(m.group(2) or 1), float(m.group(3) or 0)
        hits = [t for w, t in self.words if w == word]
        if len(hits) < nth:
            raise SystemExit(f'cue {c!r} not spoken in window: {" ".join(w for w, _ in self.words)}')
        return max(0.0, hits[nth - 1] + off)


# ----------------------------------------------------------------------------------------------- items
def L(at, x, y, text, size=30, color=INK, font_='cinzel', anchor='mm', dur=0.6, out=None, halo=True, spacing=1):
    return dict(k='label', at=at, x=x, y=y, text=text, size=size, color=color, font=font_, anchor=anchor, dur=dur,
                out=out, halo=halo, spacing=spacing)


def PIN(at, x, y, color=RED, r=9, out=None):
    return dict(k='pin', at=at, x=x, y=y, color=color, r=r, dur=0.9, out=out)


def ROUTE(at, pts, color=RED, dur=1.6, width=5, dash=False, arrow=True, out=None):
    return dict(k='route', at=at, pts=pts, color=color, dur=dur, width=width, dash=dash, arrow=arrow, out=out)


def TINT(at, x, y, r, color, alpha=0.38, dur=0.8, out=None):
    return dict(k='tint', at=at, x=x, y=y, r=r, color=color, alpha=alpha, dur=dur, out=out)


def FIRE(at, x, y, r=40):
    return dict(k='fire', at=at, x=x, y=y, r=r, dur=99, live=True)


def SIGIL(at, x, y, field, charge, size=46):
    return dict(k='sigil', at=at, x=x, y=y, field=field, charge=charge, size=size, dur=0.6)


def WRITE(at, x, y, lines, size=40, color=INK, dur=None, font_='corm', lh=1.32, blur=0, align='l', width=None):
    return dict(k='write', at=at, x=x, y=y, lines=lines if isinstance(lines, list) else [lines], size=size, color=color,
                dur=dur, font=font_, lh=lh, blur=blur, align=align, width=width)


def STRIKE(at, x0, x1, y, color=RED, dur=0.35, width=4):
    return dict(k='strike', at=at, x0=x0, x1=x1, y=y, color=color, dur=dur, width=width)


def STAMP(at, x, y, text, color=RED, size=40, rot=-8):
    return dict(k='stamp', at=at, x=x, y=y, text=text, color=color, size=size, rot=rot, dur=0.35)


def SEAL(at, x, y, r, color, glyph='sun'):
    return dict(k='seal', at=at, x=x, y=y, r=r, color=color, glyph=glyph, dur=0.01)


def TALLY(at, x, y, n, dur, color=INK, size=38):
    return dict(k='tally', at=at, x=x, y=y, n=n, dur=dur, color=color, size=size)


def EMBLEM(at, x, y, r, dark, light):
    return dict(k='emblem', at=at, x=x, y=y, r=r, dark=dark, light=light, dur=0.6)


def CAM(at, cx, cy, vh, dur=1.6):
    return dict(at=at, cx=cx, cy=cy, vh=vh, dur=dur)


def SIGILIMG(at, house, x, y, size=150, out=None, name=None, dur=0.7):
    """Paste a real generated house sigil PNG (19_batches/GOT004/sigils/HOUSE_<HOUSE>.png)."""
    return dict(k='sigilimg', at=at, house=house, x=x, y=y, size=size, dur=dur, out=out, name=name)


# ----------------------------------------------------------------------------------------------- scenes
WB = 'WEST_AI.jpg'   # AI-generated Westeros map (base art); code animates on top
# Westeros (WEST_AI.jpg, 1536x1024, AI-generated base) place coordinates - matched to standard Westeros geography
P = dict(WALL=(460, 132), WINTERFELL=(470, 250), EYRIE=(660, 470), HARRENHAL=(500, 520), GODSEYE=(540, 480),
         IRON=(200, 600), CASTERLY=(200, 560), KL=(560, 640), DRAGONSTONE=(620, 600), STORMSEND=(690, 580),
         HIGHGARDEN=(420, 690), OLDTOWN=(330, 700), SUNSPEAR=(760, 760), TARTH=(660, 700), ROOKSREST=(600, 560),
         TUMBLETON=(480, 560), RIVERRUN=(430, 580), DRIFTMARK=(640, 620), CASTLEBLACK=(768, 160))
KINGDOMS = dict(NORTH=(470, 250, 235), VALE=(660, 470, 120), RIVER=(430, 580, 105), IRONI=(200, 600, 60),
                WEST=(250, 520, 85), REACH=(420, 690, 135), STORM=(680, 600, 100), DORNE=(700, 760, 150))
# Essos (ESS_AI.jpg, 1536x1024, AI-generated base): Hardhome on the north-west coast, north of the Narrow Sea
ESS = dict(HARDHOME=(430, 280), PENTOS=(430, 470), BRAAVOS=(500, 330), NARROW=(560, 360))


def S(base, title, items, cam=None, prov=PROV_MAP, cam0=None):
    return dict(base=base, title=title, items=items, cam=cam or [], prov=prov, cam0=cam0)


SCENES = {
    # ------------------------------------------------------------------ maps
    'M01': S(WB, 'THE WALL AND THE NORTH', [
        TINT(0.2, *KINGDOMS['NORTH'], (120, 150, 180), 0.30, dur=1.4),
        PIN(0.3, *P['WALL'], ICE, 11), L(0.5, 770, 40, 'THE WALL', 30, ICE, anchor='mm'),
        L(1.0, 770, 110, '300 MILES  ·  700 FEET HIGH', 22, PALE, anchor='mm'),
        ROUTE(0.4, [(600, 62), P['WALL'], (930, 62)], ICE, dur=2.0, width=6),
        PIN(1.2, *P['WINTERFELL'], GOLD, 9), L(1.4, 705, 268, 'WINTERFELL', 24, GOLD, anchor='mm'),
        L(2.0, 560, 300, 'THE NORTH', 26, ICE, anchor='mm'),
        L(2.4, 560, 338, 'LAND OF THE OTHERS', 18, BROWN, anchor='mm'),
        PIN(3.0, 760, 150, BLUE := (90, 120, 170), 8), L(3.2, 760, 185, 'THE BITE', 18, (150, 170, 200), anchor='mm'),
    ], cam=[CAM(0, 768, 300, 820, 0.01), CAM(0.6, 770, 200, 640, 4.0), CAM(2.4, 700, 250, 600, 6.0)]),

    'M02': S(WB, 'THE LONG NIGHT', [
        TINT(0.2, *KINGDOMS['NORTH'], (90, 120, 160), 0.42, dur=1.6),
        TINT(0.4, 760, 120, 260, (70, 100, 140), 0.40, dur=1.8),
        L(0.5, 770, 200, 'A WINTER THAT LASTED', 30, PALE, anchor='mm'),
        L(1.0, 770, 240, 'A WHOLE GENERATION', 30, PALE, anchor='mm'),
        PIN(1.4, 760, 70, ICE, 10), L(1.6, 760, 100, 'THE OTHERS COME', 24, ICE, anchor='mm'),
        L(1.6, 760, 132, 'FROM THE FAR NORTH', 18, (170, 190, 215), anchor='mm'),
        ROUTE(2.0, [(760, 70), (760, 250), (700, 400), (650, 560)], ICE, dur=3.0, width=6, dash=True),
        L(2.6, 560, 600, 'THE DEAD WALK SOUTH', 26, BLOOD, anchor='mm'),
        L(3.2, 560, 640, 'THE HALLS GO OUT  ·  THE LIGHT FAILS', 18, BROWN, anchor='mm'),
        STAMP(3.4, 900, 300, 'THE LONG NIGHT', RED, 34, -8),
    ], cam=[CAM(0, 768, 300, 860, 0.01), CAM(1.4, 760, 250, 700, 4.0), CAM(2.8, 650, 500, 620, 8.0)]),

    'M03': S(WB, 'THE GREAT RANGING', [
        PIN(0.2, *P['CASTLEBLACK'], GOLD, 10), L(0.4, 770, 120, 'CASTLE BLACK', 24, GOLD, anchor='mm'),
        ROUTE(0.6, [P['CASTLEBLACK'], (780, 180), (760, 300), (720, 420), (700, 520)], RED, dur=3.0, width=6),
        PIN(2.0, 700, 520, RED, 10), L(2.2, 700, 560, 'THE FIST OF', 24, RED, anchor='mm'),
        L(2.5, 700, 595, 'THE FIRST MEN', 24, RED, anchor='mm'),
        L(0.8, 770, 200, 'THREE HUNDRED BROTHERS', 22, PALE, anchor='mm'),
        L(1.2, 770, 235, 'INTO THE HAUNTED WOOD', 18, BROWN, anchor='mm'),
        L(3.0, 700, 640, 'OLDER THAN ANY MAN LIVING', 18, BROWN, anchor='mm'),
    ], cam=[CAM(0, 770, 200, 700, 0.01), CAM(1.0, 760, 380, 640, 5.0), CAM(2.6, 700, 520, 560, 6.0)]),

    'M04': S('PROP_LEDGER.jpg', 'THE THREE-BLAST HORN', [
        WRITE(0.0, 380, 200, ['ONE  ·  RANGERS RETURNING'], 40, INK, dur=0.01),
        WRITE(0.6, 380, 320, ['TWO  ·  WILDLINGS'], 40, INK, dur=0.01),
        WRITE(1.2, 380, 440, ['THREE  ·  THE OTHERS'], 40, BLOOD, dur=0.01),
    ], prov=PROV_DOC, cam=[CAM(0, 836, 330, 820, 0.01), CAM(0.2, 836, 330, 760, 2.0)]),

    'M05': S('ESS_AI.jpg', 'HARDHOME AND THE EAST', [
        PIN(0.2, *ESS['HARDHOME'], RED, 11), L(0.4, 430, 320, 'HARDHOME', 28, RED, anchor='mm'),
        L(0.7, 430, 358, 'THE EAST COAST', 18, BROWN, anchor='mm'),
        ROUTE(1.0, [ESS['HARDHOME'], (560, 360), (640, 300), (720, 220)], RED, dur=3.0, width=6, dash=True),
        L(2.0, 720, 180, 'DESPERATE LETTERS', 24, BLOOD, anchor='mm'),
        L(2.4, 720, 215, 'RIDE WEST TO CASTLE BLACK', 18, BROWN, anchor='mm'),
        L(1.4, 430, 420, 'DEAD THINGS IN THE WOODS', 20, BLOOD, anchor='mm'),
        L(1.8, 430, 455, 'DEAD THINGS IN THE WATER', 20, BLOOD, anchor='mm'),
    ], cam=[CAM(0, 768, 360, 820, 0.01), CAM(1.0, 520, 340, 700, 5.0), CAM(2.4, 640, 260, 620, 8.0)]),

    # ------------------------------------------------------------------ mockups
    'K01': S('PROP_LEDGER.jpg', "THE SLAYER'S LEDGER", [
        WRITE(0.0, 340, 180, ['Sam the Slayer', 'a frightened boy,', 'a black dagger'], 40, INK, dur=0.01),
        WRITE(1.0, 340, 360, ['FIRE  ·  holds them back', 'STEEL  ·  does not', 'DRAGONGLASS  ·  kills them'], 34, INK, dur=0.01, lh=1.7),
    ], prov=PROV_DOC, cam=[CAM(0, 836, 400, 820, 0.01), CAM(0.2, 836, 400, 760, 4.0)]),

    'K02': S('PROP_VELLUM.jpg', 'THE WEAPONS THAT KILL THEM', [
        WRITE(0.0, 360, 200, ['FIRE', 'holds them back,', 'drives them south'], 44, BLOOD, dur=0.01, lh=1.6),
        WRITE(0.0, 980, 200, ['STEEL', 'does not stop', 'the dead at all'], 44, INK, dur=0.01, lh=1.6),
        WRITE(0.8, 670, 520, ['DRAGONGLASS', 'obsidian, the black', 'volcanic glass —', 'destroys them outright'], 40, BLOOD, dur=0.01, lh=1.5),
    ], prov=PROV_DOC, cam=[CAM(0, 836, 360, 820, 0.01), CAM(0.3, 836, 380, 760, 6.0)]),

    'K03': S('PROP_SCROLL.jpg', "OLD NAN'S TALE", [
        WRITE(0.0, 340, 260, ['A winter that lasted', 'a whole generation.', 'The seas froze. The rivers', 'froze solid, and men', 'walked across them.'], 38, INK, dur=0.01, lh=1.6),
        WRITE(2.0, 340, 560, ['— Old Nan, telling', 'the Stark children', 'the oldest story in the North'], 34, RED, dur=0.01, lh=1.5),
    ], prov=PROV_DOC, cam=[CAM(0, 836, 420, 820, 0.01), CAM(0.2, 836, 430, 760, 5.0)]),

    'K04': S('PROP_LEDGER.jpg', "THE RANGER'S LOG", [
        WRITE(0.0, 320, 150, ['BENJEN STARK', 'First Ranger of the Watch'], 38, INK, dur=0.01),
        WRITE(0.6, 320, 260, ['RIDES NORTH INTO', 'THE HAUNTED FOREST'], 36, INK, dur=0.01),
        WRITE(1.4, 320, 380, ['SEARCHED FOR WEEKS:'], 36, INK, dur=0.01),
        WRITE(1.8, 320, 460, ['  tracks  ·  found', '  horse  ·  found', '  the man  ·  NOT FOUND'], 32, BLOOD, dur=0.01, lh=1.5),
    ], prov=PROV_DOC, cam=[CAM(0, 836, 380, 820, 0.01), CAM(0.2, 836, 380, 760, 6.0)]),

    'K05': S('PROP_SCROLL.jpg', 'THE WATCH OAT', [
        WRITE(0.0, 360, 300, ['"the shield that', 'guards the realms', 'of men."'], 48, INK, dur=0.01, lh=1.5),
        WRITE(2.0, 360, 520, ['— the oath of', 'the Night\'s Watch,', 'sworn on the Wall'], 32, RED, dur=0.01, lh=1.5),
    ], prov=PROV_DOC, cam=[CAM(0, 836, 400, 820, 0.01), CAM(0.2, 836, 400, 760, 4.0)]),

    # ------------------------------------------------------------------ sigil showcase
    'K06': S('BANNER_AI.jpg', 'THE GREAT HOUSES', [
        # 9 houses in a 3x3 grid, each a real generated sigil PNG + name
        SIGILIMG(0.2, 'STARK', 384, 300, 150, name='STARK'),
        SIGILIMG(0.5, 'LANNISTER', 768, 300, 150, name='LANNISTER'),
        SIGILIMG(0.8, 'TARGARYEN', 1152, 300, 150, name='TARGARYEN'),
        SIGILIMG(1.4, 'BARATHEON', 384, 540, 150, name='BARATHEON'),
        SIGILIMG(1.7, 'GREYJOY', 768, 540, 150, name='GREYJOY'),
        SIGILIMG(2.0, 'TYRELL', 1152, 540, 150, name='TYRELL'),
        SIGILIMG(2.6, 'MARTELL', 384, 780, 150, name='MARTELL'),
        SIGILIMG(2.9, 'TULLY', 768, 780, 150, name='TULLY'),
        SIGILIMG(3.2, 'ARRYN', 1152, 780, 150, name='ARRYN'),
    ], prov='HOUSE SIGILS  ·  REGENERATED', cam=[CAM(0, 768, 470, 900, 0.01), CAM(0.4, 768, 470, 780, 3.5)]),
}


# ----------------------------------------------------------------------------------------------- renderer
class Scene:
    def __init__(self, key):
        self.key, self.sp = key, SCENES[key]
        self.cue = Cues(key)
        self.dur = self.cue.dur
        im = Image.open(BASE / self.sp['base']).convert('RGB')
        self.bw, self.bh = im.size
        im = im.resize((int(self.bw * SS), int(self.bh * SS)), Image.LANCZOS)
        self.pad = int(max(im.size) * 0.3)
        # the sheet lies on a dark table: pad with dark wood-brown + a soft drop shadow (no mirrored edges)
        pw, ph = im.width + 2 * self.pad, im.height + 2 * self.pad
        rng = np.random.default_rng(7)
        tab = np.full((ph, pw, 3), (26, 19, 14), np.float32) + rng.normal(0, 3, (ph, pw, 1))
        sh = np.zeros((ph, pw), np.float32)
        o = int(14 * SS)
        sh[self.pad + o:self.pad + im.height + o, self.pad + o:self.pad + im.width + o] = 1
        sh = cv2.GaussianBlur(sh, (0, 0), 22 * SS)
        tab *= (1 - 0.7 * sh)[..., None]
        tab[self.pad:self.pad + im.height, self.pad:self.pad + im.width] = np.asarray(im)
        self.base = Image.fromarray(np.clip(tab, 0, 255).astype(np.uint8))
        self.items = []
        for it in self.sp['items']:
            it = dict(it)
            it['t'] = self.cue(it['at'])
            it['to'] = self.cue(it.get('out'))
            if it['k'] == 'write' and it['dur'] is None:
                it['dur'] = 0.06 * sum(len(s) for s in it['lines'])
            self.items.append(it)
        self.cams = sorted([dict(c, t=self.cue(c['at'])) for c in self.sp['cam']], key=lambda c: c['t'])
        if not self.cams:
            self.cams = [dict(t=0, cx=self.bw / 2, cy=self.bh / 2, vh=self.bh, dur=0.01),
                         dict(t=0.01, cx=self.bw / 2, cy=self.bh / 2, vh=self.bh * 0.85, dur=self.dur)]
        self.baked = self.base.copy()
        self.done = set()
        self._cache = {}

    # coordinates: base px -> padded SS canvas
    def P(self, x, y):
        return (x * SS + self.pad, y * SS + self.pad)

    def cam(self, t):
        c = self.cams[0]
        cx, cy, vh = c['cx'], c['cy'], c['vh']
        for c in self.cams[1:]:
            if t <= c['t']:
                break
            e = ease((t - c['t']) / max(1e-3, c['dur']))
            cx, cy, vh = cx + (c['cx'] - cx) * e, cy + (c['cy'] - cy) * e, vh + (c['vh'] - vh) * e
        # keep a zoomed view on the sheet (no table showing) whenever the view is smaller than the sheet
        vw = vh * 16 / 9
        if vw < self.bw:
            cx = min(max(cx, vw / 2), self.bw - vw / 2)
        if vh < self.bh:
            cy = min(max(cy, vh / 2), self.bh - vh / 2)
        return cx, cy, vh

    # ---- item drawing (img: PIL RGB, drawn with RGBA blending). p = animation progress 0..1, a = opacity
    def draw(self, img, it, t):
        lt = t - it['t']
        p = ease(lt / max(1e-3, it['dur']))
        a = p
        if it.get('to') is not None and t > it['to']:
            a *= 1 - ease((t - it['to']) / 0.6)
        if a <= 0.005:
            return
        d = ImageDraw.Draw(img, 'RGBA')
        k = it['k']
        if k == 'label':
            x, y = self.P(it['x'], it['y'] - 6 * (1 - p))
            f = font(it['font'], it['size'] * SS)
            txt = it['text']
            if it['halo']:
                d.text((x, y), txt, font=f, anchor=it['anchor'], fill=HALO + (int(150 * a),),
                       stroke_width=int(4 * SS), stroke_fill=HALO + (int(110 * a),))
            d.text((x, y), txt, font=f, anchor=it['anchor'], fill=tuple(it['color']) + (int(255 * a),))
        elif k == 'pin':
            x, y = self.P(it['x'], it['y'])
            r = it['r'] * SS
            pulse = (lt % 2.0) / 2.0
            rr = r * (1 + 2.2 * pulse)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=tuple(it['color']) + (int(160 * a * (1 - pulse)),),
                      width=int(2 * SS))
            d.ellipse([x - r - 3, y - r - 3, x + r + 3, y + r + 3], fill=HALO + (int(200 * a),))
            d.ellipse([x - r, y - r, x + r, y + r], fill=tuple(it['color']) + (int(255 * a),))
        elif k == 'route':
            pts = [self.P(*q) for q in it['pts']]
            seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
            tot = sum(seg) or 1
            want, acc, out = tot * p, 0.0, [pts[0]]
            for i, s in enumerate(seg):
                if acc + s >= want:
                    f_ = (want - acc) / max(1e-6, s)
                    out.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f_, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f_))
                    break
                out.append(pts[i + 1]); acc += s
            col = tuple(it['color']) + (int(235 * a),)
            w = int(it['width'] * SS)
            if it['dash']:
                dense = []
                for i in range(len(out) - 1):
                    n = max(1, int(math.dist(out[i], out[i + 1]) / 4))
                    dense += [(out[i][0] + (out[i + 1][0] - out[i][0]) * j / n, out[i][1] + (out[i + 1][1] - out[i][1]) * j / n)
                              for j in range(n)]
                dense.append(out[-1])
                L_ = 0.0
                for i in range(len(dense) - 1):
                    if int(L_ / (9 * SS)) % 2 == 0:
                        d.line([dense[i], dense[i + 1]], fill=col, width=w)
                    L_ += math.dist(dense[i], dense[i + 1])
            else:
                d.line(out, fill=HALO + (int(120 * a),), width=w + int(4 * SS), joint='curve')
                d.line(out, fill=col, width=w, joint='curve')
            if it['arrow'] and len(out) >= 2:
                (x0, y0), (x1, y1) = out[-2], out[-1]
                ang = math.atan2(y1 - y0, x1 - x0)
                s = 9 * SS + w
                tri = [(x1 + math.cos(ang) * s, y1 + math.sin(ang) * s),
                       (x1 + math.cos(ang + 2.5) * s, y1 + math.sin(ang + 2.5) * s),
                       (x1 + math.cos(ang - 2.5) * s, y1 + math.sin(ang - 2.5) * s)]
                d.polygon(tri, fill=col)
        elif k == 'tint':
            key = ('tint', it['r'], tuple(it['color']))
            if key not in self._cache:
                r = int(it['r'] * SS)
                yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
                m = np.clip(1 - np.sqrt(xx ** 2 + yy ** 2) / r, 0, 1) ** 0.7
                self._cache[key] = m
            m = self._cache[key]
            x, y = self.P(it['x'], it['y'])
            self.blend(img, m * it['alpha'] * a, it['color'], x, y, mode='mul')
        elif k == 'fire':
            r = it['r'] * SS
            fl = 0.75 + 0.25 * math.sin(lt * 11 + it['x']) * math.sin(lt * 7.3 + it['y'])
            key = ('fire', int(r))
            if key not in self._cache:
                R = int(r * 1.6)
                yy, xx = np.mgrid[-R:R + 1, -R:R + 1]
                self._cache[key] = np.clip(1 - np.sqrt(xx ** 2 + yy ** 2) / R, 0, 1) ** 1.6
            x, y = self.P(it['x'], it['y'])
            self.blend(img, self._cache[key] * min(1, lt / 0.4) * fl, (255, 120, 30), x, y, mode='add')
            self.blend(img, self._cache[key] ** 3 * min(1, lt / 0.4) * fl, (255, 230, 150), x, y, mode='add')
        elif k == 'sigil':
            x, y = self.P(it['x'], it['y'])
            s = it['size'] * SS * (0.85 + 0.15 * p)
            shield = [(x - s * 0.5, y - s * 0.55), (x + s * 0.5, y - s * 0.55), (x + s * 0.5, y + s * 0.05),
                      (x, y + s * 0.6), (x - s * 0.5, y + s * 0.05)]
            d.polygon([(px + 3 * SS, py + 3 * SS) for px, py in shield], fill=(0, 0, 0, int(80 * a)))
            d.polygon(shield, fill=tuple(it['field']) + (int(255 * a),), outline=GOLD + (int(255 * a),),
                      width=max(2, int(s * 0.05)))
            ch = it['charge']
            if isinstance(ch, tuple) and len(ch) == 2 and ch[0] == 'dragon':
                self.dragon(d, x, y - s * 0.02, s * 0.62, tuple(ch[1]) + (int(255 * a),))
            else:   # neutral heraldry: a broad bend in the house's second colour (no invented charges)
                bw_ = s * 0.16
                d.polygon([(x - s * 0.5, y - s * 0.55 + bw_ * 0.2), (x - s * 0.5 + bw_ * 1.2, y - s * 0.55),
                           (x + s * 0.5, y + s * 0.05 - bw_ * 0.9), (x + s * 0.5 - bw_ * 0.4, y + s * 0.05 + bw_ * 0.5)],
                          fill=tuple(ch) + (int(255 * a),))
                d.polygon(shield, outline=GOLD + (int(255 * a),), width=max(2, int(s * 0.05)))
        elif k == 'sigilimg':
            key = ('sigilimg', it['house'], it['size'])
            if key not in self._cache:
                p = SIGIL_DIR / f"HOUSE_{it['house'].upper()}.png"
                if not p.exists():
                    raise SystemExit(f'sigil png missing: {p}')
                si = Image.open(p).convert('RGBA')
                # crop to the opaque medallion bounding box, keep full-bleed
                bb = si.getbbox()
                si = si.crop(bb) if bb else si
                sz = int(it['size'] * SS)
                self._cache[key] = si.resize((sz, sz), Image.LANCZOS)
            si = self._cache[key]
            if a < 1:
                arr = np.asarray(si).copy()
                arr[..., 3] = (arr[..., 3] * a).astype(np.uint8)
                si = Image.fromarray(arr)
            x, y = self.P(it['x'], it['y'])
            img.paste(si, (int(x - si.width / 2), int(y - si.height / 2)), si)
            if it.get('name'):
                f = font('cinzel', int(it['size'] * SS * 0.16))
                d.text((x, y + si.height / 2 + int(14 * SS)), it['name'], font=f, anchor='ma',
                       fill=(52, 34, 18, int(235 * a)), stroke_width=int(3 * SS), stroke_fill=(238, 224, 190, int(180 * a)))
        elif k == 'write':
            self.write(img, it, lt, a)
        elif k == 'strike':
            x0, y0 = self.P(it['x0'], it['y'])
            x1, _ = self.P(it['x1'], it['y'])
            d.line([(x0, y0), (x0 + (x1 - x0) * p, y0 + 2 * SS * p)], fill=tuple(it['color']) + (230,), width=int(it['width'] * SS))
        elif k == 'stamp':
            key = ('stamp', it['text'], it['size'])
            if key not in self._cache:
                f = font('cinzel', it['size'] * SS)
                bb = f.getbbox(it['text'])
                tw, th = bb[2] - bb[0], bb[3] - bb[1]
                pad = int(18 * SS)
                st = Image.new('RGBA', (tw + 2 * pad, th + 2 * pad), (0, 0, 0, 0))
                sd = ImageDraw.Draw(st)
                sd.rectangle([4, 4, st.width - 5, st.height - 5], outline=tuple(it['color']) + (255,), width=int(4 * SS))
                sd.text((pad - bb[0], pad - bb[1]), it['text'], font=f, fill=tuple(it['color']) + (255,))
                noise = (np.random.default_rng(3).random((st.height, st.width)) > 0.18).astype(np.uint8)
                arr = np.asarray(st).copy(); arr[..., 3] = arr[..., 3] * noise
                self._cache[key] = Image.fromarray(arr).rotate(it['rot'], expand=True, resample=Image.BICUBIC)
            st = self._cache[key]
            sc = 1.6 - 0.6 * p
            st2 = st.resize((max(1, int(st.width * sc)), max(1, int(st.height * sc))), Image.BILINEAR)
            if a < 1:
                arr = np.asarray(st2).copy(); arr[..., 3] = (arr[..., 3] * a).astype(np.uint8); st2 = Image.fromarray(arr)
            x, y = self.P(it['x'], it['y'])
            img.paste(st2, (int(x - st2.width / 2), int(y - st2.height / 2)), st2)
        elif k == 'seal':
            x, y = self.P(it['x'], it['y'])
            r = it['r'] * SS
            c = tuple(it['color'])
            d.ellipse([x - r * 1.05, y - r * 0.98, x + r * 1.02, y + r * 1.04], fill=tuple(int(v * 0.7) for v in c) + (255,))
            d.ellipse([x - r, y - r, x + r, y + r], fill=c + (255,))
            d.ellipse([x - r * 0.8, y - r * 0.8, x + r * 0.8, y + r * 0.8], outline=tuple(int(v * 0.75) for v in c) + (255,),
                      width=int(3 * SS))
            dk = tuple(int(v * 0.6) for v in c) + (255,)
            for i in range(12):                                   # sun rays pierced by a spear
                an = i * math.pi / 6
                d.line([(x + math.cos(an) * r * 0.25, y + math.sin(an) * r * 0.25),
                        (x + math.cos(an) * r * 0.62, y + math.sin(an) * r * 0.62)], fill=dk, width=int(3 * SS))
            d.ellipse([x - r * 0.22, y - r * 0.22, x + r * 0.22, y + r * 0.22], fill=dk)
            d.line([(x - r * 0.7, y + r * 0.7), (x + r * 0.7, y - r * 0.7)], fill=dk, width=int(4 * SS))
        elif k == 'emblem':
            key = ('emblem', it['dark'], it['light'], it['r'])
            if key not in self._cache:
                coin = cv2.cvtColor(cv2.imread(str(BASE / 'PROP_COIN.jpg')), cv2.COLOR_BGR2GRAY).astype(np.float32)
                R = 330
                cr = coin[470 - R:470 + R, 564 - R:564 + R]
                lo, hi = np.percentile(cr, 8), np.percentile(cr, 99)
                lum = np.clip((cr - lo) / (hi - lo), 0, 1) ** 1.6
                dk, lt_ = np.array(it['dark'], np.float32), np.array(it['light'], np.float32)
                rgb = dk + (lt_ - dk) * lum[..., None]
                yy, xx = np.mgrid[-R:R, -R:R]
                rr = np.sqrt(xx ** 2 + yy ** 2)
                al = np.clip((R * 0.97 - rr) / 3, 0, 1)
                ring = (np.abs(rr - R * 0.93) < 7).astype(np.float32)
                rgb = rgb * (1 - ring[..., None]) + np.array(GOLD, np.float32) * ring[..., None]
                im_ = Image.fromarray(np.dstack([rgb, al * 255]).astype(np.uint8), 'RGBA')
                sz = int(it['r'] * 2 * SS)
                self._cache[key] = im_.resize((sz, sz), Image.LANCZOS)
            em = self._cache[key]
            if a < 1:
                arr = np.asarray(em).copy(); arr[..., 3] = (arr[..., 3] * a).astype(np.uint8); em = Image.fromarray(arr)
            x, y = self.P(it['x'], it['y'])
            img.paste(em, (int(x - em.width / 2), int(y - em.height / 2)), em)
        elif k == 'tally':
            x, y = self.P(it['x'], it['y'])
            n = int(round(it['n'] * p))
            h, g = it['size'] * SS, it['size'] * SS * 0.26
            col = tuple(it['color']) + (240,)
            for i in range(n):
                grp, j = divmod(i, 5)
                gx = x + grp * (5 * g + g * 1.6)
                row = 0
                if gx >= x + 6 * (5 * g + g * 1.6):
                    row = int((gx - x) // (6 * (5 * g + g * 1.6)))
                    gx -= row * 6 * (5 * g + g * 1.6)
                gy = y + row * h * 1.4
                if j < 4:
                    d.line([(gx + j * g, gy), (gx + j * g + 2, gy + h)], fill=col, width=int(2.4 * SS))
                else:
                    d.line([(gx - g * 0.5, gy + h * 0.8), (gx + 3.6 * g, gy + h * 0.15)], fill=col, width=int(2.4 * SS))

    def dragon(self, d, x, y, s, col):
        """A simple heraldic three-headed dragon silhouette (body, wings, three necks) - abstract, readable at size."""
        def P_(u, v):
            return (x + u * s, y + v * s)
        d.polygon([P_(-0.15, 0.05), P_(0.15, 0.05), P_(0.1, 0.42), P_(0.0, 0.5), P_(-0.1, 0.42)], fill=col)   # body
        d.polygon([P_(-0.12, 0.0), P_(-0.62, -0.32), P_(-0.48, 0.02), P_(-0.6, 0.1), P_(-0.14, 0.18)], fill=col)  # wing L
        d.polygon([P_(0.12, 0.0), P_(0.62, -0.32), P_(0.48, 0.02), P_(0.6, 0.1), P_(0.14, 0.18)], fill=col)  # wing R
        for hx, hy in ((-0.32, -0.42), (0.0, -0.55), (0.32, -0.42)):
            d.line([P_(0, 0.05), P_(hx * 0.6, hy * 0.6), P_(hx, hy)], fill=col, width=max(2, int(s * 0.09)), joint='curve')
            d.polygon([P_(hx - 0.07, hy + 0.02), P_(hx + 0.1, hy - 0.03), P_(hx + 0.02, hy + 0.08)], fill=col)
        d.line([P_(0.0, 0.48), P_(0.18, 0.6), P_(0.3, 0.5)], fill=col, width=max(2, int(s * 0.05)))      # tail

    def blend(self, img, m, color, x, y, mode='mul'):
        arr = np.asarray(img)
        h, w = m.shape
        x0, y0 = int(x - w // 2), int(y - h // 2)
        xa, ya, xb, yb = max(0, x0), max(0, y0), min(arr.shape[1], x0 + w), min(arr.shape[0], y0 + h)
        if xa >= xb or ya >= yb:
            return
        mm = m[ya - y0:yb - y0, xa - x0:xb - x0, None]
        reg = arr[ya:yb, xa:xb].astype(np.float32)
        c = np.array(color, np.float32)
        if mode == 'add':
            reg = reg + mm * c * 0.9
        else:  # stain the parchment (multiply-ish) so it reads painted, not pasted
            reg = reg * (1 - mm) + (reg * (c / 255.0) * 0.6 + c * 0.4) * mm
        img.paste(Image.fromarray(np.clip(reg, 0, 255).astype(np.uint8)), (xa, ya))

    def write(self, img, it, lt, a):
        key = ('write', id(it))
        if key not in self._cache:
            f = font(it['font'], it['size'] * SS)
            pats = []
            for s in it['lines']:
                bb = f.getbbox(s or ' ')
                pw, ph = max(4, bb[2] + int(10 * SS)), int(it['size'] * SS * 1.5)
                pt = Image.new('RGBA', (pw, ph), (0, 0, 0, 0))
                ImageDraw.Draw(pt).text((0, int(it['size'] * SS * 0.2)), s, font=f, fill=tuple(it['color']) + (235,))
                if it['blur']:
                    pt = pt.filter(ImageFilter.GaussianBlur(it['blur'] * SS))
                pats.append(pt)
            self._cache[key] = pats
        pats = self._cache[key]
        tot = sum(p.width for p in pats) or 1
        shown = tot * min(1.0, lt / max(1e-3, it['dur']))
        x, y = self.P(it['x'], it['y'])
        lh = it['size'] * SS * it['lh']
        for i, pt in enumerate(pats):
            if shown <= 0:
                break
            wv = int(min(pt.width, shown))
            shown -= pt.width
            crop = pt.crop((0, 0, wv, pt.height))
            arr = np.asarray(crop).copy()
            if wv < pt.width:            # soft pen edge
                edge = min(wv, int(18 * SS))
                if edge > 0:
                    arr[:, wv - edge:, 3] = (arr[:, wv - edge:, 3] * np.linspace(1, 0, edge)[None, :]).astype(np.uint8)
            if a < 1:
                arr[..., 3] = (arr[..., 3] * a).astype(np.uint8)
            crop = Image.fromarray(arr)
            img.paste(crop, (int(x), int(y + i * lh)), crop)

    def finished(self, it, t):
        return (not it.get('live') and it.get('to') is None and it['k'] not in ('pin',)
                and t >= it['t'] + it['dur'] + 0.05)

    def frame(self, t):
        for i, it in enumerate(self.items):                 # bake settled items once, in authoring order
            if i not in self.done and self.finished(it, t):
                self.draw(self.baked, it, t)
                self.done.add(i)
        img = self.baked.copy()
        for i, it in enumerate(self.items):
            if i not in self.done and t >= it['t']:
                self.draw(img, it, t)
        cx, cy, vh = self.cam(t)
        s = H / (vh * SS)
        X, Y = self.P(cx, cy)
        M = np.float32([[s, 0, W / 2 - s * X], [0, s, H / 2 - s * Y]])
        out = cv2.warpAffine(np.asarray(img), M, (W, H), flags=cv2.INTER_AREA if s < 0.8 else cv2.INTER_LINEAR,
                             borderMode=cv2.BORDER_REPLICATE)
        return self.screen(out, t)

    def screen(self, fr, t):
        if 'scr' not in self._cache:
            o = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(o)
            if self.sp['title']:
                f = font('cinzel', 30)
                bb = d.textbbox((70, 62), self.sp['title'], font=f, anchor='lm')
                d.rectangle([bb[0] - 22, bb[1] - 14, bb[2] + 22, bb[3] + 14], fill=(14, 10, 8, 150))
                d.line([bb[0] - 22, bb[3] + 14, bb[2] + 22, bb[3] + 14], fill=(196, 150, 60, 230), width=2)
                d.text((70, 62), self.sp['title'], font=f, anchor='lm', fill=(242, 232, 213, 255))
            if self.sp['prov']:
                d.text((W - 60, 56), self.sp['prov'], font=font('cinzel', 18), anchor='rm', fill=(242, 232, 213, 200),
                       stroke_width=2, stroke_fill=(14, 10, 8, 140))
            self._cache['scr'] = np.asarray(o).astype(np.float32) / 255.0
        o = self._cache['scr']
        a = o[..., 3:] * ease((t - 0.2) / 0.5)
        return (fr.astype(np.float32) * (1 - a) + o[..., :3] * 255 * a).astype(np.uint8)


def render(key, frames_only=False):
    try:
        sc = Scene(key)
    except KeyError:
        return f'{key} SKIP (not in timeline)'
    n = int(round(sc.dur * FPS))
    OUT.mkdir(parents=True, exist_ok=True)
    if frames_only:
        ts = [sc.dur * f for f in (0.02, 0.2, 0.4, 0.6, 0.8, 0.98)]
        fr, i, picks = None, 0, []
        for j in range(n):           # step through so baking state is right
            t = j / FPS
            if i < len(ts) and t >= ts[i]:
                picks.append(cv2.resize(sc.frame(t), (640, 360), interpolation=cv2.INTER_AREA)); i += 1
            elif j % 6 == 0:
                for k_, it in enumerate(sc.items):
                    if k_ not in sc.done and sc.finished(it, t):
                        sc.draw(sc.baked, it, t); sc.done.add(k_)
        while len(picks) < 6:
            picks.append(np.zeros((360, 640, 3), np.uint8))
        sheet = np.vstack([np.hstack(picks[0:2]), np.hstack(picks[2:4]), np.hstack(picks[4:6])])
        p = OUT.parent / 'maps_qc' / f'GOT004_{key}_qc.jpg'
        p.parent.mkdir(exist_ok=True)
        cv2.imwrite(str(p), cv2.cvtColor(sheet, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 85])
        return str(p)
    out = OUT / D.MAPS[f'MAP:{key}']
    cmd = [FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', str(out) + '.tmp.mp4']
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for j in range(n):
        pr.stdin.write(sc.frame(j / FPS).tobytes())
    pr.stdin.close()
    if pr.wait():
        raise RuntimeError(key)
    os.replace(str(out) + '.tmp.mp4', out)
    return f'{out.name} {sc.dur:.1f}s'


if __name__ == '__main__':
    args = sys.argv[1:]
    fo = '--frames' in args
    keys = [a for a in args if not a.startswith('--')] or list(SCENES)
    for k in keys:
        print(k, render(k, fo), flush=True)
