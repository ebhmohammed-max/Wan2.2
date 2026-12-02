#!/usr/bin/env python3
"""GOT004 intro builder: 10s title card (zoom-in) + ~6s context card, SFX-only (no music/voice).

Both cards are AI-GENERATED IMAGES with their typography baked in (NOT code-rendered text).
Code only animates them (slow zoom-in) and adds SFX.

Structure (per user):
  0.0-10.0s   POSTER.jpg   - 16:9 Game of Thrones title card (AI image, actual GoT-style typography),
                            slow ZOOM-IN motion, SFX
  10.0-16.0s  INFO.jpg     - 16:9 "what you need to know before you watch" context card (AI image,
                            actual typography, sentences not bullets), slow zoom-in, SFX
Output: /tmp/intro.mp4 (1920x1080, 24fps, H.264/AAC 48k stereo) -> concatenates with the body.

  python tools/got004_intro.py
"""
import pathlib, subprocess, sys
import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'data'))

import imageio_ffmpeg  # noqa: E402
FF = imageio_ffmpeg.get_ffmpeg_exe()

INTRO = ROOT / '19_batches/GOT004/intro'
W, H, FPS = 1920, 1080, 24
SR = 48000

POSTER_DUR = 10.0
INFO_DUR = 6.0


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def cover(im, w, h):
    """Scale image to cover w x h, centre-crop (16:9 source fills the frame)."""
    bw, bh = im.size
    s = max(w / bw, h / bh)
    nw, nh = int(bw * s + 0.5), int(bh * s + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    x0, y0 = (nw - w) // 2, (nh - h) // 2
    return im.crop((x0, y0, x0 + w, y0 + h))


def zoom_frames(path, dur):
    """Load an AI image, cover-fill to 1920x1080, render a slow push-in (zoom-in)."""
    base = cover(Image.open(path).convert('RGB'), W, H)
    over = base.resize((int(W * 1.16), int(H * 1.16)), Image.LANCZOS)
    n = int(dur * FPS)
    for i in range(n):
        t = i / FPS
        p = ease(t / dur)
        cw, ch = over.width, over.height
        vw = cw * (1.0 - 0.10 * p)
        vh = ch * (1.0 - 0.10 * p)
        cx, cy = cw / 2, ch / 2
        crop = over.crop((int(cx - vw / 2), int(cy - vh / 2),
                          int(cx + vw / 2), int(cy + vh / 2)))
        yield np.asarray(crop.resize((W, H), Image.LANCZOS))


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
    rng = np.random.default_rng(55500)
    total = POSTER_DUR + INFO_DUR
    N = int(total * SR)
    bed = np.zeros((N, 2), np.float32)
    # title card (0-10s): low boom at the start + cold wind bed building through the zoom
    x = sfx('boom', 3.0, rng)
    bed[0:len(x)] += x * 0.85
    x = sfx('wind', POSTER_DUR, rng)
    bed[0:len(x)] += x * 0.30
    x = sfx('crystal', 2.4, rng)
    bed[int(4.5 * SR):int(4.5 * SR) + len(x)] += x * 0.18
    # info card (10-16s): quiet cold wind + a soft crystal shimmer at the handoff
    x = sfx('wind', INFO_DUR, rng)
    bed[int(POSTER_DUR * SR):int(POSTER_DUR * SR) + len(x)] += x * 0.26
    x = sfx('crystal', 1.6, rng)
    bed[int((POSTER_DUR + 0.8) * SR):int((POSTER_DUR + 0.8) * SR) + len(x)] += x * 0.14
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
    print(f'rendering title card {POSTER_DUR}s (zoom-in) ...')
    fp = zoom_frames(INTRO / 'POSTER.jpg', POSTER_DUR)
    print(f'rendering info card {INFO_DUR}s (zoom-in) ...')
    fi = zoom_frames(INTRO / 'INFO.jpg', INFO_DUR)

    def chain(a, b):
        yield from a
        yield from b

    frames = chain(fp, fi)
    total = int(POSTER_DUR * FPS) + int(INFO_DUR * FPS)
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
