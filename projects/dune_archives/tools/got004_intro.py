#!/usr/bin/env python3
"""16-second hook: original-speed narration, 16 full-screen backgrounds + living creatures.

No title/context cards, desks or photo mockups. All 16 original images remain
full-screen backgrounds. Separately generated direwolf, mammoth and giant cutouts
are selectively composited and gently animated; no Walkers appear in the hook. Output: /tmp/intro.mp4, 1080p/24fps, stereo AAC 48kHz.
"""
import pathlib, subprocess, sys
import numpy as np
from PIL import Image
import cv2

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'data'))

import imageio_ffmpeg  # noqa: E402
FF = imageio_ffmpeg.get_ffmpeg_exe()

HOOK_DIR = ROOT / '19_batches/GOT004/hook_images'
CREATURE_DIR = ROOT / '19_batches/GOT004/hook_creatures'
HOOK_AUDIO = ROOT / '22_edit/GOT004/hook_voiceover/hook_04_16s.mp3'
W, H, FPS = 1920, 1080, 24
SR = 48000
HOOK_DUR = 16.0
PER_IMG = 1.0          # 1 image per second
BRIDGE_FADE_FRAMES = 10  # fade through black into the body's existing 0.5s fade-in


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


# Full-screen backgrounds are never made into props, cards or framed photographs.
PUSH_SHOTS = {1, 16}
# shot: (separate generated asset, rendered height, horizontal centre, feet baseline)
CREATURE_SHOTS = {
    4: ('direwolf', 525, 630, 1040),
    5: ('direwolf', 555, 1260, 1050),
    6: ('mammoth', 650, 1230, 1035),
    9: ('mammoth', 590, 740, 1040),
    11: ('giant', 760, 1400, 1060),
    14: ('giant', 720, 610, 1050),
}


def creature_layer(sprite, progress, phase):
    """Very subtle breathing/sway, feet fixed; never slide a standing creature.

    Only the upper torso deforms (under 2px). This is image-based 2.5D motion,
    not a claim of fully articulated creature animation.
    """
    pixels = np.asarray(sprite).astype(np.float32)
    h, w = pixels.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    upper_body = np.sin(np.pi * np.clip((1 - yy / max(h-1, 1)), 0, 1)) ** 2
    breath = np.sin(phase + progress * np.pi * .75)
    map_x = xx + 1.8 * breath * upper_body
    map_y = yy + 1.2 * breath * upper_body
    # Premultiply colour before remapping to avoid black fringes around fine fur.
    pixels[:, :, :3] *= pixels[:, :, 3:4] / 255
    warped = cv2.remap(pixels, map_x.astype(np.float32), map_y.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    alpha = warped[:, :, 3:4] / 255
    warped[:, :, :3] /= np.maximum(alpha, 1e-6)
    return Image.fromarray(np.clip(warped, 0, 255).astype(np.uint8))


def composite_creature(background, sprite, spec, progress, shot):
    _, height, centre, baseline = spec
    width = round(sprite.width * height / sprite.height)
    layer = sprite.resize((width, height), Image.LANCZOS)
    layer = creature_layer(layer, progress, shot * .7)
    pixels = np.asarray(layer).astype(np.float32)
    # Cool, low-key treatment integrates generated wildlife into northern night.
    pixels[:, :, :3] *= np.array([.56, .66, .79], np.float32)
    # A little atmospheric haze at the feet, without covering the background.
    lower = np.linspace(0, 1, height, dtype=np.float32)[:, None, None] ** 6
    pixels[:, :, :3] = pixels[:, :, :3] * (1 - .24*lower) + np.array([59, 76, 91]) * .24*lower
    layer = Image.fromarray(np.clip(pixels, 0, 255).astype(np.uint8))
    scene = background.convert('RGBA')
    scene.alpha_composite(layer, (round(centre - width/2), baseline - height))
    return scene.convert('RGB')


def hook_frames():
    """Exactly 24 frames per image, no overlaps; 384 total frames."""
    creatures = {}
    for name, *_ in CREATURE_SHOTS.values():
        if name not in creatures:
            with Image.open(CREATURE_DIR / f'{name}.png') as image:
                creatures[name] = image.convert('RGBA')
    n_per = int(PER_IMG * FPS)
    for shot in range(1, 17):
        with Image.open(HOOK_DIR / f'hook_{shot:02d}.jpg') as image:
            base = cover(image.convert('RGB'), W, H)
        for i in range(n_per):
            progress = ease(i / (n_per - 1))
            if shot in CREATURE_SHOTS:
                spec = CREATURE_SHOTS[shot]
                frame = composite_creature(base, creatures[spec[0]], spec, progress, shot)
            elif shot in PUSH_SHOTS:
                # Restrained 2% push-in on two establishing images only.
                scale = 1 - .02 * progress
                cw, ch = W * scale, H * scale
                frame = base.crop(((W-cw)/2, (H-ch)/2, (W+cw)/2, (H+ch)/2)).resize((W, H), Image.LANCZOS)
            else:
                frame = base
            # Deliberate scene handoff: dissolve through black, not an abrupt cut
            # into the body renderer's existing fade-up. No extra card or runtime.
            if shot == 16 and i >= n_per - BRIDGE_FADE_FRAMES:
                fade = 1 - ease((i - (n_per - BRIDGE_FADE_FRAMES)) / (BRIDGE_FADE_FRAMES - 1))
                frame = Image.fromarray((np.asarray(frame).astype(np.float32) * fade).astype(np.uint8))
            yield np.asarray(frame)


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
    p.check_returncode()
    # ffmpeg emits INTERLEAVED stereo: L0,R0,L1,R1,... . Reshape, do not
    # duplicate every scalar: that doubled sample count and halved the voice speed.
    a = np.frombuffer(p.stdout, dtype=np.float32).reshape(-1, 2)
    if a.shape[0] < n:
        a = np.vstack([a, np.zeros((n - a.shape[0], 2), np.float32)])
    return a[:n]


def build_audio():
    """Untouched voice timing/pitch, speech-first loudness, very quiet ambience."""
    vo = decode_wav(HOOK_AUDIO, HOOK_DUR).copy()
    peak = float(np.abs(vo).max())
    if peak <= 1e-6:
        raise ValueError('Hook voiceover is silent')
    # Normalize speech alone first, so effects cannot determine voice loudness.
    vo *= 0.78 / peak
    rng = np.random.default_rng(7)
    wind = sfx('wind', HOOK_DUR, rng)
    wind *= 0.008 / max(float(np.abs(wind).max()), 1e-9)
    # Fade ambience only; never fade out the last spoken words.
    fin, fout = int(.25 * SR), int(.5 * SR)
    wind[:fin] *= np.linspace(0, 1, fin)[:, None]
    wind[-fout:] *= np.linspace(1, 0, fout)[:, None]
    # No opening boom, distortion, time-stretching, pitch shift or dramatic FX.
    return (vo + wind).astype(np.float32)


def main():
    print(f'rendering hook {HOOK_DUR}s (16 images, 1/sec, full-screen backgrounds + separate living creatures, original-speed voice) ...')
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
