#!/usr/bin/env python3
"""Render one beat segment: Ken Burns + kinetic typography + grain/vignette + baked transition.
Usage: render_beat.py <beat_index_1based> <out.mp4>

Each beat is rendered for chunk_dur + GAP so the Ken Burns motion continues
through the audio gap (no freeze -> SCENEWRIGHT L5). Text fades out at chunk_dur.
Transitions are baked in as ffmpeg fade filters:
  dipblack   : tail fades to black (boundary)
  fadein     : head fades from black (boundary)
  xfade      : soft dissolve through (handled as fadethrough)
  fadethrough: dissolve through black
  hardcut    : no fade
All text is live drawtext (SCENEWRIGHT L2). Plates are text-free.
Dune palette: amber/brass title text, warm sandstone grade.
"""
import subprocess, sys, os, json
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
PLATES = "/home/user/Wan2.2/projects/dune_archives/22_edit/DUN003_hook/plates"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_N = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FPS = 30
W, H = 1920, 1080
GAP = 0.6

with open("/home/user/Wan2.2/projects/dune_archives/22_edit/DUN003_hook/out/plan.json") as f:
    PLAN = json.load(f)
BEATS = PLAN["beats"]

# transition type per boundary (beat i -> beat i+1), i=1..6
BOUNDARIES = {
    1: "dipblack", 2: "fadethrough", 3: "hardcut", 4: "fadethrough",
    5: "dipblack", 6: "fadethrough",
}

def boundary_fades(idx):
    """Return (fadein, fadeout) for beat idx (1-based)."""
    fadein = fadeout = False
    # fadeout from this beat's outgoing boundary
    if idx in BOUNDARIES:
        t = BOUNDARIES[idx]
        if t in ("dipblack", "fadethrough"):
            fadeout = True
    # fadein from this beat's incoming boundary (boundary idx-1)
    if idx - 1 in BOUNDARIES:
        t = BOUNDARIES[idx - 1]
        if t in ("fadein", "fadethrough"):
            fadein = True
    return fadein, fadeout

def esc(t):
    # U+2019 right single quote replaces ASCII apostrophe so it never breaks
    # ffmpeg single-quote parsing (ffmpeg does NOT honor \' inside '...').
    return t.replace("'", "’").replace(":", "\:").replace("%", "\%")

def kb_filter(move, frames):
    z_end, z_start = 1.16, 1.02
    if move == "zoomin":
        z = f"{z_start}+{(z_end-z_start)/frames:.5f}*on"
        x, y = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif move == "zoomin_l":
        z = f"{z_start}+{(z_end-z_start)/frames:.5f}*on"
        x, y = "iw-(iw/zoom)-(iw/zoom/8)", "ih/2-(ih/zoom/2)"
    elif move == "zoomin_r":
        z = f"{z_start}+{(z_end-z_start)/frames:.5f}*on"
        x, y = "(iw/zoom/8)", "ih/2-(ih/zoom/2)"
    elif move == "zoomout":
        z = f"{z_end}-{(z_end-z_start)/frames:.5f}*on"
        x, y = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif move == "pan_l":
        z = "1.12"
        x = f"(iw-(iw/zoom))+(0-(iw-(iw/zoom)))*on/{frames}"
        y = "ih/2-(ih/zoom/2)"
    elif move == "pan_r":
        z = "1.12"
        x = f"0+(iw-(iw/zoom))*on/{frames}"
        y = "ih/2-(ih/zoom/2)"
    else:
        z = "1.1"
        x, y = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    return (f"scale=4000:-1,zoompan=z='{z}':x='{x}':y='{y}':d=1:"
            f"s={W}x{H}:fps={FPS}")

def text_filter(reveal, title, sub, chunk_dur):
    """Build drawtext chain. Text fades out at chunk_dur (spoken end).
    Dune palette: amber/brass title text (#E8C98A), warm cream sub (#D9C9A8)."""
    a_title = f"if(lt(t,0.45),t/0.45,1)*if(gt(t,{chunk_dur-0.7}),({chunk_dur-0.7}-t)/0.7,1)"
    a_sub = f"if(lt(t,1.0),0,if(lt(t,1.6),(t-1.0)/0.6,1))*if(gt(t,{chunk_dur-0.7}),({chunk_dur-0.7}-t)/0.7,1)"
    parts = []
    if reveal == "title_slam":
        parts.append(
            f"drawtext=fontfile={FONT_B}:text='{esc(title)}':fontcolor=0xE8C98A:"
            f"fontsize=140:x=(w-text_w)/2:y=430:alpha='{a_title}':"
            f"shadowcolor=black@0.8:shadowx=3:shadowy=3,"
            f"drawtext=fontfile={FONT_N}:text='{esc(sub)}':fontcolor=0xD9C9A8:"
            f"fontsize=44:x=(w-text_w)/2:y=560:alpha='{a_sub}'"
        )
    elif reveal == "word_reveal":
        parts.append(
            f"drawtext=fontfile={FONT_B}:text='{esc(title)}':fontcolor=0xE8C98A:"
            f"fontsize=92:x=(w-text_w)/2:y=430:alpha='{a_title}':"
            f"shadowcolor=black@0.8:shadowx=2:shadowy=2,"
            f"drawtext=fontfile={FONT_N}:text='{esc(sub)}':fontcolor=0xD9C9A8:"
            f"fontsize=38:x=(w-text_w)/2:y=560:alpha='{a_sub}'"
        )
    elif reveal == "lowerthird":
        a_bar = f"if(lt(t,0.5),0,if(lt(t,0.9),1,if(gt(t,{chunk_dur-0.7}),0,1)))"
        parts.append(
            f"drawbox=x=0:y=820:w=iw:h=120:color=black@0.55:t=fill:enable='{a_bar}',"
            f"drawtext=fontfile={FONT_B}:text='{esc(title)}':fontcolor=0xE8C98A:"
            f"fontsize=70:x=(w-text_w)/2:y=850:alpha='{a_title}',"
            f"drawtext=fontfile={FONT_N}:text='{esc(sub)}':fontcolor=0xD9C9A8:"
            f"fontsize=32:x=(w-text_w)/2:y=928:alpha='{a_sub}'"
        )
    elif reveal == "fadeup":
        parts.append(
            f"drawtext=fontfile={FONT_B}:text='{esc(title)}':fontcolor=0xE8C98A:"
            f"fontsize=84:x=(w-text_w)/2:y=430:alpha='{a_title}':"
            f"shadowcolor=black@0.8:shadowx=2:shadowy=2,"
            f"drawtext=fontfile={FONT_N}:text='{esc(sub)}':fontcolor=0xD9C9A8:"
            f"fontsize=38:x=(w-text_w)/2:y=560:alpha='{a_sub}'"
        )
    return ",".join(parts)

def render(beat, out):
    chunk_dur = beat["dur"]
    total_dur = chunk_dur + GAP
    frames = max(1, round(total_dur * FPS))
    img = os.path.join(PLATES, beat["plate"])
    kb = kb_filter(beat["kb"], frames)
    txt = text_filter(beat["reveal"], beat["title"], beat["sub"], chunk_dur)
    fadein, fadeout = boundary_fades(beat["i"])
    filters = [kb, txt]
    if fadein:
        filters.append(f"fade=t=in:st=0:d=0.6:c=black")
    if fadeout:
        filters.append(f"fade=t=out:st={chunk_dur:.3f}:d=0.6:c=black")
    filters.append("noise=alls=5:allf=t+u")
    filters.append("vignette=PI/5")
    # Dune warm grade: richer contrast, slight amber warmth via colorbalance
    filters.append("eq=contrast=1.05:saturation=1.05:brightness=-0.02")
    filters.append("colorbalance=rs=0.06:gs=-0.02:bs=-0.05")
    filt = ",".join(filters)
    cmd = [FF, "-y", "-hide_banner", "-loglevel", "error",
           "-loop", "1", "-framerate", str(FPS), "-t", f"{total_dur:.3f}",
           "-i", img, "-vf", filt,
           "-c:v", "libx264", "-preset", "medium", "-crf", "19",
           "-pix_fmt", "yuv420p", "-r", str(FPS), out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("STDERR:", r.stderr[-800:])
        raise SystemExit(1)
    print(f"beat {beat['i']:>2} -> {out}  ({total_dur:.2f}s incl {GAP}s gap, "
          f"fi={fadein} fo={fadeout})")

if __name__ == "__main__":
    idx = int(sys.argv[1])
    out = sys.argv[2]
    render(BEATS[idx - 1], out)
