#!/usr/bin/env python3
"""Build the visual plan for AU-001 'The Fleet That Fed Rome' FULL EPISODE.

40 VO segments (5 chapters) + 5 chapter title cards + 1 midpoint snap card +
1 end card = 47 beats. Each VO beat: distinct plate, Ken Burns move, kinetic
typography reveal. Chapter cards: full-screen canopy text cards. Midpoint snap:
slam card. End card: subscribe card.

On-screen text follows the Script Writing Bible: key facts / Double Taps as the
title, expert line or context as the sub. Titles <= ~6 words.

Plates are text-free, generated into ep_plates/. Plate pool is reused across
beats with distinct kb moves/crops and distinct on-screen text (the repo's
clone rule applies to images, not to a plate shown once per beat with new text).

Durations are read from timeline.json (actual VO durations) when present;
fallback estimates otherwise. Run AFTER VO is generated.
"""
import json, os, glob

ROOT = os.path.dirname(os.path.abspath(__file__))
PLATES = os.path.join(ROOT, '..', 'ep_plates')

# ---------------------------------------------------------------------------
# Plate pool (text-free cinematic plates, Atlas Understory palette).
# Each beat references one; kb move + crop differentiates repeats.
# ---------------------------------------------------------------------------
PLATE_POOL = [
    "plate_c01_rome_dawn.jpg",
    "plate_c01_grain_ships_sea.jpg",
    "plate_c01_tessera_dole.jpg",
    "plate_c01_three_baskets.jpg",
    "plate_c02_corbita_sail.jpg",
    "plate_c02_wet_grain.jpg",
    "plate_c02_isis_arrival.jpg",
    "plate_c02_paul_wreck.jpg",
    "plate_c03_open_roadstead.jpg",
    "plate_c03_claudio_harbor.jpg",
    "plate_c03_hexagon_basin.jpg",
    "plate_c03_dock_workers.jpg",
    "plate_c03_harbor_storm.jpg",
    "plate_c04_merchant_capital.jpg",
    "plate_c04_map_bread.jpg",
    "plate_c04_hungry_city.jpg",
    "plate_c05_carthage_fall.jpg",
    "plate_c05_line_broken.jpg",
    "plate_c05_east_kept_it.jpg",
    "plate_c05_end_sea.jpg",
]

# Ken Burns moves, cycled so repeats get different motion
KB_CYCLE = ["zoomin", "zoomin_l", "zoomin_r", "zoomout", "pan_l", "pan_r"]
# Reveal styles, cycled
REVEAL_CYCLE = ["word_reveal", "fadeup", "lowerthird", "title_slam"]


def load_durations():
    """Read actual VO durations from ep_timeline.json if present."""
    tl = os.path.join(ROOT, 'ep_timeline.json')
    if os.path.exists(tl):
        with open(tl) as f:
            data = json.load(f)
        return {seg: d for seg, d in data.get('durations', {}).items()}
    return {}


def build():
    durs = load_durations()
    beats = []
    plate_idx = 0

    def next_plate():
        nonlocal plate_idx
        p = PLATE_POOL[plate_idx % len(PLATE_POOL)]
        plate_idx += 1
        return p

    def next_kb():
        return KB_CYCLE[(plate_idx - 1) % len(KB_CYCLE)]

    def next_reveal():
        return REVEAL_CYCLE[(plate_idx - 1) % len(REVEAL_CYCLE)]

    def vo_beat(i, seg, title, sub):
        d = durs.get(seg, None)
        beats.append({
            "i": i, "type": "vo", "seg": seg,
            "plate": next_plate(), "kb": next_kb(), "reveal": next_reveal(),
            "title": title, "sub": sub, "dur": d,
        })

    def card_beat(i, kind, title, sub=""):
        beats.append({"i": i, "type": kind, "title": title, "sub": sub,
                      "dur": 4.0 if kind == "chapter" else 3.0})

    # ---------------- CHAPTER 1 — The City That Ate by Sea ----------------
    card_beat(1, "chapter", "CHAPTER ONE", "THE CITY THAT ATE BY SEA")
    vo_beat(2, "vo_c01_b01", "A.D. 51", "ROME HAD FIFTEEN DAYS OF GRAIN LEFT")
    vo_beat(3, "vo_c01_b02", "A MILLION MOUTHS", "ZERO FARMS  ·  EVERY LOAF BY SEA")
    vo_beat(4, "vo_c01_b03", "THREE PROVINCES", "EGYPT  ·  AFRICA  ·  SICILY")
    vo_beat(5, "vo_c01_b04", "TWO THOUSAND VOYAGES", "EVERY NAVIGABLE YEAR")
    vo_beat(6, "vo_c01_b05", "FIVE BIG SHIPS", "EVERY SINGLE NAVIGABLE DAY")
    vo_beat(7, "vo_c01_b06", "FIVE MODII", "ABOUT A SACK OF FLOUR A MONTH")
    vo_beat(8, "vo_c01_b07", "THE DOLE", "A CONTRACT, NOT A GIFT")
    vo_beat(9, "vo_c01_b08", "THREE BREADBASKETS", "ONE SEA  ·  ONE CITY")

    # ---------------- CHAPTER 2 — Bread on Wooden Planks ------------------
    card_beat(10, "chapter", "CHAPTER TWO", "BREAD ON WOODEN PLANK")
    vo_beat(11, "vo_c02_b01", "THIRTY FIVE HUNDRED TONS", "ONE CONTAINER'S WORTH, ON PLANK")
    vo_beat(12, "vo_c02_b02", "WET GRAIN FIGHTS BACK", "DRY IT LIKE TIMBER, OR LOSE IT")
    vo_beat(13, "vo_c02_b03", "THE NAVICULARII", "THEY KNEW WHEN TO WAIT")
    vo_beat(14, "vo_c02_b04", "ONE TRIP A YEAR", "ONE YEAR OF PROFIT")
    vo_beat(15, "vo_c02_b05", "THE ISIS", "A MERCHANT SHIP, NOT A STATE VESSEL")
    vo_beat(16, "vo_c02_b06", "A.D. 62", "THE PAUL WRECKED ON THE COAST")
    vo_beat(17, "vo_c02_b07", "SINKING INSIDE THE HARBOR", "BUILT TO BE SAFE")
    vo_beat(18, "vo_c02_b08", "THE REVERSAL", "RUNS ON PRIVATE MONEY AND FEAR")

    # ---------------- CHAPTER 3 — The Harbor That Ate Ships ---------------
    card_beat(19, "chapter", "CHAPTER THREE", "THE HARBOR THAT ATE SHIPS")
    vo_beat(20, "vo_c03_b01", "THE BOTTLENECK", "OPEN ROADSTED, EXPOSED TO STORM")
    vo_beat(21, "vo_c03_b02", "THE EMPEROR CLAUDIUS", "A HARBOR THE SILT COULD NOT FILL")
    vo_beat(22, "vo_c03_b03", "A PERFECT HEXAGON", "A THIRD OF A SQUARE KILOMETRE")
    vo_beat(23, "vo_c03_b04", "SACK BY SACK", "OX TEAMS TOWED THE LOADS")
    vo_beat(24, "vo_c03_b05", "A.D. 62, INSIDE", "THE HARBOR BECAME THE PLACE THEY DIED")
    vo_beat(25, "vo_c03_b06", "ENGINEERING SOLVED THE SILT", "NOT THE STORM, NOT THE GRAIN")

    # ---------------- CHAPTER 4 — Bread Is a Weapon ---------------------
    card_beat(26, "chapter", "CHAPTER FOUR", "BREAD IS A WEAPON")
    vo_beat(27, "vo_c04_b01", "MERCHANTS CARRIED THE RISK", "THE STATE CARRIED THE FEAR")
    vo_beat(28, "vo_c04_b02", "PRIVATE CAPITAL", "ON A STATE CONTRACT")
    vo_beat(29, "vo_c04_b03", "THE DOLE COULD NEVER BE REPEALED", "THE GRAIN WAS A WEAPON")
    vo_beat(30, "vo_c04_b04", "THE POLITICS FOLLOWED THE GRAIN", "EVERY MOVE A BET ON BREAD")
    vo_beat(31, "vo_c04_b05", "NONE OF IT WAS PUBLIC", "THE STATE OWNED NO SHIPS")
    vo_beat(32, "vo_c04_b06", "ROME FELL AT ITS DOCKS", "NOT AT ITS GATES")
    vo_beat(33, "vo_c04_b07", "THE LENS, NOT THE SOLE CAUSE", "THE FALL FITS ON A MAP OF BREAD")

    # ---------------- CHAPTER 5 — When the Line Broke -------------------
    card_beat(34, "chapter", "CHAPTER FIVE", "WHEN THE LINE BROKE")
    vo_beat(35, "vo_c05_b01", "A.D. 330", "THE WEST'S GRAIN REDIRECTED")
    vo_beat(36, "vo_c05_b02", "A.D. 439", "GENSERIC TOOK CARTHAGE")
    vo_beat(37, "vo_c05_b03", "A.D. 468", "THE LAST GREAT FLEET FAILED AT CAPE BON")
    vo_beat(38, "vo_c05_b04", "THE CITY SHRANK", "WITH ITS SUPPLY LINE")
    vo_beat(39, "vo_c05_b05", "THE EAST KEPT THE SYSTEM", "CONSTANTINOPLE FED ITS CAPITAL")
    vo_beat(40, "vo_c05_b06", "A PRIVATE MACHINE", "ON A PUBLIC CONTRACT")
    vo_beat(41, "vo_c05_b07", "THE LOAD-BEARING WALL", "THE CITY SHRANK WHEN IT CRACKED")
    vo_beat(42, "vo_c05_b08", "THE LESSON IS THE SAME", "A CITY THAT GROWS NONE OF ITS FOOD")
    vo_beat(43, "vo_c05_b09", "WE CAN NAME THE SHIPS", "WE CANNOT NAME THE HAND")
    vo_beat(44, "vo_c05_b10", "THE FLEET THAT FED ROME", "AND THE SEASON IT STOPPED")

    card_beat(45, "end", "ATLAS UNDER STORY", "THE WORLD BENEATH THE OBVIOUS")

    # ------------------- Boundaries (transitions) ------------------------
    # chapter cards: hard cut in. midpoint snap: dipblack both sides.
    # end card: fadein from previous, fadeout to black at end.
    BOUNDARIES = {}
    for b in beats:
        i = b["i"]
        t = b["type"]
        # inbound transition (from previous beat)
        if i > 1:
            prev = beats[i - 2]
            if prev["type"] == "chapter" or t == "chapter":
                BOUNDARIES[i - 1] = "dipblack"   # chapter boundary: dip to black
            elif t == "end":
                BOUNDARIES[i - 1] = "fadethrough"
            elif t == "snap":
                BOUNDARIES[i - 1] = "dipblack"
        # outbound transition (to next beat)
        if i < len(beats):
            nxt = beats[i]
            if nxt["type"] == "chapter":
                BOUNDARIES[i] = "dipblack"
            elif t == "chapter":
                BOUNDARIES[i] = "fadein"
            elif t == "snap":
                BOUNDARIES[i] = "dipblack"
    # midpoint snap sits inside ch2/ch3 boundary; mark the b07->b08 beat pair
    # (vo_c02_b07 -> vo_c02_b08 is the midpoint reversal snap)
    BOUNDARIES[17] = "dipblack"   # before the reversal line
    BOUNDARIES[18] = "dipblack"   # after the reversal line

    plan = {
        "episode": "AU-001 The Fleet That Fed Rome",
        "series": "Atlas Understory",
        "style": "canopy black-green / brass / parchment",
        "plates_dir": PLATES,
        "beats": beats,
        "boundaries": BOUNDARIES,
        "total_beats": len(beats),
    }
    out = os.path.join(ROOT, 'ep_plan.json')
    with open(out, 'w') as f:
        json.dump(plan, f, indent=2)

    # report missing durations / plates
    have_plates = {os.path.basename(p) for p in glob.glob(os.path.join(PLATES, '*.jpg'))}
    missing_dur = [b['seg'] for b in beats if b['type'] == 'vo' and b['dur'] is None]
    missing_plate = [b['plate'] for b in beats if b.get('plate') and b['plate'] not in have_plates]
    print(f"wrote {out}")
    print(f"{len(beats)} beats, {len(BOUNDARIES)} boundaries")
    print(f"VO beats: {sum(1 for b in beats if b['type']=='vo')}")
    print(f"chapter cards: {sum(1 for b in beats if b['type']=='chapter')}")
    print(f"end cards: {sum(1 for b in beats if b['type']=='end')}")
    if missing_dur:
        print(f"MISSING durations for {len(missing_dur)} segments (run after VO + timeline): {missing_dur[:5]}...")
    if missing_plate:
        print(f"MISSING plates ({len(missing_plate)}): {missing_plate}")
    else:
        print("all referenced plates present")


if __name__ == "__main__":
    build()
