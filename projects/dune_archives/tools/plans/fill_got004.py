"""Build data/got004.py SECTIONS from the approved VO plan + the shot plan (tools/plans/got004_plan.py) + GFX below.

    python3 tools/plans/fill_got004.py          (re-runnable: it rewrites only the SECTIONS block)

GOT004 is recorded in 12 takes (c01-c12) that cut across sections, so the timeline sections are the VO-plan
SUBSECTIONS ('Ha', 'Hb', 'Ia', ...). Single-subsection sections keep their plain id ('H', 'CA', 'CB') so the
shared builder (tools/v2_timeline.py) still treats them specially. The chapter number sits only on a chapter's
first subsection, so the CHAPTER card and the YouTube chapter list fire once per chapter.

Plan rows address (section, sentence index within the whole section); they are mapped here to
(subsection, local index). Anchors None = first two words of the sentence.
A subsection whose first sentence has no new shot carries the running shot on (no forced cut).
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / 'data'), str(ROOT / 'tools/plans')]
import got004_images as I  # noqa: E402
import got004_plan as P  # noqa: E402

STILLS = ROOT / '19_batches/GOT004/stills_jpg'
PENDING = []
VP = json.load(open(ROOT / '20_voiceover/GOT004/GOT004_vo_plan.json'))
NAMES = {'H': 'Hook', 'P': 'Prologue: The Haunted Forest', 'I': 'The Long Night', 'II': 'The Forgetting',
         'CA': 'Subscribe', 'III': 'The Dead Walk', 'IV': 'Three Blasts', 'V': 'Sam the Slayer',
         'VI': 'What They Are', 'VII': 'The Wall Holds', 'CB': 'Outro'}
CHAPTERS = {'I', 'II', 'III', 'IV', 'V', 'VI', 'VII'}

N, PL, YR, NOTE, STAT, TTL, END = 'N', 'PL', 'YR', 'NOTE', 'STAT', 'TTL', 'END'
# graphics: (section, sentence idx in the whole section) -> [(anchor, KIND, params, dur)]
GFX = {
    ('H', 8): [('This is', TTL, {'kicker': 'THE MYTHIC ARCHIVES PRESENTS', 'title': 'THE OTHERS',
                                  'sub': 'The Dead Who Walk, and the War That Has Not Yet Come'}, 0)],
    ('CB', 1): [('Tell us', END, {'kicker': 'WATCH NEXT', 'title': 'THE NIGHT\'S WATCH',
                                  'brand': 'A MYTHIC ARCHIVES PRODUCTION',
                                  'sub': 'Sworn brothers of the Wall  ·  coming to the archive',
                                  'q': 'WHAT DO THE OTHERS WANT?', 'q_at': 'Mindless monsters',
                                  'comment_at': 'comments', 'like_at': 'like', 'sub_at': 'subscribe'}, 0)],
    # ---- lower-thirds and cards (book-first)
    ('P', 0): [('The Wall', PL, {'place': 'THE WALL', 'sub': '300 miles long  ·  700 feet high  ·  ice'}, 3.6)],
    ('P', 4): [('Ser Waymar', N, {'name': 'SER WAYMAR ROYCE', 'role': 'An 18-year-old lord of the North'}, 3.2)],
    ('P', 4): [('Gared, a', N, {'name': 'GARED', 'role': 'A veteran who lost his ears to the frost'}, 3.2)],
    ('P', 4): [('And Will,', N, {'name': 'WILL', 'role': 'A former poacher who knows the woods'}, 3.2)],
    ('P', 8): [('the Others', N, {'name': 'THE OTHERS', 'role': 'Tall · pale · armor that shifts like light on ice'}, 3.2)],
    ('P', 14): [('Only Gared', N, {'name': 'GARED', 'role': 'The one who escaped south'}, 3.0)],
    ('I', 0): [('an old woman', N, {'name': 'OLD NAN', 'role': 'Teller of the oldest story in the North'}, 3.2)],
    ('I', 6): [('one man', N, {'name': 'THE LAST HERO', 'role': 'Set out to end the Long Night'}, 3.2)],
    ('I', 10): [('That wall', PL, {'place': 'THE WALL', 'sub': 'Raised to hold the cold behind it'}, 3.4)],
    ('II', 0): [('the black-cloaked', N, {'name': 'THE NIGHT\'S WATCH', 'role': 'Sworn to be the shield that guards the realms of men'}, 3.4)],
    ('II', 7): [('a wildling', N, {'name': 'CRASTER', 'role': 'Keeps many wives and daughters, but no sons'}, 3.2)],
    ('III', 0): [('Benjen Stark', N, {'name': 'BENJEN STARK', 'role': 'First Ranger of the Night\'s Watch'}, 3.2)],
    ('III', 2): [('Jon Snow\'s', N, {'name': 'GHOST', 'role': 'Jon\'s white direwolf'}, 3.0)],
    ('III', 4): [('They do not', N, {'name': 'THE WIGHTS', 'role': 'Black hands · blue eyes · no smell of death'}, 3.2)],
    ('III', 9): [('Longclaw', N, {'name': 'LONGCLAW', 'role': 'A Valyrian steel sword, pommel recarved as a wolf\'s head'}, 3.2)],
    ('IV', 1): [('Lord Commander', N, {'name': 'LORD COMMANDER MORMANT', 'role': 'Leads the greatest ranging in a century'}, 3.2)],
    ('IV', 1): [('the Fist', PL, {'place': 'THE FIST OF THE FIRST MEN', 'sub': 'An ancient ring fort, older than any man'}, 3.4)],
    ('IV', 2): [('Samwell Tarly', N, {'name': 'SAMWELL TARLY', 'role': 'The most frightened brother at the Wall'}, 3.2)],
    ('V', 2): [('An Other', N, {'name': 'THE OTHERS', 'role': 'Riding out of the trees, on a dead horse'}, 3.2)],
    ('V', 3): [('Sam, who', N, {'name': 'SAM THE SLAYER', 'role': 'A frightened boy with a black dagger'}, 3.2)],
    ('V', 8): [('It was', NOTE, {'head': 'IN THE BOOKS', 'body': '"It was the dragonglass that slew it. Not me. The dragonglass."'}, 4.2)],
    ('VI', 0): [('the Others', N, {'name': 'THE OTHERS', 'role': 'Not dead. A different sort of life.'}, 3.2)],
    ('VI', 5): [('not mindless', NOTE, {'head': 'IN THE BOOKS', 'body': 'They choose. They duel a man before they kill him.'}, 4.2)],
    ('VI', 5): [('They hate', NOTE, {'head': 'IN THE BOOKS', 'body': 'Fire dismays them. Dragonglass destroys them outright.'}, 4.2)],
    ('VII', 0): [('Jon Snow', N, {'name': 'JON SNOW', 'role': 'Lord Commander of the Night\'s Watch'}, 3.2)],
    ('VII', 2): [('Hardhome', PL, {'place': 'HARDHOME', 'sub': 'The east coast, where the letters come'}, 3.4)],
    ('VII', 4): [('Winter is', NOTE, {'head': 'THE MOTTO', 'body': '"Winter is coming" - a motto, heard as a countdown.'}, 4.2)],
    ('CB', 0): [('So', NOTE, {'head': 'THE QUESTION', 'body': 'What do the Others want? Mindless monsters, or an ancient patient people?'}, 4.4)],
}


def sentences(sec):
    out = []   # [(subsection key, local idx, text)]
    for k, v in VP['subsections'].items():
        if k[:-1] == sec:
            ss = v if isinstance(v, list) else v['sentences']
            out += [(k, i, s) for i, s in enumerate(ss)]
    return out


def sid_of(sub):
    sec = sub[:-1]
    n = sum(1 for k in VP['subsections'] if k[:-1] == sec)
    return sec if n == 1 else sub


def first2(s):
    return ' '.join(s.split()[:2])


def build():
    num = dict(I.NUM)
    slugs = [r[0] for r in [x[3] for x in P.PLAN if isinstance(x[3], tuple)]]
    dup = sorted({x for x in slugs if slugs.count(x) > 1})
    assert not dup, f'duplicate still slugs in the plan (string refs would resolve to the wrong still): {dup}'
    shots = {}
    for sid, si, anc, shot, rec in list(P.PLAN) + list(getattr(P, 'CODE_SHOTS', [])):
        if isinstance(shot, str) and shot.startswith('MAP:'):
            n = shot                       # code-animated map / mockup (data/got004.py MAPS)
        else:
            n = num[shot[0]] if isinstance(shot, tuple) else (num[shot] if isinstance(shot, str) else shot)
            if not list(STILLS.glob(f'GOT004_BATCH*_SCENE{n:03d}_*.jpg')):
                PENDING.append(n)          # not generated / not PASS yet: leave it out so renders never break
                continue
        shots.setdefault((sid, si), []).append((anc, n, rec))
    out, used, seen_ch = [], set(), set()
    for sec in VP['order']:
        sl = sentences(sec)
        assert sl, sec
        subs = []
        for sub in dict.fromkeys(k for k, _, _ in sl):
            rows = []
            for gi, (k, li, txt) in enumerate(sl):
                if k != sub:
                    continue
                sh = []
                for anc, n, rec in shots.get((sec, gi), []):
                    a = anc or first2(txt)
                    assert a in txt, (sec, gi, a, txt)
                    sh.append((a, n, rec)); used.add(n)
                gf = GFX.get((sec, gi), [])
                for g in gf:
                    assert g[0] in txt, (sec, gi, g[0])
                rows.append((txt, sh, gf))
            ch = sec if (sec in CHAPTERS and sec not in seen_ch) else None
            seen_ch.add(sec)
            subs.append((sid_of(sub), NAMES[sec], ch, rows))
        if not PENDING:
            assert subs[0][3][0][1] or sec != 'H', 'hook needs an opening shot'
        out += subs
    for (sec, gi) in shots:
        assert gi < len(sentences(sec)), ('plan row past section end', sec, gi)
    total = len(I.ROWS)
    missing = sorted(set(range(1, total + 1)) - {u for u in used if isinstance(u, int)} - set(PENDING))
    return out, missing


def main():
    out, missing = build()
    L = ['SECTIONS = [']
    for sid, name, ch, rows in out:
        L.append(f' ({sid!r}, {name!r}, {ch!r}, [')
        for txt, sh, gf in rows:
            ss = ', '.join(f'({a!r}, {n!r}, {rec!r})' if isinstance(n, str) else f'({a!r}, k({n}), {rec!r})'
                           for a, n, rec in sh)
            gg = ', '.join(f'({g[0]!r}, {g[1]}, {g[2]!r}, {g[3]})' for g in gf)
            L.append(f'  ({txt!r}, [{ss}], [{gg}]),')
        L.append(' ]),')
    L.append(']')
    p = ROOT / 'data/got004.py'
    src = p.read_text()
    a, b = src.index('SECTIONS = ['), src.index('# ---- end SECTIONS')
    p.write_text(src[:a] + '\n'.join(L) + '\n' + src[b:])
    nl = sum(len(r[3]) for r in out)
    print(f'written {len(out)} timeline sections, {nl} lines, {sum(len(x[1]) for r in out for x in r[3])} cuts, '
          f'{sum(len(x[2]) for r in out for x in r[3])} graphics; stills never used: {missing}; '
          f'pending (skipped): {sorted(PENDING)}')


if __name__ == '__main__':
    main()
