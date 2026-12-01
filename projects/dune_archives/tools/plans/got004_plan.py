"""GOT004 shot plan -> data/got004_images.py rows + (later) data/got004.py shot anchors.
Entry: (sid, sentence_idx, anchor|None, shot, recipe); sid = script section (H, P, I..VII, CA, CB), sentence_idx counts
sentences within the whole section as in 20_voiceover/GOT004/GOT004_vo_plan.json subsections joined in order.
shot = int (existing still), str (earlier slug) or ('SLUG', type, [cast], body, [refs]) -> new still numbered in order.
Maps and mockups are code-animated assets (see the script production plan); they are listed in CODE_SHOTS / MAP_SPEC.
"""
B1 = [  # n, slug, chapter, type, cast, recipe, body, refs
 (1, 'OTHER_REF', 'VI', 'CU', ['OTHER'], 'PUSH_IN', 'a tall gaunt Other as described in the books, milk-pale, smooth flawless skin like polished bone, ageless NOT wrinkled NOT skeletal, armor that shifts color, a blue crystal sword, the only figure in the image, cold silent patient', []),
 (2, 'WIGHT_REF', 'III', 'CU', ['WIGHT'], 'PUSH_IN', 'a wight as described in the books, black hands as if dipped in ink, bright unnatural blue eyes, pale still, no smell of death, the only figure in the image', []),
 (3, 'WAYMAR_REF', 'P', 'CU', ['WAYMAR'], 'PUSH_IN', 'Ser Waymar Royce, an eighteen-year-old northern lord son, an invented original face, brown hair, sable fur cloak, a knight with a steel sword, brave and proud, the only figure in the image', []),
 (4, 'SAM_REF', 'V', 'CU', ['SAM'], 'PUSH_IN', 'Samwell Tarly, a fat gentle frightened boy of the Night Watch, an invented original face, soft and round, black wool and fur cloak, holding a book, the only figure in the image', []),
 (5, 'MORMANT_REF', 'III', 'CU', ['MORMANT'], 'PUSH_IN', 'Lord Commander Mormont, an old grizzled seasoned commander, an invented original face, white-bearded, black wool and fur of the Watch, carrying a sworn sword, the only figure in the image', []),
 (6, 'JON_REF', 'III', 'CU', ['JON'], 'PUSH_IN', 'Jon Snow, a lean young man of the Night Watch in the black wool and fur cloak with a hood, an invented original face, dark hair, watchful, the only figure in the image', []),
 (7, 'WALL_REF', 'P', 'EW', [], 'PUSH_IN', 'the Wall as described in the books: a colossal wall of ancient blue-white ice three hundred miles long and seven hundred feet high, towering above a snowy northern forest, a small black castle at its foot for scale, cold pale sky, NO people', []),
 (8, 'CASTLEBLACK_REF', 'III', 'EST', [], 'PUSH_IN', 'Castle Black, the heart of the Night Watch: a rough stone castle of black stone and timber on a hill above the Wall, snow, black banners, firelight in windows, cold grey day, NO arches in the foreground, NO people close up', []),
 (9, 'DRAGONGLASS_REF', 'V', 'INS', [], 'PUSH_IN', 'a black dragonglass dagger, obsidian volcanic glass, sharp and polished, lying on dark velvet with a ranger\'s cloak folded beside it, candlelight, macro detail, NO people', []),
 (10, 'LONGCLAW_REF', 'III', 'INS', [], 'PUSH_IN', 'Longclaw, a Valyrian steel sword with a rippled dark blade and a pommel recarved as a wolf\'s head with garnet eyes, lying on black velvet, candlelight, macro detail, NO people', []),
]
N = lambda slug, typ, cast, body, refs=(): (slug, typ, cast, body, list(refs))
PLAN = [
 # ---------------- H (hook)
 ('H', 0, None, N('HOOK_FOREST_DRAW', 'EW', [], 'a snowy northern forest of black bare trees and falling snow at dusk, a young knight in a sable fur cloak drawing his steel sword against something unseen in the dark, cold blue light, ominous', [3]), 'PUSH_IN'),
 ('H', 1, None, N('HOOK_OTHER_REVEAL', 'MS', ['OTHER'], 'a tall gaunt Other, milk-pale with smooth flawless skin like polished bone, ageless, armor shifting from white as snow to black as shadow, a blue crystal sword, the only figure, cold silent', [1]), 'PUSH_IN'),
 ('H', 2, None, N('HOOK_SWORD_SHATTER', 'INS', [], 'close-up of a knight\'s steel sword blade shattering like glass as it meets a thin blue crystal blade, sparks and shards of steel flying, dark snowy background, macro, NO gore', []), 'PUSH_IN'),
 ('H', 3, None, N('HOOK_OTHER_SPEAK', 'CU', ['OTHER'], 'a tall pale Other speaking, mouth moving silently, smooth flawless skin like polished bone, cold unnatural violet-blue glow in its eyes, the only figure, dark forest', [1]), 'PUSH_IN'),
 ('H', 4, None, N('HOOK_KNIGHT_DOWN', 'EW', [], 'a knight lying still in the snow in a dark forest, sable fur cloak, snow falling, cold blue night, still and silent, NO gore, NO blood', [3]), 'PUSH_IN'),
 ('H', 5, None, N('HOOK_KNIGHT_RISES', 'CU', ['WAYMAR'], 'a young knight with a sable fur cloak rising to his feet in the snow, one eye burning a bright unnatural blue, the other gone, an invented original face, dark forest, cold light', [3]), 'PUSH_IN'),
 ('H', 6, None, N('HOOK_TALE_CURSES', 'EST', [], 'an old tavern scene at night, a group of rough men drinking over dice, a candlelit table, a storyteller old woman, dark warm interior, NO arches NO columns, faces small', []), 'PUSH_IN'),
 ('H', 7, None, N('HOOK_DOOR_LATCH', 'EST', [], 'an old heavy wooden door in a stone wall, a rusted iron latch, snow and ice on the stone, cold dim light, a closed and guarded door, no people', []), 'PUSH_IN'),
 ('H', 8, None, N('HOOK_TITLE_OTHERS', 'EW', [], 'a vast snowy northern wilderness under a cold pale sky, black forest and falling snow, a lone distant figure small in the frame, the land of the Others, ominous and vast', []), 'PULL_OUT'),
 # ---------------- P (prologue: the haunted forest)
 ('P', 0, None, 7, 'TILT_UP'),
 ('P', 1, None, N('PROLOGUE_NORTH', 'EW', [], 'the North beyond the Wall: ruined castles, frozen riverlands, a haunted forest of black trees where the snow falls even in summer, cold vast wilderness, NO people', []), 'PAN_LR'),
 ('P', 2, None, N('PROLOGUE_FOREST_BEGIN', 'EST', [], 'a dark haunted northern forest of black bare trees and deep snow, the story begins here, cold blue mist, ominous, NO people', []), 'PUSH_IN'),
 ('P', 3, None, N('PROLOGUE_THREE_RIDE', 'EW', [], 'three men of the Night Watch on horses riding north through deep snow, black wool and fur cloaks, a cold forest, seen from behind and far away, NO faces close up', [3]), 'PAN_LR'),
 ('P', 4, None, N('PROLOGUE_WAYMAR_GARED_WILL', 'MS', ['WAYMAR', 'GARED', 'WILL'], 'three rangers of the Night Watch in black wool and fur, one a young lord in sable fur, one an older earless veteran, one a lean poacher with a bow, an invented original faces, snow, restrained', [3]), 'PUSH_IN'),
 ('P', 5, None, N('PROLOGUE_BODIES_SNOW', 'EW', [], 'the bodies of two wildlings lying frozen and still in the snow in a northern forest, snow falling, cold blue light, quiet, NO gore', []), 'PUSH_IN'),
 ('P', 6, None, N('PROLOGUE_BODIES_GONE', 'EST', [], 'a clearing in a snowy northern forest where the bodies were, only trampled snow and empty space left, snow falling, cold, unsettling', []), 'PUSH_IN'),
 ('P', 7, None, N('PROLOGUE_HORSES_FEAR', 'MS', [], 'horses rolling their eyes and backing away in the snow, sensing a cold that should not be, fearful, a dark forest behind, no people', []), 'PUSH_IN'),
 ('P', 8, None, N('PROLOGUE_WILL_TREE', 'EW', [], 'a lean man climbing a tall bare tree in a snowy forest to watch, seen from below, black trees and falling snow, cold blue light, ominous', []), 'PUSH_IN'),
 ('P', 8, None, N('PROLOGUE_OTHERS_COME', 'EW', ['OTHER'], 'tall gaunt Others stepping out from the dark between black tree trunks, making no sound, milk-pale, smooth flawless skin, shifting armor, snow falling, the only figures, cold and silent', [1]), 'PUSH_IN'),
 ('P', 9, None, N('PROLOGUE_OTHER_NAME', 'CU', ['OTHER'], 'a tall pale Other stepping forward, smooth flawless skin like polished bone, ageless, a blue crystal sword, cold unnatural eyes, the only figure, dark forest', [1]), 'PUSH_IN'),
 ('P', 10, None, N('PROLOGUE_WAYMAR_DUEL', 'MS', ['WAYMAR', 'OTHER'], 'a young knight in a sable fur cloak dueling a tall pale Other with a blue crystal blade, a fair fight for a moment, steel against crystal, snow, an invented original face for the knight, restrained, NO gore', [3, 1]), 'PAN_LR'),
 ('P', 11, None, N('PROLOGUE_SWORD_BREAK', 'INS', [], 'close-up of a knight\'s sword breaking apart in his hands, shattering like glass against a crystal edge, shards flying, dark background, macro, NO gore', []), 'PUSH_IN'),
 ('P', 12, None, N('PROLOGUE_OTHERS_LAUGH', 'CU', ['OTHER'], 'tall pale Others closing in, laughing sharply, smooth flawless skin, cold unnatural eyes, the only figures, dark forest, chilling', [1]), 'PUSH_IN'),
 ('P', 13, None, N('PROLOGUE_WAYMAR_EYE', 'CU', ['WAYMAR'], 'a young knight standing over a fallen watcher, one eye gone, the other burning a bright unnatural blue, an invented original face, sable fur cloak, dark snowy forest', [3]), 'PUSH_IN'),
 ('P', 14, None, N('PROLOGUE_GARED_ESCAPE', 'EW', ['GARED'], 'a veteran ranger riding hard south through the snow away from a dark forest, seen from behind and far away, black wool and fur, cold grey day, fleeing', [4]), 'PAN_LR'),
 # ---------------- I (the long night)
 ('I', 0, None, N('LN_WINTERFELL_NAN', 'MS', ['NAN'], 'an old woman named Nan telling a story to young Stark children in a warm Winterfell hall, an invented original face, white hair, a fire and candles, the only clear figure, children blurred', []), 'PUSH_IN'),
 ('I', 1, None, N('LN_GENERATION_WINTER', 'EW', [], 'a vast frozen northern land under a black sky, the Long Night: a winter that lasted a whole generation, seas and rivers frozen solid, snow everywhere, no sun, desolate', []), 'PULL_OUT'),
 ('I', 2, None, N('LN_OTHERS_FIRST', 'EW', ['OTHER'], 'tall pale Others riding out of the darkness of the Long Night for the first time, milk-pale, smooth flawless skin, shifting armor, hosts of the slain behind them, snow and black sky, cold', [1]), 'PUSH_IN'),
 ('I', 3, None, N('LN_OTHERS_QUOTE', 'CU', ['OTHER'], 'a tall pale Other, cold and dead-eyed, milk-pale smooth skin, the only figure, dark snowy background, ominous and silent', [1]), 'PUSH_IN'),
 ('I', 4, None, N('LN_DEAD_HORSES', 'EW', [], 'pale dead horses with hooves that make no sound on the snow, ridden by pale figures, a host of the slain walking behind, black sky and snow, eerie and silent', []), 'PAN_LR'),
 ('I', 5, None, N('LN_NORTH_FELL', 'EW', [], 'the whole North nearly fallen in the Long Night: abandoned halls, burned villages, the free folk driven into the forests, a frozen desolate land under a dark sky', []), 'PULL_OUT'),
 ('I', 6, None, N('LN_LAST_HERO', 'MS', [], 'the last hero, a lone determined man setting out on the hardest journey ever told, a rugged invented original face, furs and cloak, snow and black forest, resolute', []), 'PUSH_IN'),
 ('I', 7, None, N('LN_JOURNEY_HARD', 'EW', [], 'a lone man trudging through a vast frozen wilderness, the hardest journey ever told, snow, black trees, a dying world, cold and lonely', []), 'PAN_LR'),
 ('I', 7, None, N('LN_FRIENDS_DIE', 'EST', [], 'a lone man in a frozen wasteland, his friends and his horse and his dog lying fallen beside him in the snow, the last hero\'s journey, cold and sorrowful, NO gore', []), 'PUSH_IN'),
 ('I', 8, None, N('LN_DRAGONSTLEE', 'INS', [], 'a blade of dragonsteel, the magic steel of the old days, glowing faintly with an otherworldly cold light, lying on snow, macro, NO people, mysterious', []), 'PUSH_IN'),
 ('I', 9, None, 7, 'PUSH_IN'),
 # ---------------- II (the forgetting)
 ('II', 0, None, N('FORGET_WATCH_WALL', 'EW', [], 'black-cloaked brothers of the Night Watch standing on top of the colossal Wall of ice, a long line of small figures against the towering ice, snow, cold grey day', []), 'PUSH_IN'),
 ('II', 1, None, N('FORGET_OATH', 'MS', [], 'a sworn brother of the Night Watch in black wool and fur, hand on a sword hilt, reciting the oath, an invented original face, snow on the Wall, solemn, a duty turned ritual', []), 'PUSH_IN'),
 ('II', 2, None, N('FORGET_FORGOTTEN', 'CU', [], 'an old weathered brother of the Watch looking vaguely into the distance, a hollow empty expression, an invented original face, black wool and fur, the forgotten duty', []), 'PUSH_IN'),
 ('II', 3, None, N('FORGET_THIEVES', 'MS', [], 'the ranks of the Night Watch filled with thieves, exiles, broken men and bastards, a ragged group of men in black cloaks, an invented original faces, snow, grim', []), 'PUSH_IN'),
 ('II', 4, None, N('FORGET_CURSE_DICE', 'EST', [], 'men in a southern tavern snarling a curse over a roll of dice, a candlelit table, laughing, a curse turned into a joke, warm dim interior, NO arches NO columns', []), 'PUSH_IN'),
 ('II', 5, None, N('FORGET_LAUGH_TALE', 'MS', [], 'young lords in a warm hall laughing at a story, a story that does not hurt anyone, an invented original faces, candlelight, dismissive amusement', []), 'PUSH_IN'),
 ('II', 6, None, N('FORGET_ROBB_QUOTE', 'CU', [], 'a young lord with an inventive original face, dismissive and amused, laughing at the idea of the Others, candlelit hall, the forgetting', []), 'PUSH_IN'),
 ('II', 7, None, N('FORGET_CRASTER', 'MS', ['CRASTER'], 'a wildling named Craster, a hard brutal man with a thick beard, an invented original face, in rough furs, standing before a low rough shelter in the frozen wood, many women vague behind', []), 'PUSH_IN'),
 ('II', 8, None, N('FORGET_CRASTER_SONS', 'EST', [], 'a wildling carrying a newborn son into the woods alone at night, a dark frozen forest, implication only, no violence shown, cold and secret', []), 'PUSH_IN'),
 # ---------------- CA (subscribe)
 ('CA', 0, None, 9, 'PUSH_IN'),
 ('CA', 1, None, N('CA_DEAD_WALK', 'EW', ['OTHER'], 'the dead walking, a tall pale Other striding toward the viewer out of a dark snowy forest, milk-pale, smooth flawless skin, shifting armor, cold, the only figure, ominous', [1]), 'PUSH_IN'),
 # ---------------- III (the dead walk)
 ('III', 0, None, N('DW_BENJEN_RIDE', 'EW', ['BENJEN'], 'Benjen Stark, First Ranger of the Night Watch, riding north into a haunted forest with a small party of men, black wool and fur cloaks, snow, seen from behind and far away', []), 'PAN_LR'),
 ('III', 1, None, N('DW_BENJEN_MISSING', 'EST', [], 'the tracks of a missing ranger in the snow, a lone horse standing alone, a haunted forest, the man gone, cold and quiet', []), 'PUSH_IN'),
 ('III', 2, None, N('DW_GHOST_FINDS', 'MS', ['GHOST'], 'a large silent pure-white direwolf standing over two dead men in the woods beyond the Wall, the wolves have not touched them, snow, cold, the only clear figure', [8]), 'PUSH_IN'),
 ('III', 3, None, N('DW_BRING_BACK', 'EST', [], 'brothers of the Night Watch carrying two dead men on a litter back toward Castle Black through the snow, black cloaks, cold grey day, solemn', []), 'PUSH_IN'),
 ('III', 4, None, N('DW_NO_SMELL', 'CU', ['WIGHT'], 'a dead man lying still, black hands as if dipped in ink, bright unnatural blue eyes, no smell of death, pale and still, the only figure, dark', [2]), 'PUSH_IN'),
 ('III', 5, None, N('DW_WIGHT_HAND', 'INS', [], 'close-up of a dead man\'s black hand, as if dipped in ink, lying still on stone, bright blue eye beyond, macro, cold, no smell of death', [2]), 'PUSH_IN'),
 ('III', 6, None, N('DW_JON_WAKES', 'MS', ['JON'], 'Jon Snow waking to find his direwolf clawing urgently at his door, a lean young man in the black cloak of the Watch, an invented original face, alarm, dark corridor', [6]), 'PUSH_IN'),
 ('III', 7, None, N('DW_SWORD_NO_STOP', 'MS', [], 'a sword blade passing through a dead man who keeps coming, heedless of the wound, a wight with black hands and blue eyes, a dim tower, restrained, NO gore', [2]), 'PUSH_IN'),
 ('III', 8, None, N('DW_LAMP_FLAMES', 'INS', [], 'a burning lamp being hurled, a dead man going up in flames, firelight in a dark tower, the only light, macro, NO gore', []), 'PUSH_IN'),
 ('III', 9, None, N('DW_BURNED_HAND', 'CU', ['JON'], 'Jon Snow with a badly burned hand, a lean young man in the black cloak of the Watch, an invented original face, firelight, pain and relief, restrained', [6]), 'PUSH_IN'),
 ('III', 10, None, 10, 'PUSH_IN'),
 ('III', 11, None, N('DW_BURN_DEAD', 'EST', [], 'a dim tower room where the dead are burned, firelight, the lesson of the Watch, cold stone, solemn, NO gore', []), 'PUSH_IN'),
 # ---------------- IV (three blasts)
 ('IV', 0, None, N('BLAST_RANGING', 'EW', [], 'the Night Watch deciding to go north, a company of black-cloaked brothers marching into the wild, snow and black forest, the greatest ranging in a century', []), 'PAN_LR'),
 ('IV', 1, None, N('BLAST_MORMANT_LEAD', 'MS', ['MORMANT'], 'Lord Commander Mormont leading three hundred brothers into the haunted forest, an old grizzled commander in black wool and fur, an invented original face, snow, resolute', [5]), 'PUSH_IN'),
 ('IV', 2, None, N('BLAST_FIST', 'EW', [], 'the Fist of the First Men, an ancient ring fort of earth and stone older than any man, in a snowy haunted forest, vast and old, NO people close up', []), 'PUSH_IN'),
 ('IV', 3, None, N('BLAST_DRAGONGLASS_CACHE', 'INS', [], 'a buried cache of black dragonglass wrapped in an old ranger\'s cloak, hidden in the ground, obsidian blades, candlelight, macro, NO people', [9]), 'PUSH_IN'),
 ('IV', 4, None, N('BLAST_SAM_DAGGER', 'MS', ['SAM', 'JON'], 'a fat frightened boy of the Watch receiving a black dragonglass dagger from a lean young brother, both in black cloaks, an invented original faces, snow, the most frightened brother at the Wall', [4, 6]), 'PUSH_IN'),
 ('IV', 5, None, N('BLAST_SNOW_FALLS', 'EW', [], 'snow beginning to fall and not stopping, a vast haunted forest, a blizzard rolling in, cold and ominous, NO people', []), 'PULL_OUT'),
 ('IV', 6, None, N('BLAST_HORN_ONCE', 'INS', [], 'a horn sounding once from the dark, a medieval horn with ice on it, close-up, a single blast, cold night, macro', []), 'PUSH_IN'),
 ('IV', 7, None, N('BLAST_HORN_TWICE', 'INS', [], 'a horn sounding twice, a medieval horn, ice and snow, close-up, two blasts, cold night, macro', []), 'PUSH_IN'),
 ('IV', 8, None, N('BLAST_HORN_THREE', 'INS', [], 'a horn sounding a third time, a medieval horn, ice and snow, close-up, three long blasts, cold night, macro, ominous', []), 'PUSH_IN'),
 ('IV', 9, None, N('BLAST_SAM_SHAKING', 'CU', ['SAM'], 'a fat frightened boy of the Watch standing shaking in the snow, breath pluming white, whispering the rule, an invented original face, cold and terrified', [4]), 'PUSH_IN'),
 # ---------------- V (sam the slayer)
 ('V', 0, None, N('SAM_ESCAPE', 'EW', [], 'about fifty brothers escaping through the haunted forest, a ragged line of men stumbling south through the snow, black cloaks, cold and desperate', []), 'PAN_LR'),
 ('V', 1, None, N('SAM_COLD_ARRIVES', 'CU', [], 'a cold that settles in the bones and stops the heart, a frozen snowy forest, an unnatural stillness, cold blue light, ominous, NO people', []), 'PUSH_IN'),
 ('V', 2, None, N('SAM_OTHER_RIDES', 'MS', ['OTHER'], 'a tall pale Other riding out of the trees on a dead horse, milk-pale, smooth flawless skin, a blue crystal sword, the only figure, cold snowy forest', [1]), 'PUSH_IN'),
 ('V', 3, None, N('SAM_SMALLPAUL_DOWN', 'MS', ['OTHER', 'SMALLPAUL'], 'a huge gentle ranger struck down by a single blow of a crystal sword, a tall pale Other on a dead horse riding on, an invented original face for the ranger, restrained, NO gore', [1]), 'PUSH_IN'),
 ('V', 4, None, N('SAM_STABS', 'MS', ['SAM', 'OTHER'], 'a fat frightened boy reaching into his cloak and stabbing with a black dragonglass dagger at a tall pale Other on a dead horse, an invented original face, snow, restrained', [4, 1]), 'PUSH_IN'),
 ('V', 5, None, N('SAM_ICE_CRACK', 'INS', [], 'close-up of a black dragonglass dagger in a tall pale Other, a sound like ice cracking, pale blue blood hissing and steaming around the blade, macro, cold metal smell', [9]), 'PUSH_IN'),
 ('V', 6, None, N('SAM_DISSOLVE', 'CU', ['OTHER'], 'a tall pale Other dissolving into white mist, its armor running down like water, bones like milk glass melting, the only figure, cold and eerie', [1]), 'PUSH_IN'),
 ('V', 7, None, N('SAM_DAGGER_STEAM', 'INS', [], 'a black dragonglass dagger standing in the snow, steaming as if alive, macro, pale blue mist, the only object, cold and wondrous', [9]), 'PUSH_IN'),
 ('V', 8, None, N('SAM_SLAYER', 'CU', ['SAM'], 'a fat frightened boy shaking his head, saying what he believes, an invented original face, black cloak, snow, half awe half joke, restrained', [4]), 'PUSH_IN'),
 ('V', 9, None, N('SAM_LESSON', 'EW', [], 'the lesson traveling back to the Wall faster than the survivors: fire holds them, steel does not, dragonglass kills them, a cold snowy forest, ominous', []), 'PULL_OUT'),
 # ---------------- VI (what they are)
 ('VI', 0, None, N('WAT_QUESTION', 'CU', [], 'an empty cold northern scene, a question hanging, snow and black forest, a still silence, the only figure a lone distant Other', [1]), 'PUSH_IN'),
 ('VI', 1, None, N('WAT_NOT_SHAMBLING', 'CU', ['OTHER'], 'a tall gaunt Other, smooth flawless skin like polished bone, ageless, NOT the rot of a corpse but the cold of something never warm, the only figure, dark', [1]), 'PUSH_IN'),
 ('VI', 2, None, N('WAT_SHIFT_ARMOR', 'CU', ['OTHER'], 'a tall pale Other with armor shifting color, white as snow then black as shadow then a blue so deep it drinks the light, smooth flawless skin, the only figure', [1]), 'PUSH_IN'),
 ('VI', 3, None, N('WAT_DEAD_HORSES', 'EW', [], 'tall pale Others riding dead horses whose hooves make no sound on the snow, a silent procession, black sky and snow, eerie', [1]), 'PAN_LR'),
 ('VI', 4, None, N('WAT_BEAUTIFUL_ICE', 'CU', ['OTHER'], 'a tall pale Other, strange and beautiful, made of ice, a different sort of life, smooth flawless skin like polished bone, cold unnatural glow, the only figure, dark', [1]), 'PUSH_IN'),
 ('VI', 5, None, N('WAT_CHOOSE', 'CU', ['OTHER'], 'a tall pale Other, not mindless, that chooses, smooth flawless skin, cold intelligent eyes, the only figure, dark forest, patient and terrible', [1]), 'PUSH_IN'),
 ('VI', 6, None, N('WAT_HATE_FIRE', 'INS', [], 'fire dismaying a tall pale Other, flames biting at it as it falls back, a blue crystal sword, macro, the only figure, cold and firelight', [1]), 'PUSH_IN'),
 ('VI', 7, None, N('WAT_DRAGONGLASS_KILL', 'INS', [], 'dragonglass destroying an Other, obsidian dissolving it back into mist, a black glass blade, macro, cold and eerie', [9]), 'PUSH_IN'),
 ('VI', 8, None, N('WAT_NO_ONE_KNOWS', 'EW', [], 'a vast empty northern wilderness beyond the Wall, no one knows where the Others came from or what they want, snow and black forest, cold and silent, ominous', []), 'PULL_OUT'),
 ('VI', 9, None, N('WAT_WAITING', 'CU', ['OTHER'], 'a tall pale Other, patient, watching, having not forgotten, simply waiting, smooth flawless skin, cold unnatural eyes, the only figure, dark snowy forest', [1]), 'PUSH_IN'),
 # ---------------- VII (the wall holds)
 ('VII', 0, None, N('WALLHOLD_JON_LC', 'MS', ['JON'], 'Jon Snow as Lord Commander of the Night Watch, a lean man in the black cloak with a hood, an invented original face, resolute and weary, snow on the Wall', [6]), 'PUSH_IN'),
 ('VII', 1, None, N('WALLHOLD_WILDINGS', 'EW', [], 'thousands of wildlings being let through the gates of the Wall, a ragged crowd of people crossing the snow, the hard desperate hated choice, cold grey day', []), 'PAN_LR'),
 ('VII', 2, None, N('WALLHOLD_HARDHOME', 'EST', [], 'the east coast at Hardhome, a wildling settlement on a cold coast, desperate letters, a grey sea and snow, the east coast where the letters come', []), 'PUSH_IN'),
 ('VII', 3, None, N('WALLHOLD_LETTERS', 'INS', [], 'a hurried terrible handwritten letter, ink, the words dead things, a parchment letter on a table, macro, no readable writing, urgent', []), 'PUSH_IN'),
 ('VII', 4, None, N('WALLHOLD_CAVES', 'EW', [], 'deep caves beneath a weirwood tree, a ranger with cold black hands guiding a boy who cannot walk through the dark and the roots, roots and cold light, mysterious', []), 'PUSH_IN'),
 ('VII', 5, None, N('WALLHOLD_MOTTO', 'CU', [], 'the words of House Stark, Winter is coming, a cold snowy scene beyond the Wall, a motto heard as a countdown, snow and black forest, ominous', []), 'PUSH_IN'),
 ('VII', 6, None, N('WALLHOLD_COUNTDOWN', 'EW', [], 'the cold closing in and the horns going silent, a snowy northern wilderness, horns still and silent in the snow, cold and ominous, NO people', []), 'PULL_OUT'),
 ('VII', 7, None, N('WALLHOLD_WATCHING', 'EW', ['OTHER'], 'the Others still out there in the black forest and falling snow, watching the Wall, waiting for the cold to come again, tall pale figures, cold and patient', [1]), 'PULL_OUT'),
 # ---------------- CB (outro)
 ('CB', 0, None, N('CB_DEBATE', 'CU', ['OTHER'], 'a tall pale Other, ancient and patient, the question of what they want, smooth flawless skin, cold unnatural eyes, the only figure, dark snowy forest', [1]), 'PUSH_IN'),
 ('CB', 1, None, N('CB_WALL_NIGHT', 'EW', [], 'the Wall at night, towering blue-white ice, snow falling, the sworn brothers of the Night Watch, a cold vast northern night, the archive always open', [7]), 'PULL_OUT'),
]

# ---- code-animated maps (M) and in-world mockups (K): rendered to 19_batches/GOT004/maps/*.mp4 by
# tools/got004_maps.py from text-free base art in 19_batches/GOT004/maps_base/; labels/routes/ink set in code.
# (sid, sentence_idx, anchor|None, key, recipe) - merged into the timeline by tools/plans/fill_got004.py
CODE_SHOTS = [
 ('P', 0, None, 'MAP:M01', 'PUSH_IN'),     # The Wall and the North: the Wall rises, push north into the forest
 ('I', 1, None, 'MAP:M02', 'PUSH_IN'),     # The Long Night: winter spreads; the last hero's route draws on
 ('II', 0, None, 'MAP:M01', 'PUSH_IN'),    # The Wall returns: the Wall, held, snow empty beyond
 ('II', 3, None, 'MAP:K06', 'PUSH_IN'),    # the great lords send their sons: the great-house sigils
 ('IV', 2, None, 'MAP:M03', 'PUSH_IN'),    # The Great Ranging: Castle Black -> the Fist of the First Men
 ('IV', 8, None, 'MAP:M04', 'PUSH_IN'),    # the three-blast horn signal
 ('V', 8, None, 'MAP:K01', 'PUSH_IN'),     # Samwell Tarly's ledger line: "It was the dragonglass that slew it"
 ('VI', 7, None, 'MAP:K02', 'PUSH_IN'),    # dragonglass / dragonsteel: the weapons that kill them
 ('VII', 2, None, 'MAP:M05', 'PUSH_IN'),    # Hardhome and the East: the letters reach the Wall
 ('I', 0, None, 'MAP:K03', 'PUSH_IN'),     # Old Nan's illustrated tale - the Long Night scroll
 ('II', 8, None, 'MAP:K04', 'PUSH_IN'),    # Craster's ledger / the Watch logbook entry crossed out
 ('III', 3, None, 'MAP:K05', 'PUSH_IN'),   # the Watch warrant / oath scroll: "the shield that guards the realms of men"
]

# ---- map / mockup specs (MAP_SPEC): key -> (base art file, title, kind) consumed by tools/got004_maps.py
MAP_SPEC = {
    'M01': ('WESTEROS_v2.jpg', 'THE WALL AND THE NORTH', 'map'),
    'M02': ('WESTEROS_v2.jpg', 'THE LONG NIGHT', 'map'),
    'M03': ('WESTEROS_v2.jpg', 'THE GREAT RANGING', 'map'),
    'M04': ('PROP_LEDGER.jpg', 'THE THREE-BLAST HORN', 'mockup'),
    'M05': ('ESSOS.jpg', 'HARDHOME AND THE EAST', 'map'),
    'K01': ('PROP_LEDGER.jpg', 'THE SLAYER\'S LEDGER', 'mockup'),
    'K02': ('PROP_VELLUM.jpg', 'THE WEAPONS THAT KILL THEM', 'mockup'),
    'K03': ('PROP_SCROLL.jpg', 'OLD NAN\'S TALE', 'mockup'),
    'K04': ('PROP_LEDGER.jpg', 'THE RANGER\'S LOG', 'mockup'),
    'K05': ('PROP_SCROLL.jpg', 'THE WATCH OAT', 'mockup'),
    'K06': ('BANNER_PROC.jpg', 'THE GREAT HOUSES', 'mockup'),
}
