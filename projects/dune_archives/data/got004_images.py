"""GOT004 (The Others) image plan: look-book + batches of 10.

Book-first visuals: worlds/westeros/WESTEROS_BOOK_LOOKS.md section 2 (The Others) + GOT004 script visual rules.
Prompt = STYLE + subject (+ cast anchors) + palette + camera + NO_TEXT.
Batch 1 = character / object reference stills; later batches pass them as refs.
The plan is extended batch by batch in tools/plans/got004_plan.py (B1 + PLAN); write_new() only writes batches
that do not exist yet and are complete (10 rows), so re-running never clobbers QC state.
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / '19_batches/GOT004'
sys.path.insert(0, str(ROOT / 'tools/plans'))

STYLE = ('ultra-realistic 3D cinematic reconstruction, photoreal, physically based lighting, fine film grain, '
         'full-bleed wide 16:9 cinematic frame, NO black bars, important action in the central band.')
PALETTE = ('cold northern palette: deep blue-black night, snow white and pale ice blue, milk-pale bone, '
           'faint unnatural violet-blue glow, black ash and frozen grey stone; volumetric mist, drifting snow, '
           'cold volumetric light through black trees.')
NO_TEXT = ('Book-accurate original design, NOT the HBO TV design. Every face is an invented unknown person who must NOT '
           'resemble any actor or celebrity, especially the casts of Game of Thrones, House of the Dragon or A Knight of the '
           'Seven Kingdoms. NO arches, NO columns unless stated. No text, letters, runes, logos or symbols anywhere in the image.')
NEGATIVE = ('text, letters, runes, words, watermark, logo, caption, actor likeness, celebrity, TV still, cosplay wig, cartoon, '
            'anime, illustration, oversaturated, neon, gore, blood, wounds, extra fingers, deformed hands, black bars')
CAMERA = {'EW': 'epic wide shot, low horizon, 24mm lens', 'EST': 'establishing shot, 35mm lens',
          'MS': 'medium shot, 50mm lens', 'CU': 'portrait close-up, 85mm lens, shallow depth of field',
          'INS': 'macro insert, 100mm lens', 'OH': 'high overhead view'}
OTHER = ('The Others as described in the books: tall and gaunt, milk-pale, smooth flawless skin like polished bone, '
         'ageless, NOT wrinkled, NOT skeletal, NO plate armour; armor that shifts color as they move, white as snow then '
         'black as shadow; a sword of blue crystal, nearly invisible edge-on; cold, silent, patient')
WIGHT = ('a wight as described in the books: a reanimated dead man with black hands as if dipped in ink, '
         'bright unnatural blue eyes bright as a frozen lake under a moon, no smell of death, pale and still')
CAST = {
    'OTHER': OTHER,
    'WIGHT': WIGHT,
    'WAYMAR': ('Ser Waymar Royce, an eighteen-year-old northern lord\'s son, a handsome serious youth with brown hair, '
               'an invented original face, in a cloak of sable fur, a knight with a steel sword, brave and proud'),
    'GARED': ('Gared, a veteran of the Night\'s Watch who lost both his ears to the frost long ago, an older hard '
              'weathered man with a scarred, frozen face, an invented original face, in black wool and fur of the Watch'),
    'WILL': ('Will, a former poacher who knows the woods, a lean wiry man in patched dark clothes, an invented '
             'original face, hard eyes, carrying a bow'),
    'SAM': ('Samwell Tarly, a fat, gentle, frightened boy of the Night\'s Watch who has never won a fight, an invented '
            'original face, soft and round, in the black wool and fur cloak of the Watch, holding a book or a dagger'),
    'MORMANT': ('Lord Commander Mormont, an old grizzled seasoned commander of the Night\'s Watch, an invented original '
                'face, white-bearded, in black wool and fur, carrying a sworn sword'),
    'JON': ('Jon Snow, a lean young man of the Night\'s Watch in the black wool and fur cloak with a hood, an invented '
            'original face, dark hair, watchful, with a large white direwolf beside him'),
    'SMALLPAUL': ('Small Paul, a huge, gentle ranger of the Night\'s Watch, a massive broad-shouldered man with a '
                  'kind face, an invented original face, in black wool and fur, carrying another man on his back'),
    'CRASTER': ('Craster, a wildling of the frozen North who keeps many wives, a hard brutal man with a thick beard '
                'and an invented original face, in rough furs and skins, standing before a low rough shelter'),
    'NAN': ('Old Nan, an ancient woman of Winterfell who tells the oldest stories, a small wizened old woman with '
            'white hair and a kind wise face, an invented original face, surrounded by children'),
    'BENJEN': ('Benjen Stark, First Ranger of the Night\'s Watch, a lean capable man in the black wool and fur cloak '
               'of the Watch, an invented original face, dark hair, resolute, riding north'),
    'GHOST': ('a large silent pure-white direwolf with bright eyes, sleek and ghost-like in the snow, no people'),
    'COLDHANDS': ('a ranger with cold black hands, a silent looming figure in the dark furs and cloak of the far north, '
                  'face hidden, an invented original face not clearly shown, cold and patient'),
}


def key(n):
    return f'B{(n - 1) // 10 + 1:03d}S{n:03d}'


def prompt(typ, cast, body):
    who = '; '.join(CAST[c] for c in cast)
    subj = f'{who}, {body}' if who else body
    return f'{STYLE} {subj}. {PALETTE} Camera: {CAMERA[typ]}. Texture: fine film grain, atmospheric mist, tactile materials. {NO_TEXT}'


def _rows():
    import got004_plan as P
    rows = [(n, sl, ch, ty, ca, rc, bd, list(rf)) for n, sl, ch, ty, ca, rc, bd, rf in P.B1]
    num = {r[1]: r[0] for r in rows}
    n = len(rows)
    for sid, si, anc, shot, rec in P.PLAN:
        if isinstance(shot, tuple):
            n += 1
            slug, typ, cast, body, refs = shot
            num[slug] = n
            rows.append((n, slug, sid, typ, cast, rec, body, [r if isinstance(r, int) or ':' in str(r) else num[r] for r in refs]))
    return rows, num


ROWS, NUM = _rows()


def batch_json(n_batch, rows):
    imgs = []
    for n, slug, ch, typ, cast, rec, body, refs in rows:
        imgs.append({'scene_id': f'GOT004_SCENE{n:03d}', 'key': key(n),
                     'file': f'GOT004_BATCH{n_batch:03d}_SCENE{n:03d}_{slug}.png', 'chapter': ch, 'shot_type': typ,
                     'cast': cast, 'motion_recipe': rec, 'prompt': prompt(typ, cast, body), 'negative': NEGATIVE,
                     'refs': [x if isinstance(x, str) else key(x) for x in refs], 'qc': 'PENDING'})
    return {'episode': 'GOT004', 'batch': f'BATCH{n_batch:03d}', 'max_batch_size': 10, 'status': 'PLANNED',
            'style': STYLE, 'palette': PALETTE, 'images': imgs}


def write_new():
    OUT.mkdir(parents=True, exist_ok=True)
    nb = len(ROWS) // 10
    for b in range(1, nb + 1):
        p = OUT / f'GOT004_BATCH{b:03d}.json'
        if p.exists():
            continue
        p.write_text(json.dumps(batch_json(b, [r for r in ROWS if (r[0] - 1) // 10 + 1 == b]), indent=1, ensure_ascii=False))
        print('wrote', p.name)


if __name__ == '__main__':
    write_new()
