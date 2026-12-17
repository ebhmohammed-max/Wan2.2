#!/usr/bin/env python3
"""Generate 3 SFX-only 16s hook audio options for AU-001 'The Fleet That Fed Rome'.

The user will pick one. Each is a distinct mood, SFX-only (no music, no voice):
  A - Grave / Winter Sea   (boom + cold wind + deep water rumble + distant horn)
  B - Intriguing / Engineering (water pulse + metallic resonance + subtle heartbeat)
  C - Epic / Systems       (boom + rising wind + horn swell + deep pulse)

Outputs MP3 to 22_edit/AU-001_The_Fleet_That_Fed_Rome/hook_audio/
"""
import pathlib, subprocess
import numpy as np

import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / '22_edit/AU-001_The_Fleet_That_Fed_Rome/hook_audio'
OUT.mkdir(parents=True, exist_ok=True)
SR = 48000
DUR = 16.0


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
    if kind == 'water':
        # deep water rumble: low filtered noise with slow swell
        s = rng.standard_normal(n).astype(np.float32)
        s = np.cumsum(s); s -= movavg(s, 2401)
        s /= np.abs(s).max() + 1e-9
        swell = 0.5 + 0.5 * np.sin(2 * np.pi * t * 0.045 + 0.7)
        s = s * swell
        low = (np.sin(2 * np.pi * 40 * t) + 0.4 * np.sin(2 * np.pi * 60 * t)) * 0.3
        return np.stack([s + low, s + low], 1).astype(np.float32)
    if kind == 'horn':
        env = np.minimum(1, t / 0.3) * np.exp(-t / (dur * 0.6))
        s = (np.sin(2 * np.pi * 98 * t) + 0.4 * np.sin(2 * np.pi * 196 * t)
             + 0.2 * np.sin(2 * np.pi * 294 * t)) * env
        s = s + 0.12 * rng.standard_normal(n).astype(np.float32) * np.exp(-t / 0.05)
        return np.stack([s, s], 1).astype(np.float32)
    if kind == 'metal':
        # metallic resonance: inharmonic partials, long decay
        partials = [(620, 0.5), (930, 0.3), (1240, 0.2), (1850, 0.1)]
        s = np.zeros(n, np.float32)
        for f, a in partials:
            s += a * np.sin(2 * np.pi * f * t) * np.exp(-t / 1.2)
        s += 0.05 * rng.standard_normal(n).astype(np.float32) * np.exp(-t / 0.3)
        return np.stack([s, s], 1) / (np.abs(s).max() + 1e-9)
    if kind == 'pulse':
        # subtle low heartbeat-like pulse for tension
        out = np.zeros(n, np.float32)
        beat = 60 / 70.0
        for b0 in np.arange(0.3, dur - 0.5, beat):
            for off, amp in ((0.0, 1.0), (0.22, 0.6)):
                i0 = int((b0 + off) * SR); m = int(0.16 * SR)
                if i0 + m >= n:
                    continue
                tt = np.arange(m) / SR
                out[i0:i0 + m] += amp * np.sin(2 * np.pi * (50 - 55 * tt) * tt) * np.exp(-tt / 0.045)
        out /= np.abs(out).max() + 1e-9
        return np.stack([out, out], 1)
    if kind == 'crystal':
        env = np.minimum(1, t / 0.004) * np.exp(-t / 0.5)
        s = (np.sin(2 * np.pi * 1568 * t) + 0.5 * np.sin(2 * np.pi * 2637 * t)
             + 0.25 * np.sin(2 * np.pi * 3951 * t)) * env
        return np.stack([s, s], 1).astype(np.float32)
    raise ValueError(kind)


def add(bed, x, at, gain):
    i0 = int(at * SR)
    i1 = min(bed.shape[0], i0 + x.shape[0])
    if i1 > i0:
        bed[i0:i1] += x[:i1 - i0] * gain


def write(arr, name):
    arr = np.clip(arr, -1, 1)
    p = OUT / name
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR),
                    '-i', '-', '-c:a', 'libmp3lame', '-b:a', '256k', str(p)],
                   input=arr.astype(np.float32).tobytes(), check=True)
    print('wrote', p, round(arr.shape[0] / SR, 2), 's')


def main():
    N = int(DUR * SR)

    # A - Grave / Winter Sea
    rng = np.random.default_rng(71)
    a = np.zeros((N, 2), np.float32)
    add(a, sfx('boom', 3.0, rng), 0.0, 0.9)
    add(a, sfx('wind', DUR, rng), 0.0, 0.30)
    add(a, sfx('water', DUR, rng), 1.0, 0.25)
    add(a, sfx('horn', 4.0, rng), 6.5, 0.22)
    fo = int(0.4 * SR); a[-fo:] *= np.linspace(1, 0, fo)[:, None]
    write(a, 'hook_A_grave_winter_sea.mp3')

    # B - Intriguing / Engineering
    rng = np.random.default_rng(82)
    b = np.zeros((N, 2), np.float32)
    add(b, sfx('water', DUR, rng), 0.0, 0.22)
    add(b, sfx('metal', 3.0, rng), 1.5, 0.30)
    add(b, sfx('pulse', DUR, rng), 2.5, 0.28)
    add(b, sfx('metal', 2.5, rng), 7.5, 0.25)
    add(b, sfx('crystal', 2.0, rng), 11.5, 0.16)
    fo = int(0.4 * SR); b[-fo:] *= np.linspace(1, 0, fo)[:, None]
    write(b, 'hook_B_engineering.mp3')

    # C - Epic / Systems
    rng = np.random.default_rng(93)
    c = np.zeros((N, 2), np.float32)
    add(c, sfx('boom', 2.5, rng), 0.0, 0.9)
    add(c, sfx('wind', DUR, rng), 0.0, 0.28)
    add(c, sfx('water', DUR, rng), 1.5, 0.20)
    add(c, sfx('horn', 5.0, rng), 3.0, 0.32)
    add(c, sfx('pulse', DUR, rng), 6.0, 0.25)
    add(c, sfx('boom', 2.0, rng), 12.0, 0.55)
    fo = int(0.4 * SR); c[-fo:] *= np.linspace(1, 0, fo)[:, None]
    write(c, 'hook_C_epic_systems.mp3')


if __name__ == '__main__':
    main()
