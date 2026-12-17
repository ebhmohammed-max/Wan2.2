#!/usr/bin/env python3
"""GOT004 'The Others' intro hook — visual plan.
10 narration chunks -> 10 visual beats, each a Beat Rehook (Script Bible).
Each beat: a still plate, a Ken-Burns camera move, kinetic typography,
a distinct reveal type + transition, so no layout/reveal repeats >2x in 3 min.
Plates are text-free AI atmospheric plates; ALL text is live code (SCENEWRIGHT L2).
"""
import json

with open("/tmp/got004_hook/timeline.json") as f:
    TL = json.load(f)

# chunk -> (plate, title_text, sub_text, kb_move, reveal, transition_out)
# reveal types vary; kb moves vary; transitions vary (Template Ledger rule).
PLAN = [
    # 1 CONTEXT: title slam, establish subject
    {"plate": "north_vista.jpg",  "title": "THE OTHERS",
     "sub": "Beyond the Wall, in the dark of the far north",
     "kb": "zoomin",   "reveal": "title_slam",  "tr": "dipblack"},
    # 2 LEAN: cold deepens
    {"plate": "frozen_wastes.jpg", "title": "THE COLD",
     "sub": "It creeps south while the world sleeps",
     "kb": "zoomin_l", "reveal": "word_reveal", "tr": "xfade"},
    # 3 SNAPBACK: evidence
    {"plate": "the_wall.jpg",    "title": "BUT THE ICE",
     "sub": "Was never just ice",
     "kb": "zoomout",  "reveal": "lowerthird", "tr": "wipe_l"},
    # 4 STAKES
    {"plate": "cold_dawn.jpg",   "title": "WHAT COMES",
     "sub": "Crosses snow that no living foot has crossed",
     "kb": "pan_l",    "reveal": "fadeup",    "tr": "xfade"},
    # 5 STAKES escalation
    {"plate": "night_sky.jpg",   "title": "NO FIRE",
     "sub": "No blade, no wall holds it back",
     "kb": "zoomin",   "reveal": "word_reveal", "tr": "dipblack"},
    # 6 PROMISE: character / investigator
    {"plate": "dark_mist.jpg",   "title": "WE FOLLOW",
     "sub": "The track of the cold, back to where it began",
     "kb": "zoomin_r", "reveal": "fadeup",    "tr": "xfade"},
    # 7 CHAPTER handoff
    {"plate": "ice_detail.jpg",  "title": "THE TRACK",
     "sub": "A trail the living were never meant to see",
     "kb": "pan_r",    "reveal": "lowerthird", "tr": "wipe_r"},
    # 8 escalation / reversal hint
    {"plate": "frozen_wastes.jpg", "title": "THEN THE SNOW",
     "sub": "Stopped falling. And the silence began",
     "kb": "zoomout",  "reveal": "word_reveal", "tr": "dipblack"},
    # 9 lowest point / countdown
    {"plate": "the_wall.jpg",    "title": "THE WALL WILL STAND",
     "sub": "Only if we learn why it was ever built",
     "kb": "pan_l",    "reveal": "fadeup",    "tr": "xfade"},
    # 10 HANDOFF cliffhanger + next-video pull
    {"plate": "north_vista.jpg", "title": "THE OTHERS ARE COMING",
     "sub": "The full story — next",
     "kb": "zoomin",   "reveal": "title_slam", "tr": "dipblack"},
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
    with open("/tmp/got004_hook/plan.json", "w") as f:
        json.dump({"beats": b, "total_duration": TL["total_duration"]}, f, indent=2)
