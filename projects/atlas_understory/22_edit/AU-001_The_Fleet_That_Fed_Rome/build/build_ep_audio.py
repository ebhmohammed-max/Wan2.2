#!/usr/bin/env python3
"""Build the AU-001 'The Fleet That Fed Rome' FULL EPISODE audio timeline.

Layout:
  - Sustained atmospheric bed (the Grave/Winter Sea hook bed, tiled with
    crossfades to cover the full runtime), ducked under VO.
  - 40 VO segments with 0.6s gaps.
  - Mix: bed ducked under VO, loudnorm to I=-14/TP=-3/LRA=11.

Outputs: ep_narration.wav, ep_bed.wav, ep_mix.wav, ep_timeline.json
The timeline.json 'durations' map is read by ep_plan.py to set beat durations.
"""
import pathlib, subprocess, json, re
import numpy as np
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = pathlib.Path(__file__).resolve().parents[2]  # 22_edit/
EP = ROOT / 'AU-001_The_Fleet_That_Fed_Rome'
BUILD = EP / 'build'
VO_DIR = EP / 'ep_voiceover'
HOOK_DIR = EP / 'hook_audio'
SR = 48000
GAP = 0.6  # seconds between VO chunks
DUCK = 0.32  # bed level under VO


def wav_duration(path):
    r = subprocess.run([FF, '-i', str(path)], capture_output=True, text=True)
    m = re.search(r'Duration: (\d+):(\d+):(\d+\.\d+)', r.stderr)
    if m:
        h, mi, s = m.groups()
        return int(h) * 3600 + int(mi) * 60 + float(s)
    raise ValueError(f'No duration for {path}')


def load_wav(path):
    r = subprocess.run([FF, '-v', 'error', '-i', str(path),
                        '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                       capture_output=True)
    arr = np.frombuffer(r.stdout, dtype=np.float32)
    if arr.ndim == 1:
        arr = np.stack([arr, arr], 1)
    return arr.reshape(-1, 2)


def write_wav(arr, path):
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR),
                    '-i', '-', '-c:a', 'pcm_s16le', str(path)],
                   input=arr.astype(np.float32).tobytes(), check=True)


def tile_bed(bed, total_samples, crossfade_s=2.0):
    """Tile the hook bed with crossfades to reach total_samples."""
    cf = int(crossfade_s * SR)
    out = np.zeros((total_samples, 2), np.float32)
    pos = 0
    i = 0
    while pos < total_samples:
        seg = bed
        end = min(pos + len(seg), total_samples)
        take = end - pos
        if i == 0:
            out[pos:end] = seg[:take]
        else:
            # crossfade from previous tail
            out[pos:end] = seg[:take]
            overlap_start = pos
            overlap_end = min(pos + cf, end)
            if overlap_end > overlap_start:
                prev_tail = out[overlap_start:overlap_end]
                cur_head = seg[:overlap_end - overlap_start]
                w = np.linspace(0, 1, overlap_end - overlap_start)[:, None]
                out[overlap_start:overlap_end] = prev_tail * (1 - w) + cur_head * w
        pos = end
        i += 1
        if pos >= total_samples:
            break
    return out


def main():
    # --- load the hook bed as the seed for the sustained bed ---
    hook_path = HOOK_DIR / 'hook_A_grave_winter_sea.mp3'
    hook = load_wav(hook_path)
    hook_dur = wav_duration(hook_path)
    print(f'hook bed seed: {hook_dur:.2f}s, shape {hook.shape}')

    # --- build narration timeline from all VO clips ---
    vo_files = sorted(VO_DIR.glob('vo_*.wav'))
    print(f'{len(vo_files)} VO clips')
    timeline = []
    t = 0.0
    total_vo_dur = 0.0
    for i, vf in enumerate(vo_files):
        dur = wav_duration(vf)
        start = t
        end = t + dur
        seg_id = vf.stem  # e.g. vo_c01_b01
        timeline.append({
            'chunk': i + 1, 'seg': seg_id, 'file': vf.name,
            'start': round(start, 3), 'end': round(end, 3),
            'duration': round(dur, 3),
        })
        t = end + GAP
        total_vo_dur = end

    total_len = int(total_vo_dur * SR)
    narration = np.zeros((total_len, 2), np.float32)
    for tl in timeline:
        chunk = load_wav(VO_DIR / tl['file'])
        ci = int(tl['start'] * SR)
        ci_end = min(total_len, int(tl['end'] * SR))
        narration[ci:ci_end] += chunk[:ci_end - ci]
    print(f'narration total: {total_vo_dur:.2f}s, shape {narration.shape}')

    # --- build sustained bed tiled to full length, ducked ---
    bed = tile_bed(hook, total_len)
    # gentle overall fade in/out at the very ends
    fade_in = int(1.5 * SR)
    bed[:fade_in] *= np.linspace(0, 1, fade_in)[:, None]
    fade_out = int(3.0 * SR)
    bed[-fade_out:] *= np.linspace(1, 0, fade_out)[:, None]
    bed = bed * DUCK
    # extra duck under VO: reduce bed further where VO is present
    duck_mask = np.zeros(total_len, dtype=np.float32)
    for tl in timeline:
        ci = int(tl['start'] * SR)
        ci_end = min(total_len, int(tl['end'] * SR))
        duck_mask[ci:ci_end] = 1.0
    # smooth the duck mask
    kernel = np.ones(int(0.3 * SR), dtype=np.float32) / int(0.3 * SR)
    duck_mask = np.convolve(duck_mask, kernel, mode='same')
    duck_mask = np.clip(duck_mask, 0, 1)
    bed = bed * (1 - 0.55 * duck_mask[:, None])  # further duck under speech

    write_wav(narration, BUILD / 'ep_narration.wav')
    write_wav(bed, BUILD / 'ep_bed.wav')
    print('wrote ep_narration.wav, ep_bed.wav')

    # --- mix + loudnorm ---
    mix = narration + bed
    mix = np.clip(mix, -1, 1)
    tmp = BUILD / 'tmp_ep_mix.wav'
    write_wav(mix, tmp)
    final = BUILD / 'ep_mix.wav'
    subprocess.run([FF, '-y', '-v', 'error', '-i', str(tmp),
                    '-af', 'loudnorm=I=-14:TP=-3:LRA=11',
                    '-ar', str(SR), '-ac', '2', '-c:a', 'pcm_s16le', str(final)],
                   check=True)
    tmp.unlink()
    print('wrote', final, round(wav_duration(final), 2), 's')

    # --- save timeline with durations map (for ep_plan.py) ---
    durations = {tl['seg']: tl['duration'] for tl in timeline}
    tl_out = {
        'bed': {'file': 'hook_A_grave_winter_sea.mp3', 'duration': round(hook_dur, 3),
                'tiled_to': round(total_vo_dur, 3)},
        'total_duration': round(total_vo_dur, 3),
        'durations': durations,
        'chunks': timeline,
    }
    (BUILD / 'ep_timeline.json').write_text(json.dumps(tl_out, indent=2))
    print('wrote ep_timeline.json')
    print(f'segments: {len(timeline)}, total: {total_vo_dur:.2f}s')


if __name__ == '__main__':
    main()
