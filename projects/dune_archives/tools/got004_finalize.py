#!/usr/bin/env python3
"""Join 16s hook and body, with a quiet air-swish spanning the scene boundary.

Hook fades through black over its final 10 frames; the original body's 0.5s
fade-up completes that visual transition. One soft filtered air swell links both
sides. Narration timing/pitch and the complete body picture edit are preserved.
Video is stream-copied; audio is remixed at unity gain and encoded once to AAC.

  python tools/got004_finalize.py intro.mp4 body.mp4 master.mp4
"""
import pathlib
import subprocess
import sys
import tempfile

import imageio_ffmpeg
import numpy as np

FF = imageio_ffmpeg.get_ffmpeg_exe()
SR = 48000
BRIDGE_START = 15.5
BRIDGE_DUR = 0.9


def bridge_audio():
    """Quiet band-limited air, peaks below -34dBFS; zero at both endpoints."""
    rng = np.random.default_rng(24)
    n = int(SR * BRIDGE_DUR)
    noise = rng.normal(size=(n, 2))
    spectrum = np.fft.rfft(noise, axis=0)
    hz = np.fft.rfftfreq(n, 1 / SR)
    band = np.exp(-.5 * ((hz - 1100) / 650) ** 2)
    band[hz < 250] = 0
    air = np.fft.irfft(spectrum * band[:, None], n=n, axis=0)
    air /= max(float(np.abs(air).max()), 1e-9)
    # Peak near the cut, gone before the body's first narrated sentence.
    air *= (np.sin(np.linspace(0, np.pi, n)) ** 2)[:, None] * .018
    air[[0, -1]] = 0
    return air.astype(np.float32)


def main():
    intro, body, out = map(pathlib.Path, sys.argv[1:4])
    with tempfile.TemporaryDirectory(prefix='got004_join_') as work:
        work = pathlib.Path(work)
        listing = work / 'concat.txt'
        # Resolve paths before writing the demuxer list (relative to the list).
        paths = [str(p.resolve()).replace("'", "'\\''") for p in (intro, body)]
        listing.write_text(''.join(f"file '{p}'\n" for p in paths))
        cue = work / 'bridge.f32'
        cue.write_bytes(bridge_audio().tobytes())
        filters = (f'[1:a]adelay={int(BRIDGE_START * 1000)}:all=1[air];'
                   '[0:a][air]amix=inputs=2:duration=first:normalize=0[audio]')
        subprocess.run([FF, '-y', '-v', 'error', '-f', 'concat', '-safe', '0',
                        '-i', str(listing), '-f', 'f32le', '-ar', str(SR), '-ac', '2',
                        '-i', str(cue), '-filter_complex', filters,
                        '-map', '0:v', '-map', '[audio]', '-c:v', 'copy',
                        '-c:a', 'aac', '-b:a', '320k', '-ar', str(SR), '-ac', '2',
                        '-movflags', '+faststart', str(out)], check=True)
    print(f'wrote {out}: fade-through-black + quiet air bridge at 15.50–16.40s')


if __name__ == '__main__':
    main()
