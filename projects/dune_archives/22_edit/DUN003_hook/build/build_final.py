#!/usr/bin/env python3
"""Concat the 7 DUN003 beat segments and mux with the mixed audio.
- Beats are already x264 -> concat with stream copy (no re-encode, fast).
- Mux video copy + AAC audio only (full re-encode on mux times out).
"""
import subprocess, os, json
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = "/home/user/Wan2.2"
OUT = f"{ROOT}/projects/dune_archives/22_edit/DUN003_hook/out"
DELIV = f"{ROOT}/projects/dune_archives/22_edit/DUN003_hook/deliverables"
os.makedirs(DELIV, exist_ok=True)

def run(args):
    r = subprocess.run([FF, "-y", "-hide_banner", "-loglevel", "error"] + args,
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"ffmpeg failed: {r.stderr}")
    return r.stdout

# 1) concat the 7 beats (video copy)
concat = f"{OUT}/concat_beats.txt"
with open(concat, "w") as f:
    for i in range(1, 8):
        f.write(f"file '{OUT}/beat_{i}.mp4'\n")
vonly = f"{OUT}/video_only.mp4"
run(["-f", "concat", "-safe", "0", "-i", concat, "-c", "copy", vonly])

# 2) mux video copy + AAC audio from mix.wav
final = f"{DELIV}/DUN003_The_Emperors_Trap_Intro_Hook_v1.mp4"
run(["-i", vonly, "-i", f"{OUT}/mix.wav",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
     "-movflags", "+faststart", final])

# report
size = os.path.getsize(final)
def dur(path):
    out = subprocess.run([FF, "-i", path, "-hide_banner"], capture_output=True, text=True).stderr
    for line in out.splitlines():
        if "Duration:" in line:
            t = line.split("Duration:")[1].split(",")[0].strip()
            h, m, s = t.split(":")
            return float(h)*3600 + float(m)*60 + float(s)
    return None
print("FINAL", final)
print("DURATION", dur(final), "s")
print("SIZE", size, "bytes", f"({size/1e6:.1f} MB)")
