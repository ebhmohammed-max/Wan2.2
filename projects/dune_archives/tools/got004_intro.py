#!/usr/bin/env python3
"""GOT004 intro builder: 16s engaging hook (16 images, 1 per second) + voiceover + SFX.

Per user: the first 16s is a visual hook — 16 images, one per second, each with a gentle
zoom-in, over which the voiceover (hook_04, padded to exactly 16s) plays with a subtle SFX bed.
The main video follows unchanged. NO title card, NO context card.

Structure:
  0.0-16.0s  HOOK: 16 images (hook_01..hook_16, one per second), each cover-filled to
             1920x1080 with a slow push-in (zoom-in), VOICEOVER (hook_04_16s) + subtle
             wind/boom SFX.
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

HOOK_DIR = ROOT / '19_batches/GOT004/hook_images'
HOOK_AUDIO = ROOT / '22_edit/GOT004/hook_voiceover/hook_04_16s.mp3'
W, H, FPS = 1920, 1080, 24
SR = 48000
HOOK_DUR = 16.0
PER_IMG = 1.0          # 1 image per second
ZOOM_FROM, ZOOM_TO = 1.00, 0.93   # gentle push-in crop window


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


def hook_frames():
    """Yield frames for the 16s hook: 16 images, one per second, gentle zoom-in each."""
    files = [HOOK_DIR / f'hook_{i:02d}.jpg' for i in range(1, 17)]
    n_per = int(PER_IMG * FPS)
    for path in files:
        base = cover(Image.open(path).convert('RGB'), W, H)
        over = base.resize((int(W * 1.10), int(H * 1.10)), Image.LANCZOS)
        for i in range(n_per):
            t = i / n_per
            p = ease(t)
            cw, ch = over.width, over.height
            vw = cw * (ZOOM_FROM - (ZOOM_FROM - ZOOM_TO) * p)
            vh = ch * (ZOOM_FROM - (ZOOM_FROM - ZOOM_TO) * p)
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
    if kind == 'boom':
        env = np.minimum(1, t / 0.02) * np.exp(-t / 0.9)
        s = (np.sin(2 * np.pi * 55 * t) + 0.3 * np.sin(2 * np.pi * 82 * t)) * env
        s += 0.2 * rng.standard_normal(n).astype(np.float32) * np.exp(-t / 0.12)
        return np.stack([s, s], 1).astype(np.float32)
    raise ValueError(kind)


def decode_wav(path, dur):
    """Decode an audio file to float32 stereo array of `dur` seconds."""
    n = int(dur * SR)
    p = subprocess.run([FF, '-v', 'error', '-i', str(path), '-ac', '2', '-ar', str(SR),
                        '-f', 'f32le', '-'], capture_output=True, text=False)
    a = np.frombuffer(p.stdout, dtype=np.float32)
    if a.ndim == 1:
        a = np.stack([a, a], 1)
    a = a.reshape(-1, 2)
    if a.shape[0] < n:
        a = np.vstack([a, np.zeros((n - a.shape[0], 2), np.float32)])
    return a[:n]


def build_audio():
    """Voiceover + subtle SFX bed, normalized, with a short tail fade."""
    N = int(HOOK_DUR * SR)
    rng = np.random.default_rng(7)
    bed = np.zeros((N, 2), np.float32)
    # subtle wind SFX under the voice
    bed += sfx('wind', HOOK_DUR, rng) * 0.16
    # a soft boom at the very start
    x = sfx('boom', 1.6, rng)
    bed[:x.shape[0]] += x * 0.30
    # voiceover
    vo = decode_wav(HOOK_AUDIO, HOOK_DUR)
    bed += vo
    # gentle fade in/out so it lands clean
    fin = int(0.25 * SR); bed[:fin] *= np.linspace(0, 1, fin)[:, None]
    fout = int(1.0 * SR); bed[-fout:] *= np.linspace(1, 0, fout)[:, None]
    # normalize
    mx = np.abs(bed).max() + 1e-9
    bed = bed / mx * 0.85
    return bed.astype(np.float32)


def main():
    print(f'rendering hook {HOOK_DUR}s (16 images, 1/sec, gentle zoom-in, voiceover + SFX) ...')
    fh = hook_frames()
    audio = build_audio()

    # write audio to a temp wav, feed video frames via stdin (OOM-safe streaming)
    tmp_wav = '/tmp/intro_audio.wav'
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR),
                    '-i', '-', '-c:a', 'pcm_s16le', tmp_wav],
                   input=audio.astype(np.float32).tobytes(), check=True)

    total = int(HOOK_DUR * FPS)
    cmd = [FF, '-y', '-v', 'error',
           '-f', 'rawvideo', '-vcodec', 'rawvideo', '-s', f'{W}x{H}',
           '-pix_fmt', 'rgb24', '-r', str(FPS), '-i', '-',
           '-i', tmp_wav,
           '-map', '0:v', '-map', '1:a',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
           '-c:a', 'aac', '-b:a', '192k', '-ar', str(SR), '-ac', '2',
           '-shortest', '/tmp/intro.mp4']
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    try:
        for fr in fh:
            p.stdin.write(fr.tobytes())
        p.stdin.close()
    except BrokenPipeError:
        pass
    rc = p.wait()
    if rc != 0:
        print('ffmpeg failed rc', rc); sys.exit(rc)
    print(f'wrote /tmp/intro.mp4 frames {total} duration {HOOK_DUR:.2f} s')


if __name__ == '__main__':
    main()
