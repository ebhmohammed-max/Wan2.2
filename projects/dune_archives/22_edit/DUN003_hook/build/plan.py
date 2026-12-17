#!/usr/bin/env python3
"""DUN003 'The Emperor's Trap' intro hook — visual plan.
7 narration chunks -> 7 visual beats, each a Beat Rehook (Script Bible).
Each beat: a still plate, a Ken-Burns camera move, kinetic typography,
a distinct reveal type + transition, so no layout/reveal repeats >2x.
Plates are text-free AI atmospheric plates; ALL text is live code (SCENEWRIGHT L2).
"""
import json

with open("/home/user/Wan2.2/projects/dune_archives/22_edit/DUN003_hook/out/timeline.json") as f:
    TL = json.load(f)

# chunk -> (plate, title_text, sub_text, kb_move, reveal, transition_out)
# reveal types vary; kb moves vary; transitions vary (Template Ledger rule).
PLAN = [
    # 1 CONTEXT: title slam, establish subject
    {"plate": "throne_room.jpg", "title": "THE EMPEROR'S TRAP",
     "sub": "Paul Atreides. Twelve years. Sixty one billion dead.",
     "kb": "zoomin",     "reveal": "title_slam",  "tr": "dipblack"},
    # 2 LEAN: prescience is the trap
    {"plate": "prescience.jpg", "title": "THE GIFT IS THE TRAP",
     "sub": "He sees every path. The one he cannot change.",
     "kb": "zoomin_l",   "reveal": "word_reveal", "tr": "xfade"},
    # 3 STAKES FLASH: conspiracy
    {"plate": "conspirators.jpg", "title": "THEY WANT HIM",
     "sub": "A conspiracy closing in from every side.",
     "kb": "zoomout",    "reveal": "lowerthird", "tr": "wipe_l"},
    # 4 STAKES: the powers
    {"plate": "powers.jpg",   "title": "EVERY POWER WANTS THE SAME",
     "sub": "The plan. The spice. The corpse. The throne.",
     "kb": "pan_l",       "reveal": "fadeup",    "tr": "xfade"},
    # 5 FIRST REHOOK: the gift
    {"plate": "hayt.jpg",   "title": "THEY SEND HIM HAYT",
     "sub": "A remade Duncan. Built to end him.",
     "kb": "zoomin_r",    "reveal": "word_reveal", "tr": "dipblack"},
    # 6 THE MACHINE
    {"plate": "trap.jpg",   "title": "THE TRAP IS PATIENT",
     "sub": "It wears the face of a friend.",
     "kb": "pan_r",       "reveal": "fadeup",    "tr": "wipe_r"},
    # 7 HANDOFF cliffhanger + next-video pull
    {"plate": "desert.jpg", "title": "THE SEER BECOMES THE HUNTED",
     "sub": "The full story. Next.",
     "kb": "zoomin",      "reveal": "title_slam", "tr": "dipblack"},
]

def build():
    beats = []
    for i, p in enumerate(PLAN):
        c = TL["chunks"][i]
        beats.append({
            "i": i + 1,
            "start": c["start"],
            "end": c["end"],
            "dur": round(c["end"] - c["start"], 3),
            **p,
        })
    return beats

if __name__ == "__main__":
    b = build()
    total = 0
    for x in b:
        total += x["dur"]
        print(f"{x['i']:>2} {x['start']:7.2f}-{x['end']:7.2f} dur={x['dur']:5.2f} "
              f"plate={x['plate']:16s} kb={x['kb']:9s} reveal={x['reveal']:12s} tr={x['tr']}")
    print(f"TOTAL {total:.2f}s  (chunks cover {TL['total_duration']:.2f}s)")
    with open("/home/user/Wan2.2/projects/dune_archives/22_edit/DUN003_hook/out/plan.json", "w") as f:
        json.dump({"beats": b, "total_duration": TL["total_duration"]}, f, indent=2)
