#!/usr/bin/env python3
"""Prepend the SFX-only intro to the rendered master and produce the final publish file.

  intro.mp4  - 5s poster+hook, SFX-only audio (got004_intro.py)
  body.mp4  - VO+music master from render_v2.py (self-contained, starts at 0)

Output: /tmp/GOT004_MASTER_1080p.mp4 = intro + body, concatenated with stream copy
(both are H.264 High / yuv420p / 1920x1080 / 24fps / AAC LC 48k stereo, so the
concat demuxer joins them cleanly: SFX for 0-5s, then VO+music from 5s onward).

  python tools/got004_finalize.py /tmp/intro.mp4 /tmp/GOT004_body.mp4 /tmp/GOT004_MASTER_1080p.mp4
"""
import pathlib, subprocess, sys
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()


def main():
    intro, body, out = sys.argv[1], sys.argv[2], sys.argv[3]
    lst = pathlib.Path('/tmp/got004_finalize_list.txt')
    lst.write_text(f"file '{intro}'\nfile '{body}'\n")
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'concat', '-safe', '0',
                    '-i', str(lst), '-c', 'copy', '-movflags', '+faststart', out], check=True)
    print('wrote', out)


if __name__ == '__main__':
    main()
