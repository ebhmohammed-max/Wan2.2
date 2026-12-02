#!/usr/bin/env python3
"""GOT004 intro builder: 10s poster (zoom-in) + ~6s timeline text card, SFX-only (no music, no voice).

Structure (per user):
  0.0-10.0s   POSTER.jpg    - regenerated Game of Thrones poster, slow ZOOM-IN motion, SFX
  10.0-16.0s  TIMELINE_BG.jpg - code-rendered story-timeline TEXT card over a dark atmospheric bg,
                                 animated reveal, SFX
Both clips carry SFX-only audio (synthesised). Output: /tmp/intro.mp4 (1920x1080, 24fps,
H.264/AAC 48k stereo) so it concatenates cleanly with the render_v2 body.

  python tools/got004_intro.py
"""
import math, pathlib, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import cv2

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'data'))

import imageio_ffmpeg  # noqa: E402
FF = imageio_ffmpeg.get_ffmpeg_exe()

INTRO = ROOT / '19_batches/GOT004/intro'
FD = ROOT / 'templates/fonts'
W, H, FPS = 1920, 1080, 24
SR = 48000

POSTER_DUR = 10.0
TIMELINE_DUR = 6.0

# story timeline beats (matches the episode's section structure)
TIMELINE_TITLE = "THE STORY"
TIMELINE_SUB = "A CHRONICLE OF THE LONG NIGHT"
TIMELINE_BEATS = [
    "THE HAUNTED FOREST",
    "THE LONG NIGHT",
    "THE FORGETTING",
    "THE DEAD WALK",
    "THREE BLASTS",
    "SAM THE SLAYER",
    "WHAT THEY ARE",
    "THE WALL HOLDS",
]


def font(name, size):
    f = {'cinzel': 'Cinzel-VF.ttf', 'corm': 'CormorantGaramond-Italic-VF.ttf',
         'mont': 'Montserrat-VF.ttf'}[name]
    ft = ImageFont.truetype(str(FD / f), max(6, int(round(size))))
    if name == 'cinzel':
        try:
            ft.set_variation_by_axes([700])
        except Exception:
            pass
    return ft


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


# ---- poster: height-fill (portrait art keeps its full height), then slow push-in ----
def render_poster():
    im = Image.open(INTRO / 'POSTER.jpg').convert('RGB')
    bw, bh = im.size
    # scale so height fills H, width overflows -> centre-crop to 1920
    s = H / bh
    nw, nh = int(bw * s + 0.5), H
    im = im.resize((nw, nh), Image.LANCZOS)
    x0 = (nw - W) // 2
    base = im.crop((x0, 0, x0 + W, H))
    # render slightly oversized so we can push in by cropping
    over = base.resize((int(W * 1.16), int(H * 1.16)), Image.LANCZOS)
    n = int(POSTER_DUR * FPS)
    for i in range(n):
        t = i / FPS
        p = ease(t / POSTER_DUR)
        # crop window shrinks from full over-size to ~90% -> push-in
        cw, ch = over.width, over.height
        vw = cw * (1.0 - 0.10 * p)
        vh = ch * (1.0 - 0.10 * p)
        cx, cy = cw / 2, ch / 2
        crop = over.crop((int(cx - vw / 2), int(cy - vh / 2),
                          int(cx + vw / 2), int(cy + vh / 2)))
        yield np.asarray(crop.resize((W, H), Image.LANCZOS))


# ---- timeline: dark bg + code-rendered text, animated reveal ----
def render_timeline():
    bg = Image.open(INTRO / 'TIMELINE_BG.jpg').convert('RGB').resize((W, H), Image.LANCZOS)
    # darken bg so white text reads
    arr = np.asarray(bg).astype(np.float32)
    arr = arr * 0.45 + 8
    img0 = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert('RGBA')

    title_f = font('cinzel', 78)
    sub_f = font('corm', 40)
    beat_f = font('cinzel', 40)
    n = int(TIMELINE_DUR * FPS)
    # vertical timeline geometry
    top_y = 230
    line_x = 360
    beat_h = 74
    starts = [top_y + 90 + i * beat_h for i in range(len(TIMELINE_BEATS))]
    dot_r = 11
    for i in range(n):
        t = i / FPS
        img = img0.copy()
        d = ImageDraw.Draw(img, 'RGBA')
        # title
        pt = ease((t - 0.15) / 0.7)
        if pt > 0:
            a = int(255 * pt)
            d.text((W / 2, 150), TIMELINE_TITLE, font=title_f, anchor='mm',
                   fill=(248, 246, 240, a))
            d.text((W / 2, 200), TIMELINE_SUB, font=sub_f, anchor='mm',
                   fill=(196, 150, 60, int(220 * pt)))
        # vertical line grows down
        lt = ease((t - 0.5) / 1.2)
        if lt > 0:
            ly = int(top_y + (starts[-1] + 30 - top_y) * lt)
            d.line([(line_x, top_y), (line_x, ly)], fill=(196, 150, 60, int(230 * lt)), width=4)
        # beats reveal one-by-one
        for bi, (sx, beat) in enumerate(zip(starts, TIMELINE_BEATS)):
            bt = ease((t - (0.9 + bi * 0.32)) / 0.45)
            if bt <= 0:
                continue
            a = int(255 * bt)
            # dot on the line
            cy = sx
            d.ellipse([line_x - dot_r, cy - dot_r, line_x + dot_r, cy + dot_r],
                      outline=(238, 224, 190, int(200 * bt)), width=3)
            d.ellipse([line_x - dot_r * 0.45, cy - dot_r * 0.45, line_x + dot_r * 0.45, cy + dot_r * 0.45],
                      fill=(248, 246, 240, a))
            # label to the right of the dot
            d.text((line_x + 40, cy), beat, font=beat_f, anchor='lm',
                   fill=(232, 238, 244, a))
        yield np.asarray(img.convert('RGB'))


# ---- SFX synthesis (reuse mix_music.sfx shapes) ----
def movavg(x, k):
    if k <= 1:
        return x
    k = int(k)
    if k % 2 == 0:
        k += 1
    return np.convolve(x, np.ones(k, np.float32) / k, mode='same')


def sfx(kind, dur, rng):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    if kind == 'boom':
        env = np.minimum(1, t / 0.02) * np.exp(-t / 0.9)
        s = (np.sin(2 * np.pi * 55 * t) + 0.3 * np.sin(2 * np.pi * 82 * t)) * env
        s += 0.2 * rng.standard_normal(n).astype(np.float32) * np.exp(-t / 0.12)
        return np.stack([s, s], 1).astype(np.float32)
    if kind == 'wind':
        w = rng.standard_normal((n, 2)).astype(np.float32)
        for c in range(2):
            w[:, c] = np.cumsum(w[:, c]); w[:, c] -= movavg(w[:, c], 4801)
        w /= np.abs(w).max() + 1e-9
        gust = 0.6 + 0.4 * np.sin(2 * np.pi * t * 0.07 + 1.3) * np.sin(2 * np.pi * t * 0.031)
        return w * gust[:, None]
    if kind == 'crystal':
        env = np.minimum(1, t / 0.004) * np.exp(-t / 0.5)
        s = (np.sin(2 * np.pi * 1568 * t) + 0.5 * np.sin(2 * np.pi * 2637 * t)
             + 0.25 * np.sin(2 * np.pi * 3951 * t)) * env
        return np.stack([s, s], 1).astype(np.float32)
    if kind == 'icecrack':
        env = np.exp(-t / 0.05)
        s = rng.standard_normal(n).astype(np.float32)
        ph = np.cumsum(2 * np.pi * (2200 + 1800 * np.exp(-t / 0.03)) * np.ones(n) / SR)
        s = s * np.sin(ph) * env
        s = movavg(s, 4)
        return np.stack([s, s], 1) / (np.abs(s).max() + 1e-9)
    raise ValueError(kind)


def build_audio():
    rng = np.random.default_rng(90210)
    total = POSTER_DUR + TIMELINE_DUR
    N = int(total * SR)
    bed = np.zeros((N, 2), np.float32)
    # poster (0-10s): low boom at the start + cold wind bed that builds through the zoom
    x = sfx('boom', 3.0, rng)
    bed[0:len(x)] += x * 0.85
    x = sfx('wind', POSTER_DUR, rng)
    bed[0:len(x)] += x * 0.30
    # a crystal shimmer mid-poster as the zoom settles
    x = sfx('crystal', 2.4, rng)
    bed[int(4.5 * SR):int(4.5 * SR) + len(x)] += x * 0.18
    # timeline (10-16s): quiet cold wind + a soft icecrack per beat reveal
    x = sfx('wind', TIMELINE_DUR, rng)
    bed[int(POSTER_DUR * SR):int(POSTER_DUR * SR) + len(x)] += x * 0.26
    for bi in range(len(TIMELINE_BEATS)):
        st = POSTER_DUR + 1.0 + bi * 0.32
        x = sfx('icecrack', 0.6, rng)
        i0 = int(st * SR)
        if i0 + len(x) <= N:
            bed[i0:i0 + len(x)] += x * 0.12
    # gentle fade out at the very end so it hands off to the main video
    fo = int(0.4 * SR)
    bed[-fo:] *= np.linspace(1, 0, fo)[:, None]
    bed = np.clip(bed, -1, 1)
    return bed


def write_video_noaudio(frames, out):
    """Stream frames to ffmpeg via stdin (avoids holding all frames in RAM)."""
    cmd = [FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
           '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', 'medium', '-tune', 'grain',
           '-crf', '18', '-pix_fmt', 'yuv420p', '-an', out]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as p:
        for fr in frames:
            p.stdin.write(np.ascontiguousarray(fr).astype(np.uint8).tobytes())
        p.stdin.close()
        rc = p.wait()
        if rc != 0:
            raise SystemExit(f'ffmpeg video encode failed rc={rc}')


def main():
    out = '/tmp/intro.mp4'
    print(f'rendering poster {POSTER_DUR}s (zoom-in) ...')
    fp = render_poster()
    print(f'rendering timeline {TIMELINE_DUR}s ...')
    ft = render_timeline()

    def chain(a, b):
        yield from a
        yield from b

    frames = chain(fp, ft)
    total = int(POSTER_DUR * FPS) + int(TIMELINE_DUR * FPS)
    write_video_noaudio(frames, out + '.video.mp4')
    print('building SFX-only audio ...')
    bed = build_audio()
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR),
                    '-i', '-', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', out + '.audio.m4a'],
                   input=bed.astype(np.float32).tobytes(), check=True)
    subprocess.run([FF, '-y', '-v', 'error', '-i', out + '.video.mp4', '-i', out + '.audio.m4a',
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy',
                    '-movflags', '+faststart', out], check=True)
    print('wrote', out, 'frames', total, 'duration', round(total / FPS, 2), 's (SFX-only)')


if __name__ == '__main__':
    main()
