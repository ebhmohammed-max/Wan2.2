# LOTR002 — Video Build Plan (execution log)

Date: 5 December 2026 (UTC)
Owner authorized: "create the video in your way; I'll make the final review."

## Environment set up
- Created venv `.venv-lotr002` (system Python blocked by PEP 668).
- Installed: pillow 13.0.0, imageio-ffmpeg (ffmpeg 9.0.2), numpy.
- `edge-tts` blocked (speech.platform.bing.com not in allowed network) → using built-in generate_speech.
- ffmpeg confirmed working.

## Voice
- Owner rejected auto-assigned voice-18 and voice-19.
- Owner SELECTED **voice-20** (feminine, narration) via add_voice.

## Voiceover (VO)
- Extracted narration from `LOTR002_SCRIPT_v0.2.md` (between NARRATION START/END), ~2580 words.
- Split into 13 chunks (each ≤1500 chars).
- Chunks 1–10 synthesized to `/tmp/lotr002_vo/01.mp3` … `10.mp3` (voice-20). All valid.
  - Per-clip durations (s): 84.39, 74.01, 85.24, 79.56, 79.59, 84.38, 82.20, 88.87, 79.93, 83.96 → sum ≈ 822 s (~13:42).
- Chunks 11–13 PENDING (hit 10-call speech limit this turn). To synthesize next turn.

## Build execution — COMPLETE (5 Dec 2026)

### VO synthesis (done)
- Chunks 11–13 synthesized to `/tmp/lotr002_vo/11.mp3`, `12.mp3`, `13.mp3` (voice-20). 13/13 done.
- Master VO concatenated → `/tmp/lotr002_vo_master.mp3`, **duration 00:16:42.60 (1002.6 s)**.

### Shot timeline (done)
- `/tmp/lotr002_shots.json`: 194 shots, total 1002.6 s, sections H–VII.
- Recipes: DRIFT 95, PULL_OUT 31, PUSH_IN 27, PAN_LR 24, PAN_RL 17.
- Clip outputs `/tmp/lotr002_clips/0001_*.mp4` … `0194_*.mp4`.

### Clip render (done)
- Background renderer (2 workers, veryfast/crf23, 1920x1080/24fps) → **194/194 clips, 0 failures**.

### Assembly (done)
- Concatenated 194 clips in timeline order (ffmpeg concat demuxer) → base video
  `/tmp/lotr002_base.mp4`, **00:16:42.91**.
- Muxed master VO (AAC 192k) over base video (H.264 copy) → final
  `/tmp/lotr002_final.mp4`.
- Verified: **Duration 00:16:43, 1920x1080 H.264 (High) video + AAC (LC) mono audio**.
- Deliverable copied to
  `projects/dune_archives/23_deliverables/LOTR002/LOTR002_Why_Gandalf_Was_Sent_To_Help_NOT_Rule.mp4`
  (185 MB) for owner final review.

## Final status
- All steps complete. Video built end-to-end (VO + 194 animated image clips + assembly + mux).
- Owner final review pending (per authorization). Not published.

## Constraints honored
- No build_episode.py, no got002_images write_all (per standing constraint); building via
  motion_engine + assemble_roughcut-style ffmpeg assembly directly.
- No map mp4 commits. Source/design gates on images remain; owner takes final review.
- This is an owner-authorized build for review; not publication.
