#!/usr/bin/env python3
"""Generate 3 SFX-only 16s hook audio options for the DUN003 (Dune) intro hook.

The user will pick one. Each is a distinct mood, SFX-only (no music, no voice):
  A - Ominous / Desert Dread  (boom + desert wind + low drone + spice crystal)
  B - Intriguing / Spice Mystery (desert wind + crystal chimes + subtle pulse)
  C - Epic / Empire Anticipation (boom + rising wind + imperial horn swell)

Outputs MP3 to 22_edit/DUN003_hook/hook_audio/
"""
import pathlib, subprocess
import numpy as np

import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / '22_edit/DUN003_hook/hook_audio'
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
    if kind == 'crystal':
        # spice-crystal chime: bright, glassy, slightly detuned
        env = np.minimum(1, t / 0.004) * np.exp(-t / 0.5)
        s = (np.sin(2 * np.pi * 1568 * t) + 0.5 * np.sin(2 * np.pi * 2637 * t)
             + 0.25 * np.sin(2 * np.pi * 3951 * t)) * env
        return np.stack([s, s], 1).astype(np.float32)
    if kind == 'drone':
        # low prescience hum: two detuned sines + slow amplitude swell
        s = (np.sin(2 * np.pi * 55 * t) + 0.6 * np.sin(2 * np.pi * 58 * t)
             + 0.25 * np.sin(2 * np.pi * 110 * t))
        swell = 0.5 + 0.5 * np.sin(2 * np.pi * t * 0.05)
        s = s * swell
        s = s + 0.05 * rng.standard_normal(n).astype(np.float32)
        return np.stack([s, s], 1).astype(np.float32) / (np.abs(s).max() + 1e-9)
    if kind == 'sandcreak':
        # dry sand-crack: noisy, filtered, transient
        env = np.exp(-t / 0.05)
        s = rng.standard_normal(n).astype(np.float32)
        ph = np.cumsum(2 * np.pi * (2200 + 1800 * np.exp(-t / 0.03)) * np.ones(n) / SR)
        s = s * np.sin(ph) * env
        s = movavg(s, 4)
        return np.stack([s, s], 1) / (np.abs(s).max() + 1e-9)
    if kind == 'horn':
        env = np.minimum(1, t / 0.3) * np.exp(-t / (dur * 0.6))
        s = (np.sin(2 * np.pi * 98 * t) + 0.4 * np.sin(2 * np.pi * 196 * t)
             + 0.2 * np.sin(2 * np.pi * 294 * t)) * env
        s = s + 0.12 * rng.standard_normal(n).astype(np.float32) * np.exp(-t / 0.05)
        return np.stack([s, s], 1).astype(np.float32)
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

    # A - Ominous / Desert Dread
    rng = np.random.default_rng(11)
    a = np.zeros((N, 2), np.float32)
    add(a, sfx('boom', 3.0, rng), 0.0, 0.9)
    add(a, sfx('wind', DUR, rng), 0.0, 0.30)
    add(a, sfx('drone', DUR, rng), 0.0, 0.18)
    add(a, sfx('crystal', 2.6, rng), 7.0, 0.20)
    add(a, sfx('sandcreak', 1.2, rng), 12.5, 0.18)
    fo = int(0.4 * SR); a[-fo:] *= np.linspace(1, 0, fo)[:, None]
    write(a, 'hook_A_desert_dread.mp3')

    # B - Intriguing / Spice Mystery
    rng = np.random.default_rng(22)
    b = np.zeros((N, 2), np.float32)
    add(b, sfx('wind', DUR, rng), 0.0, 0.26)
    add(b, sfx('drone', DUR, rng), 0.0, 0.14)
    add(b, sfx('crystal', 1.8, rng), 1.0, 0.16)
    add(b, sfx('crystal', 1.8, rng), 6.5, 0.16)
    add(b, sfx('pulse', DUR, rng), 2.5, 0.28)
    add(b, sfx('crystal', 2.2, rng), 11.0, 0.18)
    fo = int(0.4 * SR); b[-fo:] *= np.linspace(1, 0, fo)[:, None]
    write(b, 'hook_B_spice_mystery.mp3')

    # C - Epic / Empire Anticipation
    rng = np.random.default_rng(33)
    c = np.zeros((N, 2), np.float32)
    add(c, sfx('boom', 2.5, rng), 0.0, 0.9)
    add(c, sfx('wind', DUR, rng), 0.0, 0.28)
    add(c, sfx('drone', DUR, rng), 0.0, 0.16)
    add(c, sfx('horn', 5.0, rng), 3.0, 0.32)
    add(c, sfx('horn', 3.5, rng), 9.5, 0.30)
    add(c, sfx('boom', 2.0, rng), 12.0, 0.55)
    fo = int(0.4 * SR); c[-fo:] *= np.linspace(1, 0, fo)[:, None]
    write(c, 'hook_C_empire_anticipation.mp3')


if __name__ == '__main__':
    main()
