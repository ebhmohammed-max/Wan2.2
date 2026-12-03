> Archived assets: the user subsequently requested removal of all foreground
> mockups from the hook. These assets remain saved but are NOT loaded or rendered
> by `got004_intro.py`. The hook now uses only its 16 original backgrounds.

# GOT004 hook: living creatures, not Walkers

AI-generated creature plates are separate from the original 16 full-screen hook
backgrounds. Source plates use chroma green; `tools/got004_creatures.py` produces
trimmed RGBA assets with green spill suppression. Sources and cutouts are retained.

- `direwolf_source.png` → `direwolf.png`: giant grey wolf, amber eyes.
- `mammoth_source.png` → `mammoth.png`: shaggy woolly mammoth; no rider.
- `giant_source.png` → `giant.png`: living adult giant in fur/hide clothing.

No undead, Walkers, glowing eyes, desk props, frames, or photo mockups are used.
The former `hook_images/mockup_desk.jpg` asset is unused.

`tools/got004_intro.py` overlays these assets on backgrounds 04, 05 (direwolf),
06, 09 (mammoth), 11, 14 (giant). Each background still occupies precisely one
second. Other images stay full-screen without creatures. Motion is restrained
image-based 2.5D torso breathing/sway, not generated video or articulated walking.
Creature feet stay anchored; no sliding cutout moves. The original-speed stereo
narration and final fade-through-black/audio bridge are retained.
