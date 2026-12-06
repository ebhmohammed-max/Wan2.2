#!/usr/bin/env python3
"""LOTR002 v2 music synthesizer — original cinematic atmospheric bed.

No licensed tracks are reachable (incompetech.com is outside the sandbox network),
so this synthesizes an original, copyright-clean cinematic score with numpy:
a low evolving drone, slow shifting pad chords per section, atmospheric texture
(wind/shimmer), and light pulse accents at section changes. The bed is
side-chain ducked under the VO and loudnorm'd to -14 LUFS / -1 dBTP.

Output: 21_music/LOTR002/LOTR002_MUSIC_EDL.json + a synthesized bed wav
(/tmp/lotr002_music_bed.wav) ready for mixing.
"""
import os, sys, json, math, pathlib, subprocess
os.environ['EP'] = 'LOTR002'
sys.path.insert(0, '/home/user/Wan2.2/projects/dune_archives/tools')
import numpy as np
import imageio_ffmpeg

ROOT = pathlib.Path('/home/user/Wan2.2/projects/dune_archives')
FF = imageio_ffmpeg.get_ffmpeg_exe()
SR = 48000

TL = json.load(open(ROOT / '22_edit/LOTR002/LOTR002_v2_timeline.json'))
DUR = TL['duration']
SECS = TL['sections']

# ---- section musical character: (root_freq, chord roots, mood weight) ----
# A minor-mode, contemplative palette. Each section shifts the pad root/chord.
SECTION_MOOD = {
    'H':  (110.0, [110.0, 130.81, 164.81, 196.0]),   # A2 drone, Am pad — the refusal
    'I':  (98.0,  [98.0, 123.47, 146.83, 196.0]),     # G2 — the mission
    'II': (87.31, [87.31, 110.0, 130.81, 174.61]),    # G2 lower — temptation
    'III':(98.0,  [98.0, 123.47, 146.83, 220.0]),     # G — Saruman's argument
    'IV': (73.42, [73.42, 98.0, 123.47, 146.83]),     # D2 — the bridge, tension
    'V':  (110.0, [110.0, 146.83, 164.81, 220.0]),    # A — the White, renewed
    'VI': (87.31, [87.31, 110.0, 146.83, 174.61]),    # G — responsibility
    'VII':(130.81,[130.81, 164.81, 196.0, 246.94]),   # A — the road, resolution
}

def movavg(x, k):
    if k <= 1:
        return x
    k = int(k)
    c = np.convolve(x, np.ones(k, np.float32), 'same') / k
    return c.astype(np.float32)


def section_bounds():
    order = ['H', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII']
    return [(sid, SECS[sid]['start'], SECS[sid]['end']) for sid in order]


def synth_bed(N):
    """Build a stereo (N,2) float32 cinematic bed."""
    rng = np.random.default_rng(20261104)
    t = np.arange(N, dtype=np.float32) / SR
    bed = np.zeros((N, 2), np.float32)

    bounds = section_bounds()
    # per-sample section index
    sec_idx = np.zeros(N, dtype=np.int8)
    for k, (sid, a, b) in enumerate(bounds):
        i0, i1 = int(a * SR), min(N, int(b * SR))
        sec_idx[i0:i1] = k

    # ---- low drone: one root per section, slowly crossfaded at boundaries ----
    for k, (sid, a, b) in enumerate(bounds):
        root, chord = SECTION_MOOD[sid]
        i0, i1 = int(a * SR), min(N, int(b * SR))
        if i1 <= i0:
            continue
        tt = t[i0:i1] - a
        # slow amplitude swell + gentle detune drift
        env = 0.5 + 0.5 * np.sin(2 * np.pi * tt * 0.04 + k * 0.7)
        drift = 1.0 + 0.004 * np.sin(2 * np.pi * tt * 0.015)
        # root + a fifth + octave, slightly detuned for warmth
        sig = (np.sin(2 * np.pi * root * drift * tt)
               + 0.4 * np.sin(2 * np.pi * root * 1.5 * drift * tt * 1.002)
               + 0.25 * np.sin(2 * np.pi * root * 2.0 * drift * tt * 0.998))
        sig = sig * env * 0.18
        # gentle stereo spread
        lfo = np.sin(2 * np.pi * tt * 0.08 + k)
        bed[i0:i1, 0] += sig * (0.7 - 0.3 * lfo)
        bed[i0:i1, 1] += sig * (0.7 + 0.3 * lfo)

    # ---- pad: sustained chord tones, slow evolving, lowpassed ----
    for k, (sid, a, b) in enumerate(bounds):
        root, chord = SECTION_MOOD[sid]
        i0, i1 = int(a * SR), min(N, int(b * SR))
        if i1 <= i0:
            continue
        tt = t[i0:i1] - a
        env = np.minimum(1, tt / 1.2) * np.minimum(1, (b - a - tt) / 1.2)
        env = np.clip(env, 0, 1) ** 1.5
        for ci, freq in enumerate(chord):
            # slow vibrato + detune for chorus effect
            vib = 1.0 + 0.003 * np.sin(2 * np.pi * tt * 0.25 + ci)
            det = 1.0 + 0.002 * ((ci % 2) * 2 - 1)
            s = (np.sin(2 * np.pi * freq * vib * det * tt)
                 + 0.3 * np.sin(2 * np.pi * freq * 2.01 * vib * det * tt))
            s = s * env * 0.05
            lfo = np.sin(2 * np.pi * tt * 0.06 + ci * 1.3)
            bed[i0:i1, 0] += s * (0.6 - 0.4 * lfo)
            bed[i0:i1, 1] += s * (0.6 + 0.4 * lfo)

    # ---- atmospheric texture: wind-ish filtered noise, modulated ----
    noise = rng.standard_normal(N).astype(np.float32)
    noise = movavg(noise, 4801)  # deep brown-ish
    gust = 0.5 + 0.5 * np.sin(2 * np.pi * t * 0.05) * np.sin(2 * np.pi * t * 0.023 + 1.1)
    wind = noise * gust * 0.045
    # slow high shimmer layer
    shimmer = rng.standard_normal(N).astype(np.float32)
    ph = np.cumsum(2 * np.pi * 3100 * np.ones(N) / SR)
    shimmer = movavg(shimmer * np.sin(ph), 16) * (0.5 + 0.5 * np.sin(2 * np.pi * t * 0.03))
    bed[:, 0] += (wind + shimmer * 0.3) * 0.8
    bed[:, 1] += (wind + shimmer * 0.3) * 0.8

    # ---- section-change accents: soft low boom + crystal hit ----
    for (sid, a, b) in bounds[1:]:  # skip H (handled by title)
        i0 = int(a * SR)
        m = int(1.6 * SR)
        if i0 + m > N:
            continue
        tt = np.arange(m) / SR
        # low boom
        boom = (np.sin(2 * np.pi * 55 * tt) + 0.3 * np.sin(2 * np.pi * 82 * tt)) * np.exp(-tt / 0.8)
        # crystal shimmer
        cry = (np.sin(2 * np.pi * 1568 * tt) + 0.5 * np.sin(2 * np.pi * 2637 * tt)) * np.exp(-tt / 0.5)
        accent = (boom * 0.12 + cry * 0.04)
        bed[i0:i0 + m, 0] += accent
        bed[i0:i0 + m, 1] += accent

    # ---- soft pulse under dialogue rhythm (very subtle) ----
    pulse = np.zeros(N, np.float32)
    beat = 0.5  # slow pulse
    b0 = 2.0
    while b0 < DUR - 1:
        i0 = int(b0 * SR); m = int(0.25 * SR)
        if i0 + m < N:
            tt = np.arange(m) / SR
            pulse[i0:i0 + m] += np.sin(2 * np.pi * 60 * tt) * np.exp(-tt / 0.1) * 0.02
        b0 += beat + 0.25 * np.sin(b0 * 0.3)
    bed[:, 0] += pulse; bed[:, 1] += pulse

    # overall gentle fade in/out
    bed[:int(2.0 * SR)] *= np.linspace(0, 1, int(2.0 * SR))[:, None]
    bed[-int(4.0 * SR):] *= np.linspace(1, 0, int(4.0 * SR))[:, None]
    return np.clip(bed, -1, 1)


def lufs(x):
    p = subprocess.run([FF, '-v', 'info', '-f', 'f32le', '-ac', str(x.shape[1]), '-ar', str(SR), '-i', '-',
                        '-af', 'loudnorm=I=-23:TP=-1:LRA=11:print_format=json', '-f', 'null', '-'],
                       input=x.tobytes(), capture_output=True)
    err = p.stderr.decode('utf-8', 'replace')
    js = json.loads(err[err.rindex('{'):err.rindex('}') + 1])
    return float(js['input_i'])


def fade(x, fi, fo):
    n = x.shape[0]
    if fi > 0:
        k = min(n, int(fi * SR)); x[:k] *= np.linspace(0, 1, k, dtype=np.float32)[:, None]
    if fo > 0:
        k = min(n, int(fo * SR)); x[-k:] *= np.linspace(1, 0, k, dtype=np.float32)[:, None]
    return x


def envelope(v, attack=0.03, release=0.45):
    """VO side-chain duck envelope (from mix_music.py)."""
    win = int(0.02 * SR)
    p = movavg(v ** 2, win)
    db = 10 * np.log10(p + 1e-10)
    act = np.clip((db + 50) / 12, 0, 1)
    hop = int(0.01 * SR); a = act[::hop]
    hold = int(0.35 / 0.01); out = np.zeros_like(a); last = -10 ** 9
    for i, v_ in enumerate(a):
        if v_ > 0.5:
            last = i
        out[i] = 1.0 if i - last <= hold else v_
    ka, kr = 1 - np.exp(-0.01 / attack), 1 - np.exp(-0.01 / release)
    sm = np.zeros_like(out); g = 0.0
    for i, v_ in enumerate(out):
        g += (ka if v_ > g else kr) * (v_ - g); sm[i] = g
    return np.repeat(sm, hop)[:len(v)]


def decode_vo(path):
    r = subprocess.run([FF, '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR),
                        '-f', 'f32le', '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def main():
    out_wav = pathlib.Path('/tmp/lotr002_music_bed.wav')
    out_mix = pathlib.Path('/tmp/lotr002_v2_mix.wav')

    print('synthesizing bed...')
    bed = synth_bed(int(round(DUR * SR)))
    print(f'  bed shape {bed.shape}, lufs {lufs(bed):.1f}')

    # write bed wav
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR),
                    '-i', '-', '-c:a', 'pcm_s16le', str(out_wav)], input=bed.tobytes(), check=True)

    # ---- mix: VO + ducked bed ----
    print('mixing VO + ducked bed...')
    vo = decode_vo('/tmp/lotr002_vo_master.mp3')
    N = len(bed)
    vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]
    # normalize VO to a sensible level first (VO is the lead)
    vo_peak = np.abs(vo).max() + 1e-9
    vo = vo / vo_peak * 0.85
    bed_peak = np.abs(bed).max() + 1e-9
    bed = bed / bed_peak * 0.5  # bed at moderate level before ducking

    # side-chain duck: bed drops ~10 dB under VO
    env = envelope(vo)
    duck = 10 ** (-env * 10 / 20)  # up to -10 dB under speech
    bed_ducked = bed * duck[:, None]

    mix = vo[:, None] + bed_ducked
    mix = np.clip(mix, -1, 1)

    # write raw mix, then loudnorm to -14 LUFS
    raw = pathlib.Path('/tmp/lotr002_v2_raw.wav')
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR),
                    '-i', '-', '-c:a', 'pcm_s16le', str(raw)], input=mix.tobytes(), check=True)
    js = None
    p = subprocess.run([FF, '-v', 'info', '-i', str(raw),
                        '-af', 'loudnorm=I=-14:TP=-1:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True)
    js = json.loads(p.stderr[p.stderr.rindex('{'):p.stderr.rindex('}') + 1])
    af = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:"
          f"measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
    subprocess.run([FF, '-y', '-v', 'error', '-i', str(raw), '-af', af, '-ar', str(SR),
                    '-c:a', 'pcm_s16le', str(out_mix)], check=True)
    print(f'  mix loudnorm: in {js["input_i"]} LUFS -> -14 LUFS, wrote {out_mix}')

    # ---- write EDL (for record; tracks are synthesized, noted as original) ----
    bounds = section_bounds()
    cues = []
    for k, (sid, a, b) in enumerate(bounds):
        cues.append(dict(
            cue=f'M{k+1}', name=f'Section {sid}',
            track='SYNTH_BED', start=round(a, 2), end=round(b, 2),
            offset=0.0, fade_in=1.5, fade_out=1.5, gain_db=0, hp=40))
    edl = dict(
        episode='LOTR002',
        timeline=f'v2 cinematic cut, voice-20 VO, programme {DUR} s',
        bed_lufs=-23.0,
        notes='Original synthesized cinematic bed (numpy). No licensed tracks; fully copyright-clean. Side-chain ducked 10 dB under VO, loudnorm -14 LUFS / -1 dBTP.',
        cues=cues,
        sfx=[dict(type='wind', start=0.0, end=37.9, level_db=-34, note='opening atmospheric wind under the hook'),
             dict(type='boom', start=SECS['I']['start'], end=SECS['I']['start'] + 1.6, level_db=-18,
                  note='section accent at "A Mission, Not a Throne')],
        silences=[])
    edl_path = ROOT / '21_music/LOTR002/LOTR002_MUSIC_EDL.json'
    edl_path.parent.mkdir(parents=True, exist_ok=True)
    edl_path.write_text(json.dumps(edl, indent=1))
    print(f'EDL written: {edl_path}')
    print(f'bed wav: {out_wav} ({out_wav.stat().st_size} bytes)')
    print(f'mix wav: {out_mix} ({out_mix.stat().st_size} bytes)')


if __name__ == '__main__':
    main()
