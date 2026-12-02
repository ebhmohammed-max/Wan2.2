#!/usr/bin/env python3
"""GOT004 intro builder: 2s poster + ~3s hook text-image, SFX-only (no music, no voice).

Structure (per user):
  0.0-2.0s  POSTER.jpg  - cinematic Other / snowy-forest poster, slow Ken Burns push-in
  2.0-5.0s  HOOK.jpg    - the Wall over snowy wilderness; code-animated hook TEXT overlaid
Both clips carry SFX-only audio (synthesised). Output: /tmp/intro.mp4 (1920x1080, 24fps,
H.264/AAC 48k stereo) so it concatenates cleanly with the render_v2 master.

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

# hook copy (curiosity-driven, sets stakes)
HOOK_TITLE = "WHAT LIVES BEYOND THE WALL?"
HOOK_SUB = "THE LONG NIGHT RETURNS"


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


def cover(im, w, h):
    """Scale image to cover w x h, centre-crop."""
    bw, bh = im.size
    s = max(w / bw, h / bh)
    nw, nh = int(bw * s + 0.5), int(bh * s + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    x0, y0 = (nw - w) // 2, (nh - h) // 2
    return im.crop((x0, y0, x0 + w, y0 + h))


def zoom_frame(base, t, dur, s0, s1, cx=W / 2, cy=H / 2):
    """Ken Burns: crop a growing window around (cx,cy) from base, resize to WxH."""
    p = ease(t / max(1e-3, dur))
    s = s0 + (s1 - s0) * p
    vw, vh = W / s, H / s
    x0 = int(cx - vw / 2); y0 = int(cy - vh / 2)
    crop = base.crop((x0, y0, x0 + int(vw), y0 + int(vh)))
    return crop.resize((W, H), Image.LANCZOS)


def render_poster():
    """2s poster: slow push-in on the Other / snowy forest."""
    base = cover(Image.open(INTRO / 'POSTER.jpg').convert('RGB'), W, H).resize((int(W * 1.15), int(H * 1.15)), Image.LANCZOS)
    n = int(2.0 * FPS)
    frames = []
    for i in range(n):
        t = i / FPS
        frames.append(np.asarray(zoom_frame(base, t, 2.0, 1.0, 1.10, W / 2, H / 2)))
    return frames


def render_hook():
    """3s hook: Wall background (Ken Burns) + code-animated hook text fading/scaling in."""
    base = cover(Image.open(INTRO / 'HOOK.jpg').convert('RGB'), W, H).resize((int(W * 1.15), int(H * 1.15)), Image.LANCZOS)
    n = int(3.0 * FPS)
    frames = []
    # text timing: title fades 0.5-1.3s, sub fades 1.4-2.2s; subtle scale-up
    title_f = font('cinzel', 118)
    sub_f = font('corm', 54)
    for i in range(n):
        t = i / FPS
        bg = np.asarray(zoom_frame(base, t, 3.0, 1.06, 1.0, W / 2, H / 2))
        img = Image.fromarray(bg).convert('RGBA')
        d = ImageDraw.Draw(img, 'RGBA')
        # vignette to seat the text
        vy = np.zeros((H, W), np.float32)
        yy, xx = np.mgrid[0:H, 0:W]
        r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
        vig = np.clip(1 - (r - 0.55) / 0.7, 0, 1) ** 1.3
        arr = np.asarray(img)
        arr = (arr * (1 - 0.55 * vig[..., None])).astype(np.uint8)
        img = Image.fromarray(arr).convert('RGBA')
        d = ImageDraw.Draw(img, 'RGBA')
        # title
        pt = ease((t - 0.5) / 0.8)
        if pt > 0:
            sc = 1.0 + 0.06 * (1 - pt)
            a = int(255 * pt)
            tw = d.textlength(HOOK_TITLE, font=title_f)
            tx = (W - tw * sc) / 2
            ty = H * 0.40 - (title_f.size * 0.5 * sc)
            txt = HOOK_TITLE
            # halo
            d.text((W / 2, H * 0.40), txt, font=title_f, anchor='mm',
                   fill=(238, 224, 190, int(150 * pt)), stroke_width=int(5 * sc), stroke_fill=(238, 224, 190, int(110 * pt)))
            d.text((W / 2, H * 0.40), txt, font=title_f, anchor='mm', fill=(248, 246, 240, a))
        # sub
        ps = ease((t - 1.4) / 0.8)
        if ps > 0:
            a = int(255 * ps)
            d.text((W / 2, H * 0.62), HOOK_SUB, font=sub_f, anchor='mm',
                   fill=(220, 228, 236, a), stroke_width=2, stroke_fill=(20, 18, 26, int(140 * ps)))
        # thin rule under title
        if pt > 0.2:
            ra = int(200 * min(1, (t - 0.9) / 0.5))
            rw = int(W * 0.22 * ease((t - 0.9) / 0.6))
            d.line([(W / 2 - rw, H * 0.50), (W / 2 + rw, H * 0.50)], fill=(196, 150, 60, ra), width=3)
        frames.append(np.asarray(img.convert('RGB')))
    return frames


# ---- SFX synthesis (reuse mix_music.sfx shapes) ----
def movavg(x, k):
    if k <= 1:
        return x
    k = int(k)
    if k % 2 == 0:
        k += 1
    r = np.convolve(x, np.ones(k, np.float32) / k, mode='same')
    return r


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
    rng = np.random.default_rng(4242)
    total = 5.0
    N = int(total * SR)
    bed = np.zeros((N, 2), np.float32)
    # poster (0-2s): low boom impact + cold wind bed
    x = sfx('boom', 2.0, rng)
    bed[0:len(x)] += x * 0.9
    x = sfx('wind', 2.0, rng)
    bed[0:len(x)] += x * 0.28
    # hook (2-5s): rising wind + a crystal shimmer at the title, icecrack under the sub
    x = sfx('wind', 3.0, rng)
    bed[int(2 * SR):int(2 * SR) + len(x)] += x * 0.32
    x = sfx('crystal', 1.6, rng)
    bed[int(2.3 * SR):int(2.3 * SR) + len(x)] += x * 0.22
    x = sfx('icecrack', 1.0, rng)
    bed[int(3.4 * SR):int(3.4 * SR) + len(x)] += x * 0.18
    # gentle fade out at the very end so it hands off to the main video
    fo = int(0.4 * SR)
    bed[-fo:] *= np.linspace(1, 0, fo)[:, None]
    bed = np.clip(bed, -1, 1)
    return bed


def write_video_noaudio(frames, out):
    arr = np.stack(frames).astype(np.uint8)
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                    '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                    '-c:v', 'libx264', '-preset', 'medium', '-tune', 'grain',
                    '-crf', '18', '-pix_fmt', 'yuv420p', '-an', str(out)],
                   input=arr.tobytes(), check=True)


def main():
    out = '/tmp/intro.mp4'
    print('rendering poster 2s ...')
    fp = render_poster()
    print('rendering hook 3s ...')
    fh = render_hook()
    frames = fp + fh
    write_video_noaudio(frames, out + '.video.mp4')
    print('building SFX-only audio ...')
    bed = build_audio()
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR),
                    '-i', '-', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', out + '.audio.m4a'],
                   input=bed.astype(np.float32).tobytes(), check=True)
    # mux
    subprocess.run([FF, '-y', '-v', 'error', '-i', out + '.video.mp4', '-i', out + '.audio.m4a',
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy',
                    '-movflags', '+faststart', out], check=True)
    print('wrote', out, 'frames', len(frames), 'duration', round(len(frames) / FPS, 2), 's (SFX-only)')


if __name__ == '__main__':
    main()
