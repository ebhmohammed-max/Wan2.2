#!/usr/bin/env python3
"""Build DUN003 'The Emperor's Trap' intro-hook audio timeline.
- Normalize the 7 VO chunks to one format.
- Concatenate with a small inter-chunk gap -> narration.wav
- Underlay the Desert Dread hook SFX bed (full on the cold open, low after).
- Emit timeline.json with each chunk's start/end (the narration anchors).
"""
import subprocess, json, os
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = "/home/user/Wan2.2"
VO_DIR = f"{ROOT}/projects/dune_archives/22_edit/DUN003_hook/hook_voiceover"
HOOK = f"{ROOT}/projects/dune_archives/22_edit/DUN003_hook/hook_audio/hook_A_desert_dread.mp3"
OUT = f"{ROOT}/projects/dune_archives/22_edit/DUN003_hook/out"
os.makedirs(OUT, exist_ok=True)

def run(args):
    r = subprocess.run([FF, "-y", "-hide_banner", "-loglevel", "error"] + args,
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"ffmpeg failed: {r.stderr}")
    return r.stdout

def dur(path):
    out = subprocess.run([FF, "-i", path, "-hide_banner"], capture_output=True, text=True).stderr
    for line in out.splitlines():
        if "Duration:" in line:
            t = line.split("Duration:")[1].split(",")[0].strip()
            h, m, s = t.split(":")
            return float(h)*3600 + float(m)*60 + float(s)
    return None

# 1) normalize each VO chunk -> 44.1k mono wav
norm = []
for i in range(1, 8):
    src = f"{VO_DIR}/hook_{i:02d}.mp3"
    dst = f"{OUT}/vo_{i:02d}.wav"
    run(["-i", src, "-ar", "44100", "-ac", "1", dst])
    norm.append(dst)

# 2) 0.6s silence for gaps
gap = f"{OUT}/gap.wav"
run(["-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", "0.6", gap])

# 3) concat with gaps -> narration.wav ; record starts
listfile = f"{OUT}/concat.txt"
ordered = []
starts = []
t = 0.0
GAP = 0.6
for idx, w in enumerate(norm):
    ordered.append(f"file '{w}'")
    starts.append(t)
    d = dur(w)
    t += d
    if idx < len(norm) - 1:
        ordered.append(f"file '{gap}'")
        t += GAP
with open(listfile, "w") as f:
    f.write("\n".join(ordered))
nar = f"{OUT}/narration.wav"
run(["-f", "concat", "-safe", "0", "-i", listfile, "-c", "copy", nar])
nar_dur = dur(nar)

# compute ends
ends = [starts[i] + dur(norm[i]) for i in range(len(norm))]

# 4) hook bed: loop to full length, volume envelope (loud cold open 0-14s, low after)
hookbed = f"{OUT}/hookbed.wav"
run(["-stream_loop", "-1", "-i", HOOK, "-t", f"{nar_dur}",
     "-ar", "44100", "-ac", "1",
     "-af", "volume='if(lt(t,12),0.42,if(lt(t,14),0.42*(14-t)/2,0.10))'",
     hookbed])

# 5) mix narration + hook bed, loudness-normalize to -3 dBFS peak
mix = f"{OUT}/mix.wav"
run(["-i", nar, "-i", hookbed,
     "-filter_complex", "[0:a]volume=1.0[nar];[1:a]volume=0.9[bed];[nar][bed]amix=inputs=2:duration=first:dropout_transition=0[out];[out]loudnorm=I=-14:TP=-3:LRA=11[o]",
     "-map", "[o]", mix])

timeline = {
    "total_duration": nar_dur,
    "gap_s": GAP,
    "chunks": [
        {"i": i+1, "file": norm[i], "start": round(starts[i], 3), "end": round(ends[i], 3)}
        for i in range(len(norm))
    ],
    "hook_bed": hookbed,
    "narration": nar,
    "mix": mix,
}
with open(f"{OUT}/timeline.json", "w") as f:
    json.dump(timeline, f, indent=2)
print(json.dumps(timeline, indent=2))
print("NARRATION_DUR", nar_dur, "MIX", dur(mix))
