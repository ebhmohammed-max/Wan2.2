#!/usr/bin/env python3
"""Render one beat segment for AU-001 'The Fleet That Fed Rome' intro hook.
Usage: render_beat.py <beat_index_1based> <out.mp4>

Each beat is rendered for chunk_dur + GAP so the Ken Burns motion continues
through the audio gap (no freeze -> SCENEWRIGHT L5). Text fades out at chunk_dur.
Transitions are baked in as ffmpeg fade filters.
Atlas Understory palette: canopy black-green base, brass accent, parchment text.

All text is live drawtext (SCENEWRIGHT L2). Plates are text-free.
"""
import subprocess, sys, os, json
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
BUILD = os.path.dirname(os.path.abspath(__file__))
PLAN_PATH = os.path.join(BUILD, 'plan.json')
PLATES = os.path.join(BUILD, '..', 'plates')
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_N = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FPS = 30
W, H = 1920, 1080
GAP = 0.6

with open(PLAN_PATH) as f:
    PLAN = json.load(f)
BEATS = PLAN["beats"]
BOUNDARIES = PLAN["boundaries"]

# Atlas Understory palette
CANOPY = "0x0B1410"      # canopy black-green (base)
MOSS = "0x1E3A2F"        # understory moss
PARCHMENT = "0xF0E8D8"   # parchment (primary text on dark)
BRASS = "0xC9A227"       # brass (accent)
FOG = "0xA9B5AE"         # fog (secondary text)
EMBER = "0xD96C3F"       # ember (single emphasis)


def boundary_fades(idx):
    """Return (fadein, fadeout) for beat idx (1-based)."""
    fadein = fadeout = False
    if idx in BOUNDARIES:
        t = BOUNDARIES[idx]
        if t in ("dipblack", "fadethrough"):
            fadeout = True
    if idx - 1 in BOUNDARIES:
        t = BOUNDARIES[idx - 1]
        if t in ("fadein", "fadethrough"):
            fadein = True
    return fadein, fadeout


def esc(t):
    return t.replace("'", "\\'").replace(":", "\\:").replace("%", "\\%")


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
    """Build drawtext chain. Text fades out at chunk_dur (spoken end)."""
    a_title = f"if(lt(t,0.45),t/0.45,1)*if(gt(t,{chunk_dur-0.7}),({chunk_dur-0.7}-t)/0.7,1)"
    a_sub = f"if(lt(t,1.0),0,if(lt(t,1.6),(t-1.0)/0.6,1))*if(gt(t,{chunk_dur-0.7}),({chunk_dur-0.7}-t)/0.7,1)"
    parts = []
    if reveal == "title_slam":
        parts.append(
            f"drawtext=fontfile={FONT_B}:text='{esc(title)}':fontcolor={PARCHMENT}:"
            f"fontsize=130:x=(w-text_w)/2:y=430:alpha='{a_title}':"
            f"shadowcolor=black@0.8:shadowx=3:shadowy=3,"
            f"drawtext=fontfile={FONT_N}:text='{esc(sub)}':fontcolor={BRASS}:"
            f"fontsize=44:x=(w-text_w)/2:y=560:alpha='{a_sub}'"
        )
    elif reveal == "word_reveal":
        parts.append(
            f"drawtext=fontfile={FONT_B}:text='{esc(title)}':fontcolor={PARCHMENT}:"
            f"fontsize=96:x=(w-text_w)/2:y=430:alpha='{a_title}':"
            f"shadowcolor=black@0.8:shadowx=2:shadowy=2,"
            f"drawtext=fontfile={FONT_N}:text='{esc(sub)}':fontcolor={FOG}:"
            f"fontsize=40:x=(w-text_w)/2:y=560:alpha='{a_sub}'"
        )
    elif reveal == "lowerthird":
        a_bar = f"if(lt(t,0.5),0,if(lt(t,0.9),1,if(gt(t,{chunk_dur-0.7}),0,1)))"
        parts.append(
            f"drawbox=x=0:y=820:w=iw:h=120:color=black@0.5:t=fill:enable='{a_bar}',"
            f"drawtext=fontfile={FONT_B}:text='{esc(title)}':fontcolor={PARCHMENT}:"
            f"fontsize=70:x=(w-text_w)/2:y=850:alpha='{a_title}',"
            f"drawtext=fontfile={FONT_N}:text='{esc(sub)}':fontcolor={FOG}:"
            f"fontsize=34:x=(w-text_w)/2:y=928:alpha='{a_sub}'"
        )
    elif reveal == "fadeup":
        parts.append(
            f"drawtext=fontfile={FONT_B}:text='{esc(title)}':fontcolor={PARCHMENT}:"
            f"fontsize=88:x=(w-text_w)/2:y=430:alpha='{a_title}':"
            f"shadowcolor=black@0.8:shadowx=2:shadowy=2,"
            f"drawtext=fontfile={FONT_N}:text='{esc(sub)}':fontcolor={FOG}:"
            f"fontsize=40:x=(w-text_w)/2:y=560:alpha='{a_sub}'"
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
    # Atlas Understory grade: gentle S-curve, lifted blacks toward green, warm highlights
    filters.append("eq=contrast=1.05:saturation=0.90:brightness=-0.015")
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
