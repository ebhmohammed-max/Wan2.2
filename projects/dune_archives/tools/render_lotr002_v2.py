#!/usr/bin/env python3
"""LOTR002 v2 cinematic renderer (cv2-free).

Re-renders each shot from its source PNG using motion_engine (PIL+numpy, no cv2)
with the v2 finish() pipeline: graphics composite + burned captions + global fade.
Motion policy = 'feat' (Ken Burns only on each section's establishing shot; HOLD
elsewhere) per the v2 cinematic approach and the standing "establishing Ken Burns
only" constraint. Encodes each shot as a segment, concats, then muxes VO + music.

Usage:
  python render_lotr002_v2.py --audio mix.wav --out master.mp4
"""
import os, sys, json, math, pathlib, subprocess
os.environ['EP'] = 'LOTR002'
sys.path.insert(0, '/home/user/Wan2.2/projects/dune_archives/tools')
import numpy as np
import motion_engine as me
import gfx_v2 as G
import captions_v2 as CAP
from concurrent.futures import ProcessPoolExecutor

ROOT = pathlib.Path('/home/user/Wan2.2/projects/dune_archives')
TL = json.load(open(ROOT / '22_edit/LOTR002/LOTR002_v3_timeline.json'))
# map timeline shot index -> source image path (same order as shots.json)
SHOTS_JSON = json.load(open('/tmp/lotr002_shots.json'))
IMAGES = [s['image'] for s in SHOTS_JSON]
assert len(IMAGES) == len(TL['shots']), f'image count {len(IMAGES)} != shots {len(TL["shots"])}'

W, H, FPS = me.OUT_W, me.OUT_H, me.FPS
K = H / 1080
FF = me.FFMPEG

_S = {}
_plate_cache = {}


def init_worker(crf, workdir):
    _S.update(crf=crf, wd=pathlib.Path(workdir))
    # feat motion: Ken Burns only on each section's establishing (first) shot
    feat, seen = set(), set()
    for i, sh in enumerate(TL['shots']):
        if sh['sid'] not in seen:
            seen.add(sh['sid'])
            feat.add(i)
    _S['feat'] = feat
    _S['events'] = [dict(e) for e in TL['graphics']]
    _S['cap'] = CAP.Captions(TL, W, H)
    _S['dur'] = TL['duration']


def finish(frame, tg):
    """v2 finish: gfx composite + captions + global fade in/out."""
    L, kinds = [], set()
    for ev in _S['events']:
        if ev['t0'] <= tg < ev['t1']:
            L += G.layers(ev, tg - ev['t0'], K, W, H)
            kinds.add(ev['kind'])
    if L:
        frame = G.composite(np.ascontiguousarray(frame), L)
    cap = _S.get('cap')
    if cap:
        frame = cap.apply(np.ascontiguousarray(frame), tg, kinds)
    dur = _S['dur']
    f = min(1.0, tg / 0.5, (dur - tg) / 1.0)
    if f < 1:
        frame = (frame.astype(np.float32) * max(0.0, f)).astype(np.uint8)
    return frame


def get_plate(image):
    if image not in _plate_cache:
        _plate_cache[image] = me.load_plate(image)
    return _plate_cache[image]


def render_seg(i):
    shot = TL['shots'][i]
    image = IMAGES[i]
    out = _S['wd'] / f'seg_{i:03d}.mp4'
    if out.exists() and out.stat().st_size > 1000:
        return str(out)
    try:
        plate = get_plate(image)
        ph, pw = plate.size
        dur = shot['dur']
        n = max(1, int(round(dur * FPS)))
        t0 = shot['t0']
        move = i in _S['feat']
        rec = shot['recipe'] if move else 'HOLD'
        focus = shot.get('focus', [0.5, 0.5])
        cmd = [FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
               '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
               '-vf', 'format=yuv420p,noise=c0s=3:c0f=t',
               '-c:v', 'libx264', '-preset', 'veryfast', '-tune', 'grain',
               '-x264-params', 'vbv-maxrate=16000:vbv-bufsize=24000',
               '-crf', str(_S['crf']), '-pix_fmt', 'yuv420p',
               '-an', '-movflags', '+faststart', str(out) + '.tmp.mp4']
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for j in range(n):
            t = j / max(1, n - 1)
            tg = t0 + t * dur
            s, cx, cy = me.camera(rec, t, pw, ph, focus)
            fr = np.asarray(me.warp(plate, s, cx, cy), np.uint8)
            fr = me.grade(fr.astype(np.float32))  # vignette + grain
            fr = finish(fr, tg)
            p.stdin.write(fr.tobytes())
        p.stdin.close()
        if p.wait():
            raise RuntimeError(f'encode failed shot {i}')
        os.replace(str(out) + '.tmp.mp4', out)
        return str(out)
    except Exception as e:
        return f'ERR:{i}:{e}'


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--audio')
    ap.add_argument('--out')
    ap.add_argument('--jobs', type=int, default=2)
    ap.add_argument('--crf', type=int, default=19)
    ap.add_argument('--workdir', default='/tmp/lotr002_v2_segs')
    ap.add_argument('--range')
    a = ap.parse_args()
    pathlib.Path(a.workdir).mkdir(parents=True, exist_ok=True)
    idx = list(range(len(TL['shots'])))
    if a.range:
        t_lo, t_hi = map(float, a.range.split('-'))
        idx = [i for i in idx if TL['shots'][i]['t1'] > t_lo and TL['shots'][i]['t0'] < t_hi]
    with ProcessPoolExecutor(a.jobs, initializer=init_worker,
                             initargs=(a.crf, a.workdir)) as ex:
        segs = list(ex.map(render_seg, idx, chunksize=1))
    errs = [s for s in segs if s.startswith('ERR')]
    if errs:
        print('ERRORS:', errs[:10])
        sys.exit(1)
    lst = pathlib.Path(a.workdir) / 'concat.txt'
    lst.write_text(''.join(f"file '{s}'\n" for s in segs))
    vid = pathlib.Path(a.workdir) / 'video.mp4'
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'concat', '-safe', '0',
                    '-i', str(lst), '-c', 'copy', str(vid)], check=True)
    print(f'VIDEO_OK {vid} segments {len(segs)}')
    if a.audio and a.out:
        cmd = [FF, '-y', '-v', 'error', '-i', str(vid), '-i', a.audio,
               '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy',
               '-c:a', 'aac', '-b:a', '192k', '-shortest',
               '-movflags', '+faststart', a.out]
        subprocess.run(cmd, check=True)
        print(f'MUX_OK {a.out}')


if __name__ == '__main__':
    main()
