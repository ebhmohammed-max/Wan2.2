#!/usr/bin/env python3
"""Build the AU-001 'The Fleet That Fed Rome' intro hook audio timeline.

Layout:
  - 16s hook audio bed (option A — Grave / Winter Sea) plays under the cold open
  - 7 VO chunks with 0.6s gaps
  - Mix: hookbed ducked under VO, loudnorm to I=-14/TP=-3/LRA=11

Outputs: narration.wav, hookbed.wav, mix.wav, timeline.json
"""
import pathlib, subprocess, json, re
import numpy as np
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = pathlib.Path(__file__).resolve().parents[2]  # 22_edit/
EP = ROOT / 'AU-001_The_Fleet_That_Fed_Rome'
BUILD = EP / 'build'
VO_DIR = EP / 'hook_voiceover'
HOOK_DIR = EP / 'hook_audio'
SR = 48000
GAP = 0.6  # seconds between VO chunks


def wav_duration(path):
    r = subprocess.run([FF, '-i', str(path)], capture_output=True, text=True)
    m = re.search(r'Duration: (\d+):(\d+):(\d+\.\d+)', r.stderr)
    if m:
        h, mi, s = m.groups()
        return int(h) * 3600 + int(mi) * 60 + float(s)
    raise ValueError(f'No duration for {path}')


def load_wav(path):
    """Load a wav as float32 mono/stereo array."""
    r = subprocess.run([FF, '-v', 'error', '-i', str(path),
                        '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                       capture_output=True)
    arr = np.frombuffer(r.stdout, dtype=np.float32)
    if arr.ndim == 1:
        arr = np.stack([arr, arr], 1)
    return arr.reshape(-1, 2)


def main():
    hook = load_wav(HOOK_DIR / 'hook_A_grave_winter_sea.mp3')
    hook_dur = wav_duration(HOOK_DIR / 'hook_A_grave_winter_sea.mp3')
    print(f'hook bed: {hook_dur:.2f}s, shape {hook.shape}')

    # Build narration timeline
    vo_files = sorted(VO_DIR.glob('vo_*.wav'))
    timeline = []
    t = 0.0
    narration = np.zeros((0, 2), np.float32)
    # Hook audio plays first (16s), then VO starts after hook ends
    # Actually: hook audio bed plays under the cold open VO.
    # Layout: VO chunk 1 starts at t=0, hook bed plays from 0 to 16s underneath.
    # After hook ends, hookbed fades. VO continues.

    # We'll make narration = concatenated VO with gaps, starting at t=0.
    # hookbed plays from t=0 for hook_dur, ducked.
    total_vo_dur = 0.0
    for i, vf in enumerate(vo_files):
        dur = wav_duration(vf)
        start = t
        end = t + dur
        timeline.append({
            'chunk': i + 1,
            'file': vf.name,
            'start': round(start, 3),
            'end': round(end, 3),
            'duration': round(dur, 3),
        })
        # Add this chunk to narration
        chunk = load_wav(vf)
        if narration.shape[0] == 0:
            narration = np.zeros((int(end * SR), 2), np.float32)
        else:
            # extend if needed
            needed = int(end * SR)
            if needed > narration.shape[0]:
                narration = np.pad(narration, ((0, needed - narration.shape[0]), (0, 0)))
        ci = int(start * SR)
        ci_end = min(narration.shape[0], int(end * SR))
        narration[ci:ci_end] += chunk[:ci_end - ci]
        t = end + GAP
        total_vo_dur = end

    # Trim trailing gap
    narration = narration[:int(total_vo_dur * SR)]
    print(f'narration total: {total_vo_dur:.2f}s, shape {narration.shape}')

    # Build hookbed: hook audio plays from t=0 to hook_dur, then fades out over 1s
    total_len = narration.shape[0]
    hookbed = np.zeros((total_len, 2), np.float32)
    h_len = min(hook.shape[0], total_len)
    hookbed[:h_len] = hook[:h_len] * 0.35  # ducked under VO
    # fade out hookbed at end of hook
    fade_start = int((hook_dur - 1.0) * SR)
    if fade_start < h_len:
        fade_len = h_len - fade_start
        hookbed[fade_start:h_len] *= np.linspace(1, 0, fade_len)[:, None]

    # Write narration.wav and hookbed.wav
    def write_wav(arr, path):
        subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR),
                        '-i', '-', '-c:a', 'pcm_s16le', str(path)],
                       input=arr.astype(np.float32).tobytes(), check=True)
        print('wrote', path, round(arr.shape[0] / SR, 2), 's')

    write_wav(narration, BUILD / 'narration.wav')
    write_wav(hookbed, BUILD / 'hookbed.wav')

    # Mix: narration + hookbed, then loudnorm
    mix = narration + hookbed
    mix = np.clip(mix, -1, 1)
    # loudnorm via ffmpeg filter
    tmp_mix = BUILD / 'tmp_mix.wav'
    write_wav(mix, tmp_mix)
    final_mix = BUILD / 'mix.wav'
    subprocess.run([FF, '-y', '-v', 'error', '-i', str(tmp_mix),
                    '-af', 'loudnorm=I=-14:TP=-3:LRA=11',
                    '-ar', str(SR), '-ac', '2', '-c:a', 'pcm_s16le', str(final_mix)],
                   check=True)
    tmp_mix.unlink()
    print('wrote', final_mix, round(wav_duration(final_mix), 2), 's')

    # Save timeline
    tl = {
        'hook_audio': {'file': 'hook_A_grave_winter_sea.mp3', 'duration': round(hook_dur, 3), 'start': 0.0},
        'total_duration': round(total_vo_dur, 3),
        'chunks': timeline,
    }
    (BUILD / 'timeline.json').write_text(json.dumps(tl, indent=2))
    print('wrote timeline.json')
    print(json.dumps(tl, indent=2))


if __name__ == '__main__':
    main()
