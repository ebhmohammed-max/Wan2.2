#!/usr/bin/env python3
"""LOTR002 v3 music synthesizer — original cinematic SCORING (not noise).

Replaces the v2 drone/noise bed with a proper orchestral-style score:
every section gets its own KEY, CHORD PROGRESSION, MELODY, BASS line and
ARPEGGIO/TEXTURE, synthesized from scratch with numpy (ADSR envelopes,
layered waveforms, light percussion). Each section is a distinct, recognizable
musical cue — matched to the narration's emotional arc, like the LOTR001
approach of scene-specific named tracks. Fully copyright-clean.

The bed is side-chain ducked under the VO and loudnorm'd to -14 LUFS / -1 dBTP.

Output: 21_music/LOTR002/LOTR002_MUSIC_EDL.json + bed/mix wav.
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

# ---------------------------------------------------------------------------
# Musical theory helpers
# ---------------------------------------------------------------------------
A4 = 440.0
NOTE_NAMES = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']

def ntf(name):
    """note name -> freq. e.g. 'A4', 'C#3', 'Eb4' (flats auto-converted)."""
    import re
    m = re.match(r'([A-G])(#|b)?(-?\d)', name)
    letter, acc, octv = m.group(1), m.group(2) or '', int(m.group(3))
    if acc == 'b':
        # convert flat to sharp: Cb=B, Eb=D#, Fb=E, Gb=F#, Ab=G#, Bb=A#
        flat_map = {'C': 'B', 'D': 'C#', 'E': 'D', 'F': 'E', 'G': 'F#', 'A': 'G#', 'B': 'A#'}
        idx = NOTE_NAMES.index(flat_map[letter])
    else:
        idx = NOTE_NAMES.index(letter + acc)
    midi = (octv + 1) * 12 + idx
    return A4 * (2 ** ((midi - 69) / 12))

def movavg(x, k):
    if k <= 1:
        return x
    k = int(k)
    c = np.convolve(x, np.ones(k, np.float32), 'same') / k
    return c.astype(np.float32)

def adsr(n, a, d, s, r, sr=SR):
    """ADSR envelope of length n (samples)."""
    a = int(a * sr); d = int(d * sr); r = int(r * sr); s = max(0.0, s)
    n = int(n)
    if n == 0:
        return np.zeros(0, np.float32)
    env = np.zeros(n, np.float32)
    ai = min(a, n); di = min(d, n - ai)
    env[:ai] = np.linspace(0, 1, max(1, ai))
    env[ai:ai+di] = np.linspace(1, s, max(1, di))
    sr_len = n - ai - di
    if sr_len > 0:
        env[ai+di:ai+di+sr_len] = s
    ri = min(r, n)
    if ri > 0:
        env[-ri:] *= np.linspace(1, 0, ri)
    return env

def note_sig(freq, dur, wave='tri', vib=0.0, vib_rate=5.0, bright=0.5):
    """Synthesize a single sustained note with vibrato + ADSR."""
    n = int(dur * SR)
    if n <= 0:
        return np.zeros(0, np.float32)
    t = np.arange(n, dtype=np.float32) / SR
    v = 1.0 + vib * np.sin(2 * np.pi * vib_rate * t)
    ph = 2 * np.pi * freq * v * t
    if wave == 'sine':
        s = np.sin(ph)
    elif wave == 'saw':
        s = 2 * (ph / (2 * np.pi) % 1) - 1
        s = movavg(s, 24)  # lowpass the saw
    elif wave == 'square':
        s = np.sign(np.sin(ph))
    else:  # triangle
        s = 2 * np.abs(2 * (ph / (2 * np.pi) % 1) - 1) - 1
        s = movavg(s, 8)
    # brightness: blend in a harmonic
    s = (1 - bright) * s + bright * (0.5 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph))
    s = s * adsr(n, 0.02, 0.15, 0.7, 0.25)
    return s.astype(np.float32)

def arp_note(freq, dur, wave='tri'):
    """Pluck-style arpeggio note."""
    n = int(dur * SR)
    if n <= 0:
        return np.zeros(0, np.float32)
    t = np.arange(n, dtype=np.float32) / SR
    ph = 2 * np.pi * freq * t
    s = np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)
    s = s * adsr(n, 0.005, 0.18, 0.0, 0.2)
    return s.astype(np.float32)

def pad_chord(freqs, dur, bright=0.3):
    """Sustained pad: sum of detuned sine/tri tones, slow swell."""
    n = int(dur * SR)
    if n <= 0:
        return np.zeros(0, np.float32)
    t = np.arange(n, dtype=np.float32) / SR
    out = np.zeros(n, np.float32)
    for f in freqs:
        det = 1.0 + 0.003 * np.sin(2 * np.pi * 0.18 * t)
        out += 0.6 * np.sin(2 * np.pi * f * det * t) + 0.2 * np.sin(2 * np.pi * f * 2 * t)
    # slow swell + release
    swell = np.minimum(1, t / 1.5) * np.minimum(1, (dur - t) / 1.5)
    out = out * np.clip(swell, 0, 1) ** 1.2
    # lowpass-ish
    out = movavg(out, 64)
    return out.astype(np.float32) * 0.12

# ---------------------------------------------------------------------------
# Per-section musical design: (name, scale, chords, melody, bass_pattern,
#   arp_pattern, tempo_bpm, brightness, wave_lead, density)
# Chords are lists of MIDI note-names; melody/bass are sequences of
#   (note_or_None, dur_beats) played at the section tempo.
# ---------------------------------------------------------------------------
SECTION_SCORE = {
    # H — the refusal: a clean, melodic NEW intro (replaces the old intro whose
    # octave-1 sine bass produced the boomy rumble at the start). Pad and melody
    # sit in clear upper registers; bass is in the clear octave-2 range with no
    # overlap against the pad, so there is no low-end buildup or resonance.
    'H': dict(
        name='The Refusal', key='A minor', bpm=66, wave='tri', bright=0.5, density=0.5,
        chords=[['A3','C4','E4'], ['G3','B3','D4'], ['F3','A3','C4'], ['E3','G#3','B3']],
        melody=[('A4',2),('C5',2),('E5',2),('A5',2),('G5',2),('E5',2),('C5',2),('A4',4)],
        bass=[('A1',4),('G1',4),('F1',4),('E1',4),('A1',4),('G1',4),('F1',4),('E1',4)],
        arp=[('A3',0.5),('C4',0.5),('E4',0.5),('A3',0.5)],
    ),
    # I — the mission: purposeful, building hope. D minor.
    'I': dict(
        name='A Mission, Not a Throne', key='D minor', bpm=72, wave='tri', bright=0.45, density=0.55,
        chords=[['D2','F3','A3','D4'], ['B1','D3','F3','B3'],
                ['G1','B3','D4','G4'], ['C1','E3','G3','C4']],
        melody=[('A3',2),('C4',2),('D4',2),('F4',2),('E4',2),('D4',2),('C4',2),('A3',2)],
        bass=[('D1',4),('B1',4),('G1',4),('C1',4)],
        arp=[('D3',0.5),('A3',0.5),('F4',0.5),('A4',0.5),('D4',0.5),('F4',0.5)],
    ),
    # II — the temptation: uneasy, conflicted, building tension. G minor.
    'II': dict(
        name='The Temptation', key='G minor', bpm=66, wave='tri', bright=0.4, density=0.6,
        chords=[['G2','B2','D3','G3'], ['E1','G2','B2','E3'],
                ['C2','E3','G3','C4'], ['F2','A3','C4','F4']],
        melody=[('D4',2),('Eb4',2),('D4',2),('B3',2),('D4',2),('F4',2),('G4',2),('F4',2)],
        bass=[('G1',4),('E1',4),('C1',4),('F1',4)],
        arp=[('G2',0.5),('D3',0.5),('B3',0.5),('D4',0.5),('G3',0.5),('D4',0.5)],
    ),
    # III — Saruman's argument: dark, persuasive, weighty. C minor.
    'III': dict(
        name="Saruman's Argument", key='C minor', bpm=60, wave='saw', bright=0.5, density=0.55,
        chords=[['C2','E3','G3','C4'], ['Ab2','C3','Eb3','Ab3'],
                ['Eb2','G3','Bb3','Eb4'], ['Bb2','D3','F3','Bb3']],
        melody=[('G3',3),(None,1),('Eb4',3),(None,1),('G3',3),(None,1),('C4',3),(None,1)],
        bass=[('C1',4),('Ab1',4),('Eb1',4),('Bb1',4)],
        arp=[('C3',0.5),('G3',0.5),('Eb4',0.5),('G4',0.5),('C4',0.5),('G3',0.5)],
    ),
    # IV — the bridge: climactic, dramatic, tragic. A minor building.
    'IV': dict(
        name='The Bridge', key='A minor', bpm=80, wave='saw', bright=0.55, density=0.7,
        chords=[['A2','C4','E4','A4'], ['F2','A3','C4','F4'],
                ['G2','B3','D4','G4'], ['E2','G#3','B3','E4']],
        melody=[('A4',2),('C5',2),('B4',2),('A4',2),('E4',2),('G4',2),('A4',2),('A4',2)],
        bass=[('A1',2),('A1',2),('F1',4),('G1',4),('E1',4),('A1',2)],
        arp=[('A2',0.5),('E3',0.5),('A3',0.5),('C4',0.5),('E4',0.5),('A4',0.5)],
    ),
    # V — the White & return: triumphant, renewed, bright. D major.
    'V': dict(
        name='The White Rider', key='D major', bpm=76, wave='tri', bright=0.6, density=0.6,
        chords=[['D2','F#3','A3','D4'], ['G2','B2','D3','G3'],
                ['A2','C#3','E3','A3'], ['D2','F#3','A3','D4']],
        melody=[('D4',2),('F#4',2),('A4',2),('D5',2),('C#5',2),('A4',2),('D4',2),('D4',2)],
        bass=[('D1',4),('G1',4),('A1',4),('D1',4)],
        arp=[('D3',0.5),('A3',0.5),('F#4',0.5),('A4',0.5),('D4',0.5),('F#4',0.5)],
    ),
    # VI — responsibility: mature, weighty, determined. G major.
    'VI': dict(
        name='Responsibility', key='G major', bpm=68, wave='tri', bright=0.5, density=0.5,
        chords=[['G2','B3','D4','G4'], ['C2','E3','G3','C4'],
                ['D2','F#3','A3','D4'], ['G2','B3','D4','G4']],
        melody=[('B3',2),('D4',2),('G4',2),('D4',2),('B3',2),('D4',2),('G4',2),('B4',2)],
        bass=[('G1',4),('C1',4),('D1',4),('G1',4)],
        arp=[('G2',0.5),('D3',0.5),('B3',0.5),('D4',0.5),('G3',0.5),('D4',0.5)],
    ),
    # VII — the road: reflective, warm, resolved. A major.
    'VII': dict(
        name='The Road', key='A major', bpm=70, wave='tri', bright=0.6, density=0.45,
        chords=[['A2','C#3','E3','A3'], ['D2','F#3','A3','D4'],
                ['E2','G#3','B3','E4'], ['A2','C#3','E3','A3']],
        melody=[('E4',4),(None,2),('C#4',4),(None,2),('A4',4),(None,2),('E4',4),(None,2)],
        bass=[('A1',4),('D1',4),('E1',4),('A1',4)],
        arp=[('A2',1),('E3',1),('C#4',1),('A3',1),('E4',1),('A4',1)],
    ),
}

ORDER = ['H', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII']

def section_bounds():
    return [(sid, SECS[sid]['start'], SECS[sid]['end']) for sid in ORDER]


def synth_section(design, a, b, stereo=True):
    """Synthesize one section's score into a (n,2) float32 buffer."""
    dur = b - a
    n = int(dur * SR)
    if n <= 0:
        return np.zeros((0, 2), np.float32)
    out = np.zeros((n, 2), np.float32)
    bpm = design['bpm']
    beat = 60.0 / bpm
    chords = design['chords']
    melody = design['melody']
    bass = design['bass']
    arp = design['arp']
    wave = design['wave']
    bright = design['bright']
    density = design['density']

    # total beats in section
    total_beats = dur / beat
    # chord changes every len(chords) bars? use one chord per bar, looping
    bars = max(1, int(total_beats / 4))
    bar_dur = dur / bars

    # ---- PAD: sustained chord, one chord per bar, crossfaded ----
    for bi in range(bars):
        ch = chords[bi % len(chords)]
        freqs = [ntf(x) for x in ch]
        c0 = bi * bar_dur
        c1 = min(dur, c0 + bar_dur)
        seg = pad_chord(freqs, c1 - c0)
        i0 = int(c0 * SR); i1 = int(c1 * SR)
        seg = seg[:i1 - i0] if len(seg) >= i1 - i0 else np.pad(seg, (0, i1 - i0 - len(seg)))
        # crossfade edges
        if bi > 0:
            xf = int(0.3 * SR); seg[:xf] *= np.linspace(0, 1, xf)
        if bi < bars - 1:
            xf = int(0.3 * SR); seg[-xf:] *= np.linspace(1, 0, xf)
        out[i0:i1, 0] += seg * 0.9
        out[i0:i1, 1] += seg * 0.9

    # ---- MELODY: lead line, with vibrato ----
    meln = 0
    t_me = 0.0
    for note, db in melody:
        d = db * beat
        if note is not None and d > 0:
            f = ntf(note)
            sig = note_sig(f, d, wave=wave, vib=0.004, vib_rate=5.0, bright=bright)
            i0 = int(t_me * SR); i1 = int((t_me + d) * SR)
            seg = sig[:i1 - i0] if len(sig) >= i1 - i0 else np.pad(sig, (0, i1 - i0 - len(sig)))
            # stereo: center with slight spread
            out[i0:i1, 0] += seg * 0.5
            out[i0:i1, 1] += seg * 0.5
        t_me += d
        meln += 1
        if t_me >= dur:
            break

    # ---- BASS: root note per chord, one octave up from the muddy octave-1
    # register (40-60 Hz pure sine dominated the intro with a boomy rumble).
    # Octave-2 (82-124 Hz) is the clear, audible bass register. ----
    t_ba = 0.0
    for note, db in bass:
        d = db * beat
        if note is not None and d > 0:
            f = ntf(note) * 2
            sig = note_sig(f, d, wave='sine', vib=0.0, vib_rate=5.0, bright=0.1)
            i0 = int(t_ba * SR); i1 = int((t_ba + d) * SR)
            seg = sig[:i1 - i0] if len(sig) >= i1 - i0 else np.pad(sig, (0, i1 - i0 - len(sig)))
            out[i0:i1, 0] += seg * 0.6
            out[i0:i1, 1] += seg * 0.6
        t_ba += d
        if t_ba >= dur:
            break

    # ---- ARPEGGIO / TEXTURE: pluck pattern, density-gated ----
    if density > 0:
        t_ar = 0.0
        while t_ar < dur:
            for note, db in arp:
                d = db * beat
                if note is not None and d > 0 and (t_ar + d) <= dur:
                    f = ntf(note)
                    sig = arp_note(f, d, wave=wave)
                    i0 = int(t_ar * SR); i1 = int((t_ar + d) * SR)
                    seg = sig[:i1 - i0] if len(sig) >= i1 - i0 else np.pad(sig, (0, i1 - i0 - len(sig)))
                    out[i0:i1, 0] += seg * 0.18 * density
                    out[i0:i1, 1] += seg * 0.14 * density
                t_ar += d
            # tiny gap
            t_ar += 0.05

    # ---- light percussion: soft kick on each bar downbeat (cinematic pulse) ----
    if density > 0.5:
        for bi in range(bars):
            t0 = bi * bar_dur
            m = int(0.3 * SR)
            i0 = int(t0 * SR)
            if i0 + m > n:
                break
            tt = np.arange(m) / SR
            kick = np.sin(2 * np.pi * 70 * tt) * np.exp(-tt / 0.12) * 0.15
            out[i0:i0+m, 0] += kick
            out[i0:i0+m, 1] += kick

    return np.clip(out, -1, 1)


def synth_bed(N):
    """Build the full stereo (N,2) score, with crossfades at section boundaries."""
    rng = np.random.default_rng(20261106)
    bed = np.zeros((N, 2), np.float32)
    bounds = section_bounds()
    for (sid, a, b) in bounds:
        design = SECTION_SCORE[sid]
        i0 = int(a * SR); i1 = min(N, int(b * SR))
        if i1 <= i0:
            continue
        seg = synth_section(design, a, b)
        seg = seg[:i1 - i0]
        if len(seg) < i1 - i0:
            seg = np.pad(seg, ((0, i1 - i0 - len(seg)), (0, 0)))
        # crossfade into the bed (1.2s at section start, 1.2s at end)
        xf = int(1.2 * SR)
        if i0 > 0:
            seg[:xf] *= np.linspace(0, 1, min(xf, seg.shape[0]))[:, None]
        if i1 < N:
            seg[-xf:] *= np.linspace(1, 0, min(xf, seg.shape[0]))[:, None]
        bed[i0:i1] += seg

    # subtle room air (very low level, not noise-dominant)
    air = rng.standard_normal(N).astype(np.float32)
    air = movavg(air, 9601)
    bed[:, 0] += air * 0.004
    bed[:, 1] += air * 0.004

    # overall fade in/out
    bed[:int(2.5 * SR)] *= np.linspace(0, 1, int(2.5 * SR))[:, None]
    bed[-int(5.0 * SR):] *= np.linspace(1, 0, int(5.0 * SR))[:, None]
    return np.clip(bed, -1, 1)


def lufs(x):
    p = subprocess.run([FF, '-v', 'info', '-f', 'f32le', '-ac', str(x.shape[1]), '-ar', str(SR), '-i', '-',
                        '-af', 'loudnorm=I=-23:TP=-1:LRA=11:print_format=json', '-f', 'null', '-'],
                       input=x.tobytes(), capture_output=True)
    err = p.stderr.decode('utf-8', 'replace')
    js = json.loads(err[err.rindex('{'):err.rindex('}') + 1])
    return float(js['input_i'])


def envelope(v, attack=0.03, release=0.45):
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


def decode_stereo(path):
    r = subprocess.run([FF, '-v', 'error', '-i', path, '-ac', '2', '-ar', str(SR),
                        '-f', 'f32le', '-'], capture_output=True)
    a = np.frombuffer(r.stdout, np.float32)
    return a.reshape(-1, 2).copy()


def main():
    out_wav = pathlib.Path('/tmp/lotr002_music_bed_v3.wav')
    out_mix = pathlib.Path('/tmp/lotr002_v3_mix.wav')

    print('synthesizing v3 score...')
    bed = synth_bed(int(round(DUR * SR)))
    print(f'  bed shape {bed.shape}, lufs {lufs(bed):.1f}')

    N = bed.shape[0]
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR),
                    '-i', '-', '-c:a', 'pcm_s16le', str(out_wav)], input=bed.tobytes(), check=True)

    # HIGH-PASS the bed at 40 Hz (4-pole) to remove sub-bass rumble and the
    # low air-noise floor — the source of the "weird sound" in v3.
    bed_hp = pathlib.Path('/tmp/lotr002_bed_hp.wav')
    subprocess.run([FF, '-y', '-v', 'error', '-i', str(out_wav),
                    '-af', 'highpass=f=40,highpass=f=40', '-ar', str(SR),
                    '-c:a', 'pcm_s16le', str(bed_hp)], check=True)
    bed = decode_stereo(str(bed_hp))
    if len(bed) < N:
        bed = np.pad(bed, ((0, N - len(bed)), (0, 0)))
    elif len(bed) > N:
        bed = bed[:N]

    print('mixing VO + ducked score (high-passed bed, gentle 5 dB duck)...')
    vo = decode_vo('/tmp/lotr002_vo_master.mp3')
    vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]
    vo_peak = np.abs(vo).max() + 1e-9
    vo = vo / vo_peak * 0.85
    bed_peak = np.abs(bed).max() + 1e-9
    bed = bed / bed_peak * 0.5

    env = envelope(vo, attack=0.03, release=0.8)
    duck = 10 ** (-env * 5 / 20)
    bed_ducked = bed * duck[:, None]

    mix = vo[:, None] + bed_ducked
    mix = np.clip(mix, -1, 1)

    raw = pathlib.Path('/tmp/lotr002_v3_raw.wav')
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR),
                    '-i', '-', '-c:a', 'pcm_s16le', str(raw)], input=mix.tobytes(), check=True)
    p = subprocess.run([FF, '-v', 'info', '-i', str(raw),
                        '-af', 'loudnorm=I=-14:TP=-1:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True)
    js = json.loads(p.stderr[p.stderr.rindex('{'):p.stderr.rindex('}') + 1])
    af = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:"
          f"measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true,"
          f"alimiter=limit=0.95:level=false")
    subprocess.run([FF, '-y', '-v', 'error', '-i', str(raw), '-af', af, '-ar', str(SR),
                    '-c:a', 'pcm_s16le', str(out_mix)], check=True)
    print(f'  mix loudnorm: in {js["input_i"]} LUFS -> -14 LUFS, wrote {out_mix}')

    # ---- EDL with named, scene-matched cues ----
    bounds = section_bounds()
    cues = []
    for k, (sid, a, b) in enumerate(bounds):
        d = SECTION_SCORE[sid]
        cues.append(dict(
            cue=f'M{k+1}', name=d['name'], track=f"SCORE_{sid}",
            start=round(a, 2), end=round(b, 2), offset=0.0,
            fade_in=1.2, fade_out=1.2, gain_db=0, hp=60,
            key=d['key'], bpm=d['bpm'], density=d['density']))
    edl = dict(
        episode='LOTR002',
        timeline=f'v3 cinematic score, voice-20 VO, programme {DUR} s',
        bed_lufs=-23.0,
        notes='Original synthesized orchestral-style score (numpy). One distinct, scene-matched cue per section (key/chord progression/melody/bass/arp). No licensed tracks; fully copyright-clean. Bed high-passed at 40 Hz (4-pole) to remove sub-bass rumble; side-chain ducked 5 dB under VO with smooth release; limited + loudnorm -14 LUFS / -1 dBTP.',
        cues=cues,
        sfx=[dict(type='room_air', start=0.0, end=DUR, level_db=-48, note='subtle room tone under the score'),
             dict(type='kick', start=SECS['IV']['start'], end=SECS['IV']['start'] + 1.0, level_db=-22,
                  note='dramatic downbeat at the bridge section')],
        silences=[])
    edl_path = ROOT / '21_music/LOTR002/LOTR002_MUSIC_EDL.json'
    edl_path.parent.mkdir(parents=True, exist_ok=True)
    edl_path.write_text(json.dumps(edl, indent=1))
    print(f'EDL written: {edl_path}')
    print(f'bed wav: {out_wav} ({out_wav.stat().st_size} bytes)')
    print(f'mix wav: {out_mix} ({out_mix.stat().st_size} bytes)')


if __name__ == '__main__':
    main()
