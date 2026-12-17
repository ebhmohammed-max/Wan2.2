#!/usr/bin/env python3
"""Build the visual plan for AU-001 'The Fleet That Fed Rome' intro hook.

7 beats, one per VO chunk. Each beat: distinct plate, Ken Burns move,
kinetic typography reveal, and a baked transition at the boundary.
Atlas Understory style: canopy black-green base, brass accent, parchment text.

Plates (text-free, generated):
  plate_01_winter_sea.jpg     - cold open: winter sea, grain ships in storm
  plate_02_granary_vault.jpg  - 15 days of bread in the vault
  plate_03_rome_aerial.jpg    - a city of a million, zero farms
  plate_04_storm_ships.jpg    - the sea road, break the road and the city starves
  plate_05_voyage_math.jpg    - 5 ships every navigable day
  plate_06_harbor_dock.jpg    - merchants carried the risk, state carried the fear
  plate_07_line_broken.jpg    - when the line broke, the city broke with it
"""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
PLATES = os.path.join(ROOT, '..', 'plates')

# Each beat: i (1-based), plate, kb (Ken Burns move), reveal (typography style),
# title (on-screen text), sub (secondary text), dur (VO chunk duration from timeline)
BEATS = [
    {
        "i": 1, "plate": "plate_01_winter_sea.jpg", "kb": "zoomin",
        "reveal": "title_slam",
        "title": "THE FLEET THAT FED ROME",
        "sub": "A.D. 51  \u00b7  FIFTEEN DAYS OF GRAIN",
        "dur": 16.56,
    },
    {
        "i": 2, "plate": "plate_02_granary_vault.jpg", "kb": "zoomin_l",
        "reveal": "word_reveal",
        "title": "FIFTEEN DAYS",
        "sub": "OF BREAD IN THE VAULT",
        "dur": 11.16,
    },
    {
        "i": 3, "plate": "plate_03_rome_aerial.jpg", "kb": "zoomout",
        "reveal": "fadeup",
        "title": "A MILLION PEOPLE",
        "sub": "ZERO FARMS  \u00b7  EVERY LOAF BY SEA",
        "dur": 12.96,
    },
    {
        "i": 4, "plate": "plate_04_storm_ships.jpg", "kb": "pan_r",
        "reveal": "lowerthird",
        "title": "THE SEA ROAD",
        "sub": "BREAK IT AND THE CITY STARVES",
        "dur": 8.92,
    },
    {
        "i": 5, "plate": "plate_05_voyage_math.jpg", "kb": "zoomin",
        "reveal": "word_reveal",
        "title": "FIVE SHIPS",
        "sub": "EVERY SINGLE NAVIGABLE DAY",
        "dur": 12.72,
    },
    {
        "i": 6, "plate": "plate_06_harbor_dock.jpg", "kb": "zoomin_r",
        "reveal": "fadeup",
        "title": "MERCHANTS CARRIED THE RISK",
        "sub": "THE STATE CARRIED THE FEAR",
        "dur": 11.08,
    },
    {
        "i": 7, "plate": "plate_07_line_broken.jpg", "kb": "zoomout",
        "reveal": "title_slam",
        "title": "WHEN THE LINE BROKE",
        "sub": "THE CITY BROKE WITH IT",
        "dur": 8.68,
    },
]

# Transition type per boundary (beat i -> beat i+1), i=1..6
BOUNDARIES = {
    1: "dipblack",   # cold open -> master novelty: dip to black
    2: "fadein",     # novelty -> promise: fade in from black
    3: "hardcut",    # promise -> stakes: hard cut (snap)
    4: "fadethrough", # stakes -> rehook: dissolve through black
    5: "dipblack",   # rehook -> machine: dip to black
    6: "fadein",     # machine -> hook forward: fade in
}

PLAN = {
    "episode": "AU-001 The Fleet That Fed Rome",
    "series": "Atlas Understory",
    "style": "canopy black-green / brass / parchment",
    "plates_dir": PLATES,
    "beats": BEATS,
    "boundaries": BOUNDARIES,
}

out = os.path.join(ROOT, 'plan.json')
with open(out, 'w') as f:
    json.dump(PLAN, f, indent=2)
print(f"wrote {out}")
print(f"{len(BEATS)} beats, {len(BOUNDARIES)} boundaries")
for b in BEATS:
    print(f"  beat {b['i']}: {b['plate']}  [{b['kb']}] {b['reveal']}  dur={b['dur']}s")
