"""GOT004: "The Others" (WESTEROS · RECORD 004).

Same v2 format as data/got003.py: SECTIONS = (sid, name, chapter num or None, [(narration, [shots], [graphics])]).
  shot    = (anchor, image_key, recipe[, focus])  - cut lands on the first word of `anchor`
  graphic = (anchor, KIND, {params}, dur_s)
Timeline sections are the VO-plan SUBSECTIONS (12 takes cut across chapters); see tools/plans/fill_got004.py,
which writes the SECTIONS block from 20_voiceover/GOT004/GOT004_vo_plan.json + tools/plans/got004_plan.py.
Narration matches the voice-14/15 takes word for word (script 17_scripts/GOT004_SCRIPT_v0.1.md, approved "go on").
Canon: books first; never name the author ("in the books"); the show is labelled when used.
"""

TITLE = "The Others"
EPISODE = "GOT004"
RECORD = "WESTEROS · RECORD 004"
VERSION = 'v1'
GAP_AFTER_HOOK = 6.0
GAP_CHAPTER = 1.8
BURN_CAPTIONS = True

N, PL, YR, NOTE, STAT, CH, TTL, IDENT, DOSSIER, FILE, END = (
    'NAME', 'PLACE', 'YEAR', 'NOTE', 'STAT', 'CHAPTER', 'TITLE', 'IDENT', 'DOSSIER', 'FILE', 'END')


def k(n):
    return f'B{(n - 1) // 10 + 1:03d}S{n:03d}'


SECTIONS = [
 ('Ha', 'Hook', None, [
  ('Beyond the Wall, in a forest of black trees and falling snow, a knight draws his sword against a thing that should not exist.', [('Beyond the', k(11), 'PUSH_IN'), ('draws his', k(11), 'PAN_LR'), ('should not', k(11), 'PULL_OUT')], []),
 ]),
 ('Hb', 'Hook', None, [
  ('It is tall and thin, pale as milk. Its armor shifts colour with every step — white as snow, then black as shadow. Its blade is a sliver of blue crystal, so thin it vanishes when you turn it edge-on.', [('It is', k(12), 'PUSH_IN'), ('blade is', k(12), 'PAN_LR')], []),
 ]),
 ('Hc', 'Hook', None, [
  ("When steel meets that crystal, the knight's sword shatters like glass.", [('When steel', k(13), 'PUSH_IN'), ("knight's sword", k(13), 'PAN_LR')], []),
 ]),
 ('Hd', 'Hook', None, [
  ('The creatures do not shout. One of them speaks, in a voice like ice cracking on a winter lake. Then they close in, laughing, sharp as icicles.', [('The creatures', k(14), 'PUSH_IN'), ('a winter', k(14), 'PAN_LR')], []),
 ]),
 ('He', 'Hook', None, [
  ('When it is over, the knight lies still in the snow.', [('When it', k(15), 'PUSH_IN'), ('lies still', k(15), 'PAN_LR')], []),
 ]),
 ('Hf', 'Hook', None, [
  ('And then — he gets back up.', [('And then', k(16), 'PUSH_IN'), ('gets back', k(16), 'PAN_LR')], []),
 ]),
 ('Hg', 'Hook', None, [
  ("For eight thousand years, Westeros has called them a children's story. A curse men snarl over dice. A tale old women tell to frighten children, and men laugh at over a cup of wine.", [('For eight', k(17), 'PUSH_IN'), ('women tell', k(17), 'PAN_LR')], []),
 ]),
 ('Hh', 'Hook', None, [
  ('But the story was never a story. It was a warning. A door that was shut, and latched, and left unguarded so long that everyone forgot it was a door at all.', [('But the', k(18), 'PUSH_IN'), ('left unguarded', k(18), 'PAN_LR')], []),
 ]),
 ('Hi', 'Hook', None, [
  ('This is the record of the Others — the dead who walk, the cold at the edge of the world, and the war that has not yet come.', [('This is', k(19), 'PULL_OUT'), ('edge of', k(19), 'PUSH_IN')], [('This is', TTL, {'kicker': 'THE MYTHIC ARCHIVES PRESENTS', 'title': 'THE OTHERS', 'sub': 'The Dead Who Walk, and the War That Has Not Yet Come'}, 0)]),
 ]),
 ('Pa', 'Prologue: The Haunted Forest', None, [
  ('The Wall is not a wall you can climb. It is a wall of ice, raised by the old powers, three hundred miles long and seven hundred feet high — so tall the men on its top look down on the treetops.', [('The Wall', k(7), 'TILT_UP'), ('seven hundred', k(7), 'PUSH_IN'), ('three hundred', 'MAP:M01', 'PUSH_IN')], [('The Wall', PL, {'place': 'THE WALL', 'sub': '300 miles long  ·  700 feet high  ·  ice'}, 3.6)]),
 ]),
 ('Pb', 'Prologue: The Haunted Forest', None, [
  ('Behind it lies the North. And beyond the North — past the ruined castles, past the riverlands, past the haunted forest where the trees do not grow straight and the snow falls even in summer — lies the country the old tales call the land of the Others.', [('Behind it', k(20), 'PAN_LR'), ('and the', k(20), 'PUSH_IN'), ('land of', k(20), 'PULL_OUT')], []),
 ]),
 ('Pc', 'Prologue: The Haunted Forest', None, [
  ('It is here, in that forest, that the story begins.', [('It is', k(21), 'PUSH_IN'), ('that the', k(21), 'PAN_LR')], []),
 ]),
 ('Pd', 'Prologue: The Haunted Forest', None, [
  ("Three men of the Night's Watch ride north of the Wall.", [('Three men', k(22), 'PAN_LR'), ('ride north', k(22), 'PUSH_IN')], []),
 ]),
 ('Pe', 'Prologue: The Haunted Forest', None, [
  ("Ser Waymar Royce, an eighteen-year-old lord's son in a cloak of sable fur. Gared, a veteran who lost both his ears to the frost long ago. And Will, a former poacher who knows the woods better than any man alive.", [('Ser Waymar', k(23), 'PUSH_IN'), ('long ago.', k(23), 'PAN_LR')], [('And Will,', N, {'name': 'WILL', 'role': 'A former poacher who knows the woods'}, 3.2)]),
 ]),
 ('Pf', 'Prologue: The Haunted Forest', None, [
  ('They are tracking a party of wildlings. Will has already seen the bodies of two of them lying in the snow, frozen and still.', [('They are', k(24), 'PUSH_IN'), ('two of', k(24), 'PAN_LR')], []),
 ]),
 ('Pg', 'Prologue: The Haunted Forest', None, [
  ('When the rangers reach the place, the bodies are gone.', [('When the', k(25), 'PUSH_IN'), ('the bodies', k(25), 'PAN_LR')], []),
 ]),
 ('Ph', 'Prologue: The Haunted Forest', None, [
  ('The air turns bitterly cold, colder than winter has any right to be. The horses sense it first, and refuse to go on, rolling their eyes and backing away.', [('The air', k(26), 'PUSH_IN'), ('first, and', k(26), 'PAN_LR')], []),
 ]),
 ('Pi', 'Prologue: The Haunted Forest', None, [
  ('Will climbs a tree to watch. From the dark between the black trunks, the Others come, making no sound at all.', [('Will climbs', k(27), 'PUSH_IN'), ('trunks, the', k(27), 'PAN_LR'), ('Will climbs', k(28), 'PUSH_IN'), ('trunks, the', k(28), 'PAN_LR')], [('the Others', N, {'name': 'THE OTHERS', 'role': 'Tall · pale · armor that shifts like light on ice'}, 3.2)]),
 ]),
 ('Pj', 'Prologue: The Haunted Forest', None, [
  ('One of them steps forward and speaks to Ser Waymar in a language no man knows. Its voice is like the cracking of ice on a winter lake.', [('One of', k(29), 'PUSH_IN'), ('Its voice', k(29), 'PAN_LR')], []),
 ]),
 ('Pk', 'Prologue: The Haunted Forest', None, [
  ('Waymar is young, and brave, and a lord of the North. He draws his steel and fights. For a moment it is almost a fair duel — a knight with a good sword against one creature with a blade of crystal.', [('Waymar is', k(30), 'PAN_LR'), ('fair duel', k(30), 'PUSH_IN')], []),
 ]),
 ('Pl', 'Prologue: The Haunted Forest', None, [
  ('Then his sword breaks apart in his hands, shattering like glass against the crystal edge.', [('Then his', k(31), 'PUSH_IN'), ('like glass', k(31), 'PAN_LR')], []),
 ]),
 ('Pm', 'Prologue: The Haunted Forest', None, [
  ('The Others close in. Their laughter is sharp as icicles.', [('The Others', k(32), 'PUSH_IN'), ('is sharp', k(32), 'PAN_LR')], []),
 ]),
 ('Pn', 'Prologue: The Haunted Forest', None, [
  ("When Will climbs down, the knight is standing over him. One of Waymar's eyes is gone. The other burns a bright, unnatural blue.", [('When Will', k(33), 'PUSH_IN'), ('eyes is', k(33), 'PAN_LR')], []),
 ]),
 ('Po', 'Prologue: The Haunted Forest', None, [
  ('Only Gared escapes south. Days later, he pays with his life for deserting the Watch. No one asks what he was running from. The forest keeps its silence, and the cold keeps what it took.', [('Only Gared', k(34), 'PAN_LR'), ('running from.', k(34), 'PUSH_IN')], [('Only Gared', N, {'name': 'GARED', 'role': 'The one who escaped south'}, 3.0)]),
 ]),
 ('Ia', 'The Long Night', 'I', [
  ('Far to the south, in Winterfell, an old woman named Nan tells the Stark children the oldest story in the North.', [('Far to', k(35), 'PUSH_IN'), ('the Stark', k(35), 'PAN_LR'), ('Winterfell', 'MAP:K03', 'PUSH_IN')], [('an old woman', N, {'name': 'OLD NAN', 'role': 'Teller of the oldest story in the North'}, 3.2)]),
 ]),
 ('Ib', 'The Long Night', None, [
  ('Once, she says, there was a winter that lasted a whole generation. Children grew up without ever seeing the sun. The seas froze. The rivers froze solid, and men walked across them. The snow fell year after year, and the cold did not lift, and the dark went on and on.', [('Once, she', k(36), 'PULL_OUT'), ('across them.', k(36), 'PUSH_IN'), ('year after', 'MAP:M02', 'PUSH_IN')], []),
 ]),
 ('Ic', 'The Long Night', None, [
  ('And in that darkness, the Others came for the first time.', [('And in', k(37), 'PUSH_IN'), ('came for', k(37), 'PAN_LR')], []),
 ]),
 ('Id', 'The Long Night', None, [
  ("'They were cold things, dead things,' she says, her voice lowered, 'that hated iron and fire and the touch of the sun, and every creature with hot blood in its veins.'", [("'They were", k(38), 'PUSH_IN'), ('touch of', k(38), 'PAN_LR')], []),
 ]),
 ('Ie', 'The Long Night', None, [
  ('They rode pale dead horses, whose hooves made no sound on the snow. Behind them came hosts of the slain — men who had died in the cold, and walked again, leading their killers south. And the swords of living men could not stop them.', [('They rode', k(39), 'PAN_LR'), ('cold, and', k(39), 'PUSH_IN'), ('could not', k(39), 'PULL_OUT')], []),
 ]),
 ('If', 'The Long Night', None, [
  ('The whole North nearly fell. The free folk were driven into the forests. The lords of the old days threw down their halls one by one, and the light went out of the world.', [('The whole', k(40), 'PULL_OUT'), ('down their', k(40), 'PUSH_IN')], []),
 ]),
 ('Ig', 'The Long Night', None, [
  ('Then one man — the last hero — set out to end it. He went to find the children of the forest, the small, secret people who had been there before men, and to learn their ancient magic, the magic that could break a winter that had lasted a generation.', [('Then one', k(41), 'PUSH_IN'), ('before men,', k(41), 'PAN_LR')], [('one man', N, {'name': 'THE LAST HERO', 'role': 'Set out to end the Long Night'}, 3.2)]),
 ]),
 ('Ih', 'The Long Night', None, [
  ('It was the hardest journey ever told. One by one, his friends died beside him. Then his horse. Then his dog, who had walked at his side through every mile of it. His sword froze so hard in his hand that it snapped. And the Others followed his trail through the snow, with packs of pale white spiders as big as hounds, swarming over the ground where he had passed.', [('It was', k(42), 'PAN_LR'), ('snapped. And', k(42), 'PUSH_IN'), ('It was', k(43), 'PUSH_IN'), ('snapped. And', k(43), 'PAN_LR')], []),
 ]),
 ('Ii', 'The Long Night', None, [
  ('In the end, the last hero fought with a blade of dragonsteel, the magic steel of the old days. The darkness broke. And at the edge of the world, men raised a wall of ice, tall beyond imagining, to hold the cold behind it.', [('In the', k(44), 'PUSH_IN'), ('of the', k(44), 'PAN_LR'), ('beyond imagining', k(44), 'PULL_OUT')], []),
 ]),
 ('Ij', 'The Long Night', None, [
  ('That wall is the Wall. And for eight thousand years, it has held.', [('That wall', k(7), 'PUSH_IN'), ('eight thousand', k(7), 'PAN_LR')], []),
 ]),
 ('IIa', 'The Forgetting', 'II', [
  ("For eight thousand years, the black-cloaked brothers of the Night's Watch have stood on the Wall, sworn to be 'the shield that guards the realms of men.'", [('For eight', k(45), 'PUSH_IN'), ('sworn to', k(45), 'PAN_LR'), ('the shield', 'MAP:M01', 'PUSH_IN')], [('the black-cloaked', N, {'name': "THE NIGHT'S WATCH", 'role': 'Sworn to be the shield that guards the realms of men'}, 3.4)]),
 ]),
 ('IIb', 'The Forgetting', None, [
  ('It is the oldest and most honoured duty in the North. And over the centuries, the duty has become a ritual.', [('It is', k(46), 'PUSH_IN'), ('over the', k(46), 'PAN_LR')], []),
 ]),
 ('IIc', 'The Forgetting', None, [
  ('The Watch has forgotten what it was sworn to guard against.', [('The Watch', k(47), 'PUSH_IN'), ('was sworn', k(47), 'PAN_LR')], []),
 ]),
 ('IId', 'The Forgetting', None, [
  ('It hunts wildlings now, and fights the free folk over the borders of the Gift. It fills its ranks with thieves, exiles, broken men and bastards who have nowhere else to go. The great lords send their sons, and the brothers grow old on the Wall, and the reason they are there turns into a line in an oath nobody thinks about anymore.', [('It hunts', k(48), 'PUSH_IN'), ('sons, and', k(48), 'PAN_LR'), ('the Gift', 'MAP:K06', 'PUSH_IN')], []),
 ]),
 ('IIe', 'The Forgetting', None, [
  ("In the south, 'the Others take you' has become nothing more than a curse. Men snarl it over a roll of dice. Children laugh at it. It is a story, and stories do not hurt anyone.", [('In the', k(49), 'PUSH_IN'), ('dice. Children', k(49), 'PAN_LR')], []),
 ]),
 ('IIf', 'The Forgetting', None, [
  ('Even in Winterfell, the young lords laugh at the idea.', [('Even in', k(50), 'PUSH_IN'), ('laugh at', k(50), 'PAN_LR')], []),
 ]),
 ('IIg', 'The Forgetting', None, [
  ("'The Others are as dead as the children of the forest,' one of them says. 'Gone eight thousand years. The maester will tell you they never lived at all.'", [("'The Others", k(51), 'PUSH_IN'), ('thousand years.', k(51), 'PAN_LR')], []),
 ]),
 ('IIh', 'The Forgetting', None, [
  ('Far beyond the Wall, in the frozen wood, a wildling named Craster keeps many wives and many daughters, but no sons. When a son is born, Craster carries him into the woods alone, at night, and comes back alone, and says nothing.', [('Far beyond', k(52), 'PUSH_IN'), ('born, Craster', k(52), 'PAN_LR'), ('comes back', k(52), 'PULL_OUT')], [('a wildling', N, {'name': 'CRASTER', 'role': 'Keeps many wives and daughters, but no sons'}, 3.2)]),
 ]),
 ('IIi', 'The Forgetting', None, [
  ('The Watch shelters under his roof through the hard winters, and does not ask why. The brothers do not want to know. Because knowing what waits beyond the treeline means admitting that the Wall was built for something real — something that did not simply ride away and vanish into a tale.', [('The Watch', k(53), 'PUSH_IN'), ('that the', k(53), 'PAN_LR'), ('treeline', 'MAP:K04', 'PUSH_IN')], []),
 ]),
 ('CAa', 'Subscribe', None, [
  ('Before the dead walk into Castle Black: if you want the story of Westeros told the way it was written — the people, the places, and the small details that make a world feel real — subscribe to the Mythic Archives. The archive is always open.', [('Before the', k(9), 'PUSH_IN'), ('small details', k(9), 'PAN_LR'), ('make a world', k(9), 'PULL_OUT')], []),
 ]),
 ('CAb', 'Subscribe', None, [
  ('Now, the dead walk.', [('Now, the', k(54), 'PUSH_IN')], []),
 ]),
 ('IIIa', 'The Dead Walk', 'III', [
  ("Benjen Stark, First Ranger of the Night's Watch, rides north into the haunted forest with a small party of men. And he does not come back.", [('Benjen Stark,', k(55), 'PAN_LR'), ('a small', k(55), 'PUSH_IN'), ('come back', k(55), 'PULL_OUT')], [('Benjen Stark', N, {'name': 'BENJEN STARK', 'role': "First Ranger of the Night's Watch"}, 3.2)]),
 ]),
 ('IIIb', 'The Dead Walk', None, [
  ('The Watch searches for him for weeks. They find his tracks. They find his horse. They do not find him.', [('The Watch', k(56), 'PUSH_IN'), ('find his', k(56), 'PAN_LR')], []),
 ]),
 ('IIIc', 'The Dead Walk', None, [
  ("Months later, in the woods just beyond the Wall, Jon Snow's white direwolf, Ghost, finds two of Benjen's men. They have been there a long time. The wolves have not touched them.", [('Months later,', k(57), 'PUSH_IN'), ('They have', k(57), 'PAN_LR')], [("Jon Snow's", N, {'name': 'GHOST', 'role': "Jon's white direwolf"}, 3.0)]),
 ]),
 ('IIId', 'The Dead Walk', None, [
  ("The brothers carry them back to Castle Black, and lay them out in the Lord Commander's tower, and wait through the night.", [('The brothers', k(58), 'PUSH_IN'), ('the Lord', k(58), 'PAN_LR'), ('through the night', 'MAP:K05', 'PUSH_IN')], []),
 ]),
 ('IIIe', 'The Dead Walk', None, [
  ('They do not smell of death.', [('They do', k(59), 'PUSH_IN'), ('smell of', k(59), 'PAN_LR')], [('They do not', N, {'name': 'THE WIGHTS', 'role': 'Black hands · blue eyes · no smell of death'}, 3.2)]),
 ]),
 ('IIIf', 'The Dead Walk', None, [
  ('A dead thing has a smell. It has a weight, a stillness, a way of settling. These two men have none of it. Their hands are black, as if dipped in ink. Their eyes are a bright, unnatural blue, bright as a frozen lake under a moon.', [('A dead', k(60), 'PUSH_IN'), ('if dipped', k(60), 'PAN_LR')], []),
 ]),
 ('IIIg', 'The Dead Walk', None, [
  ("That night, Benjen's nephew Jon wakes to find Ghost clawing at his door, urgent and silent, and knows something is wrong. In the tower, one of the dead men is moving.", [('That night,', k(61), 'PUSH_IN'), ('something is', k(61), 'PAN_LR')], []),
 ]),
 ('IIIh', 'The Dead Walk', None, [
  ('A sword does not stop it. A blade passes through it, and it keeps coming, heedless of the wound.', [('A sword', k(62), 'PUSH_IN'), ('and it', k(62), 'PAN_LR')], []),
 ]),
 ('IIIi', 'The Dead Walk', None, [
  ("Jon grabs a burning lamp and hurls it. The dead man is consumed by the flames, and does not rise again. Jon's hand is injured by the fire, but the Lord Commander is alive.", [('Jon grabs', k(63), 'PUSH_IN'), ("again. Jon's", k(63), 'PAN_LR')], []),
 ]),
 ('IIIj', 'The Dead Walk', None, [
  ("Lord Commander Mormont gives Jon his family's Valyrian steel sword, Longclaw, its pommel recarved as a wolf's head with garnet eyes. And the Watch learns a lesson that will shape everything after it.", [('Lord Commander', k(64), 'PUSH_IN'), ('garnet eyes.', k(64), 'PAN_LR')], [('Longclaw', N, {'name': 'LONGCLAW', 'role': "A Valyrian steel sword, pommel recarved as a wolf's head"}, 3.2)]),
 ]),
 ('IIIk', 'The Dead Walk', None, [
  ('You do not cut the dead. You do not reason with them. You do not turn your back.', [('You do', k(10), 'PUSH_IN'), ('with them.', k(10), 'PAN_LR')], []),
 ]),
 ('IIIl', 'The Dead Walk', None, [
  ('You bring fire against them.', [('You bring', k(65), 'PUSH_IN'), ('against them.', k(65), 'PAN_LR')], []),
 ]),
 ('IVa', 'Three Blasts', 'IV', [
  ('The Watch decides to go north — to find the Others, to find Benjen, and to find out what is happening beyond the treeline.', [('The Watch', k(66), 'PAN_LR'), ('and to', k(66), 'PUSH_IN'), ('beyond the', k(66), 'PULL_OUT')], []),
 ]),
 ('IVb', 'Three Blasts', None, [
  ('Lord Commander Mormont leads three hundred brothers into the wild — the greatest ranging in a century. They push deep into the haunted forest, through the snow and the black trees, until they come to an ancient ring fort of earth and stone, older than any man living, and older than the stories that tell of it. The brothers call it the Fist of the First Men.', [('Lord Commander', k(67), 'PUSH_IN'), ('earth and', k(67), 'PAN_LR'), ('older than', k(67), 'PULL_OUT')], [('the Fist', PL, {'place': 'THE FIST OF THE FIRST MEN', 'sub': 'An ancient ring fort, older than any man'}, 3.4)]),
 ]),
 ('IVc', 'Three Blasts', None, [
  ("There, Jon finds a buried cache of black dragonglass, wrapped in an old ranger's cloak, hidden in the ground for reasons no one can say. He gives a dagger of it to his friend Samwell Tarly — the most frightened brother at the Wall, a fat, gentle boy who has never won a fight in his life, and who should not have been on the Wall at all.", [('There, Jon', k(68), 'PUSH_IN'), ('brother at', k(68), 'PAN_LR'), ('Samwell Tarly', 'MAP:M03', 'PUSH_IN')], [('Samwell Tarly', N, {'name': 'SAMWELL TARLY', 'role': 'The most frightened brother at the Wall'}, 3.2)]),
 ]),
 ('IVd', 'Three Blasts', None, [
  ('Then the snow begins to fall. And it does not stop.', [('Then the', k(69), 'PUSH_IN'), ('And it', k(69), 'PAN_LR')], []),
 ]),
 ('IVe', 'Three Blasts', None, [
  ('One night, a horn sounds from the dark. Once.', [('One night,', k(70), 'PUSH_IN'), ('from the', k(70), 'PAN_LR')], []),
 ]),
 ('IVf', 'Three Blasts', None, [
  ('Then again. Twice.', [('Then again.', k(71), 'PULL_OUT')], []),
 ]),
 ('IVg', 'Three Blasts', None, [
  ('And a third time.', [('And a', k(72), 'PUSH_IN')], []),
 ]),
 ('IVh', 'Three Blasts', None, [
  ("One blast means rangers returning. Two means wildlings. The brothers know the signals as well as their own names. Sam stands shaking in the snow, his breath pluming white, and whispers the rule every boy of the Watch was taught. 'They never blow three. Not for hundreds and thousands of years.'", [('One blast', k(73), 'PUSH_IN'), ('whispers the', k(73), 'PAN_LR'), ('hundreds and', k(73), 'PULL_OUT')], []),
 ]),
 ('IVi', 'Three Blasts', None, [
  ('Three long blasts mean the Others.', [('Three long', k(74), 'PUSH_IN'), ('mean the', k(74), 'PAN_LR'), ('the Others', 'MAP:M04', 'PUSH_IN')], []),
 ]),
 ('IVj', 'Three Blasts', None, [
  ('Out of the storm, the dead climb the hill. They come on without shouting, without hurry. Fire holds them back for a while — the flames bite at them, and they fall back, and come on again. Not long enough. The brothers break and run, and the cold follows them south through the trees, and the horn does not sound again.', [('Out of', k(75), 'PUSH_IN'), ('again. Not', k(75), 'PAN_LR'), ('does not', k(75), 'PULL_OUT')], []),
 ]),
 ('Va', 'Sam the Slayer', 'V', [
  ('About fifty brothers escape through the haunted forest, a ragged line of men stumbling south through the snow. Sam is too exhausted to walk, so a huge, gentle ranger named Small Paul hoists him onto his back and carries him, slogging through the drifts, and does not put him down.', [('About fifty', k(76), 'PAN_LR'), ('Small Paul', k(76), 'PUSH_IN'), ('carries him', k(76), 'PULL_OUT')], []),
 ]),
 ('Vb', 'Sam the Slayer', None, [
  ('Then the cold arrives — not the cold of the winter, but a cold that settles in the bones and stops the heart.', [('Then the', k(77), 'PUSH_IN'), ('cold that', k(77), 'PAN_LR')], []),
 ]),
 ('Vc', 'Sam the Slayer', None, [
  ('An Other rides out of the trees, on a dead horse. It strikes down Small Paul with a single blow of its crystal sword, and comes on, riding through the snow toward the boy on the ground.', [('An Other', k(78), 'PUSH_IN'), ('crystal sword,', k(78), 'PAN_LR'), ('toward the', k(78), 'PULL_OUT')], [('An Other', N, {'name': 'THE OTHERS', 'role': 'Riding out of the trees, on a dead horse'}, 3.2)]),
 ]),
 ('Vd', 'Sam the Slayer', None, [
  ('Sam, who has never won a fight in his life, reaches into his cloak, pulls out the black dragonglass dagger, and stabs.', [('Sam, who', k(79), 'PUSH_IN'), ('cloak, pulls', k(79), 'PAN_LR')], [('Sam, who', N, {'name': 'SAM THE SLAYER', 'role': 'A frightened boy with a black dagger'}, 3.2)]),
 ]),
 ('Ve', 'Sam the Slayer', None, [
  ("There is a sound like ice cracking beneath a man's foot. Pale blue blood hisses and steams around the blade, and the air fills with a smell like cold metal.", [('There is', k(80), 'PUSH_IN'), ('the blade,', k(80), 'PAN_LR')], []),
 ]),
 ('Vf', 'Sam the Slayer', None, [
  ("The Other's armor runs down its body like water. Its flesh dissolves into white mist. Beneath it are bones like milk glass, and they melt too, until there is nothing left.", [("The Other's", k(81), 'PUSH_IN'), ('bones like', k(81), 'PAN_LR')], []),
 ]),
 ('Vg', 'Sam the Slayer', None, [
  ('In twenty heartbeats, only the dagger is left, standing in the snow, steaming as if it were alive.', [('In twenty', k(82), 'PUSH_IN'), ('the snow,', k(82), 'PAN_LR')], []),
 ]),
 ('Vh', 'Sam the Slayer', None, [
  ('The brothers who see it call him Sam the Slayer, half as a joke, half in awe. Sam only shakes his head, and says what he believes.', [('The brothers', k(83), 'PUSH_IN'), ('awe. Sam', k(83), 'PAN_LR')], []),
 ]),
 ('Vi', 'Sam the Slayer', None, [
  ("'It was the dragonglass that slew it. Not me. The dragonglass.'", [("'It was", k(84), 'PUSH_IN'), ('it. Not', k(84), 'PAN_LR'), ('dragonglass', 'MAP:K01', 'PUSH_IN')], [('It was', NOTE, {'head': 'IN THE BOOKS', 'body': '"It was the dragonglass that slew it. Not me. The dragonglass."'}, 4.2)]),
 ]),
 ('Vj', 'Sam the Slayer', None, [
  ('But the men who were there do not forget it. A frightened boy, a black dagger, and a dead thing that should not have died — and did. The lesson travels back to the Wall faster than the survivors: fire holds them, steel does not, and dragonglass kills them.', [('But the', k(85), 'PULL_OUT'), ('lesson travels', k(85), 'PUSH_IN'), ('fire holds', k(85), 'TILT_UP')], []),
 ]),
 ('VIa', 'What They Are', 'VI', [
  ('So what, exactly, are the Others?', [('So what,', k(86), 'PUSH_IN'), ('are the', k(86), 'PAN_LR')], [('the Others', N, {'name': 'THE OTHERS', 'role': 'Not dead. A different sort of life.'}, 3.2)]),
 ]),
 ('VIb', 'What They Are', None, [
  ('They are not the shambling, mindless things the tales make them out to be. They are tall and gaunt and pale, with smooth, flawless skin like polished bone — not the rot of a corpse, but the cold of something that was never warm. Their armor shifts colour as they move — white as snow, then black as shadow, then a blue so deep it seems to drink the light. Their swords are blue crystal, so thin they vanish when turned edge-on.', [('They are', k(87), 'PUSH_IN'), ('they move', k(87), 'PAN_LR'), ('drink the', k(87), 'PULL_OUT')], []),
 ]),
 ('VIc', 'What They Are', None, [
  ('They ride dead horses, whose hooves make no sound. They speak, in a language no man knows, in a voice like ice cracking on a winter lake. And they laugh.', [('They ride', k(88), 'PUSH_IN'), ('a voice', k(88), 'PAN_LR'), ('winter lake', k(88), 'PULL_OUT')], []),
 ]),
 ('VId', 'What They Are', None, [
  ('They are not dead. The old descriptions are careful about this. They are strange and beautiful, made of ice — a different sort of life. Inhuman, elegant, dangerous. Not a horde of walking corpses. A people. An ancient, patient, terrible people.', [('They are', k(89), 'PAN_LR'), ('life. Inhuman,', k(89), 'PUSH_IN'), ('ancient, patient', k(89), 'PULL_OUT')], []),
 ]),
 ('VIe', 'What They Are', None, [
  ('And they are not mindless. They choose. They duel a man before they kill him. They speak. They ride, and they hunt, and they know the forest as only the free folk know it, and better. The dead that follow them are tools, and the Others are the hand that wields them.', [('And they', k(90), 'PUSH_IN'), ('folk know', k(90), 'PAN_LR'), ('the hand', k(90), 'PULL_OUT')], []),
 ]),
 ('VIf', 'What They Are', None, [
  ('They hate fire. Fire dismays them, drives them back. Dragonglass — obsidian, the black volcanic glass of the old lands — destroys them outright, dissolving them back into mist. The ancient tales speak of dragonsteel, the magic steel of the old Valyrian lords, and of whether it too can kill one. The Watch would very much like to know the answer to that.', [('They hate', k(91), 'PUSH_IN'), ('steel of', k(91), 'PAN_LR'), ('answer to', k(91), 'PULL_OUT')], [('They hate', NOTE, {'head': 'IN THE BOOKS', 'body': 'Fire dismays them. Dragonglass destroys them outright.'}, 4.2)]),
 ]),
 ('VIg', 'What They Are', None, [
  ('And here is the part the tales never quite say.', [('And here', k(92), 'PUSH_IN'), ('tales never', k(92), 'PAN_LR')], []),
 ]),
 ('VIh', 'What They Are', None, [
  ('No one in the realm knows where the Others came from. No one knows what they want. They came once, in the Long Night, and they were turned back — or perhaps they simply went away, and the Wall was raised behind them, and the snow covered their tracks.', [('No one', k(93), 'PUSH_IN'), ('— or', k(93), 'PAN_LR'), ('the Wall', 'MAP:K02', 'PUSH_IN')], []),
 ]),
 ('VIi', 'What They Are', None, [
  ('For eight thousand years there has been no word from beyond the Wall, and no one has thought to ask one.', [('For eight', k(94), 'PULL_OUT'), ('Wall, and', k(94), 'PUSH_IN')], []),
 ]),
 ('VIj', 'What They Are', None, [
  ('The Others have not forgotten. They have simply been waiting.', [('The Others', k(95), 'PUSH_IN'), ('have simply', k(95), 'PAN_LR')], []),
 ]),
 ('VIIa', 'The Wall Holds', 'VII', [
  ("In the last book, Jon Snow is Lord Commander of the Night's Watch. And against the will of his own brothers, against the oath and the older men who say the Wall is not the place for politics, he lets thousands of wildlings through the gates.", [('In the', k(96), 'PUSH_IN'), ('men who', k(96), 'PAN_LR'), ('lets thousands', k(96), 'PULL_OUT')], [('Jon Snow', N, {'name': 'JON SNOW', 'role': "Lord Commander of the Night's Watch"}, 3.2)]),
 ]),
 ('VIIb', 'The Wall Holds', None, [
  ('It is a hard, desperate, hated choice. Because every living person left out beyond the Wall is one more soldier for the dead — one more pair of hands for the cold to turn.', [('It is', k(97), 'PAN_LR'), ('for the', k(97), 'PUSH_IN')], []),
 ]),
 ('VIIc', 'The Wall Holds', None, [
  ('Far to the east, on the coast at Hardhome, desperate letters reach Castle Black. The wildlings there are not fighting the cold, and not fighting the Watch. They are running from it. Dead things in the woods. Dead things in the water. The words come out in a hurried, terrible hand, and they do not make sense, and then they make the only kind of sense there is.', [('Far to', k(98), 'PUSH_IN'), ('the water.', k(98), 'PAN_LR'), ('Hardhome', 'MAP:M05', 'PUSH_IN')], [('Hardhome', PL, {'place': 'HARDHOME', 'sub': 'The east coast, where the letters come'}, 3.4)]),
 ]),
 ('VIId', 'The Wall Holds', None, [
  ('And behind the Wall, in the deep caves beneath a weirwood tree, a ranger with cold black hands guides a boy who cannot walk, through the dark and the roots. The old powers are waking. The dead are stirring. The things that were forgotten are remembering that they were never gone.', [('And behind', k(99), 'PUSH_IN'), ('The old', k(99), 'PAN_LR')], []),
 ]),
 ('VIIe', 'The Wall Holds', None, [
  ('The words of House Stark have always sounded like a motto. Winter is coming.', [('The words', k(100), 'PUSH_IN'), ('like a', k(100), 'PAN_LR')], [('Winter is', NOTE, {'head': 'THE MOTTO', 'body': '"Winter is coming" - a motto, heard as a countdown.'}, 4.2)]),
 ]),
 ('VIIf', 'The Wall Holds', None, [
  ('But heard now, in the snow beyond the Wall, with the cold closing in and the horns going silent, they sound less like a motto than a countdown.', [], []),
 ]),
 ('VIIg', 'The Wall Holds', None, [
  ('The Long Night fell once, and the world nearly ended. It has not fallen again. Not yet.', [], []),
 ]),
 ('VIIh', 'The Wall Holds', None, [
  ('The Others are still out there, in the black forest and the falling snow, exactly where they have always been. Watching the Wall. Waiting for the moment the cold comes again.', [], []),
 ]),
 ('CBa', 'Outro', None, [
  ('So — what do the Others want? Mindless monsters bringing an endless winter? Or an ancient people, older than the Wall, with reasons of their own, who have simply been patient?', [], [('So', NOTE, {'head': 'THE QUESTION', 'body': 'What do the Others want? Mindless monsters, or an ancient patient people?'}, 4.4)]),
 ]),
 ('CBb', 'Outro', None, [
  ("Tell us what you think in the comments. If this record stayed with you, give the video a like, and subscribe to the Mythic Archives. Next, we climb the Wall, to the sworn brothers of the Night's Watch. The archive is always open.", [], [('Tell us', END, {'kicker': 'WATCH NEXT', 'title': "THE NIGHT'S WATCH", 'brand': 'A MYTHIC ARCHIVES PRODUCTION', 'sub': 'Sworn brothers of the Wall  ·  coming to the archive', 'q': 'WHAT DO THE OTHERS WANT?', 'q_at': 'what you think', 'comment_at': 'comments', 'like_at': 'like', 'sub_at': 'subscribe'}, 0)]),
 ]),
]
# ---- end SECTIONS (everything above this line from "SECTIONS = [" is generated)

CLIPS = [('c01', ['Ha', 'Hb', 'Hc', 'Hd', 'He', 'Hf', 'Hg', 'Hh', 'Hi', 'Pa']), ('c02', ['Pb', 'Pc', 'Pd', 'Pe', 'Pf', 'Pg', 'Ph', 'Pi', 'Pj', 'Pk', 'Pl']),
         ('c03', ['Pm', 'Pn', 'Po', 'Ia', 'Ib', 'Ic', 'Id', 'Ie', 'If']), ('c04', ['Ig', 'Ih', 'Ii', 'Ij', 'IIa', 'IIb', 'IIc']),
         ('c05', ['IId', 'IIe', 'IIf', 'IIg', 'IIh', 'IIi']), ('c06', ['CAa', 'CAb', 'IIIa', 'IIIb', 'IIIc', 'IIId', 'IIIe', 'IIIf', 'IIIg', 'IIIh', 'IIIi']),
         ('c07', ['IIIj', 'IIIk', 'IIIl', 'IVa', 'IVb', 'IVc', 'IVd', 'IVe', 'IVf', 'IVg']), ('c08', ['IVh', 'IVi', 'IVj', 'Va', 'Vb', 'Vc', 'Vd']),
         ('c10', ['Ve', 'Vf', 'Vg', 'Vh', 'Vi', 'Vj', 'VIa', 'VIb', 'VIc']), ('c11', ['VIIa', 'VIIb', 'VIIc', 'VIId', 'VIIe', 'VIIf', 'VIIg']),
         ('c12', ['VIIh', 'CBa', 'CBb']), ('c13', ['VId', 'VIe', 'VIf', 'VIg', 'VIh', 'VIi', 'VIj'])]

IDENT_SHOT = (k(7), "PUSH_IN", {"title": "THE MYTHIC ARCHIVES", "tag": "WESTEROS  •  ARRAKIS  •  MIDDLE-EARTH",
                                "sub": "A MYTHIC ARCHIVES PRODUCTION  ·  WESTEROS  ·  RECORD 004"})
END_HOLD = 6.0
MAPS = {  # code-animated maps (M) and mockups (K): tools/got004_maps.py -> 19_batches/GOT004/maps/
    'MAP:M01': 'GOT004_M01_wall_and_north.mp4',
    'MAP:M02': 'GOT004_M02_the_long_night.mp4',
    'MAP:M03': 'GOT004_M03_great_ranging.mp4',
    'MAP:M04': 'GOT004_M04_three_blast_horn.mp4',
    'MAP:M05': 'GOT004_M05_hardhome_east.mp4',
    'MAP:K01': 'GOT004_K01_slayer_ledger.mp4',
    'MAP:K02': 'GOT004_K02_weapons_that_kill.mp4',
    'MAP:K03': 'GOT004_K03_old_nans_tale.mp4',
    'MAP:K04': 'GOT004_K04_ranger_log.mp4',
    'MAP:K05': 'GOT004_K05_watch_oath.mp4',
    'MAP:K06': 'GOT004_K06_great_houses.mp4',
}

PROLOGUE = '0:00 Prologue: The Haunted Forest'
SPECIAL_PAUSE = {
    'and then, he gets back up.': 1.2, 'that wall is the wall. and for eight thousand years, it has held.': 1.4,
    'you burn them.': 1.4, 'three long blasts mean the others.': 1.4, 'it was the dragonglass that slew it.': 1.2,
    'the others have not forgotten. they have simply been waiting.': 1.6, 'winter is coming.': 1.4,
    'the archive is always open.': 1.2, 'now, the dead walk.': 1.0,
    'the cold keeps what it took.': 1.4, 'and the light went out of the world.': 1.5,
    'that wall is the wall.': 1.4, 'the duty has become a ritual.': 1.3,
    'it is a story, and stories do not hurt anyone.': 1.2, 'something that did not simply ride away and vanish into a tale.': 1.5,
    'they do not find him.': 1.3, 'the cold follows them south through the trees.': 1.4,
    'and does not rise again.': 1.3, 'and the horn does not sound again.': 1.5,
    'dissolving them back into mist.': 1.3, 'and they laugh.': 1.4,
    'they have simply been waiting.': 1.8, 'the war that has not yet come.': 1.6,
}

SENT_PAUSE = 2.0


def narration(section):
    return " ".join(l[0] for l in section[3])


# ---- music: Kevin MacLeod (incompetech.com), CC BY 4.0. One palette per chapter; a chapter longer than its
# first track continues on the next track of its palette at the nearest subsection boundary that fits.
TRACK_LEN = {'Lost_Frontier': 265, 'Deliberate_Thought': 177, 'Teller_of_the_Tales': 212, 'Lord_of_the_Land': 186,
             'Crusade': 199, 'Angevin': 281, 'Virtutes_Instrumenti': 262, 'Dark_Times': 184, 'Oppressive_Gloom': 199,
             'Despair_and_Triumph': 286, 'Mysterioso_March': 168, 'Private_Reflection': 91, 'Night_Vigil': 288,
             'Sovereign': 372, 'The_Pyre': 233, 'Lightless_Dawn': 380, 'Long_Note_Two': 462, 'Unwritten_Return': 309,
             'Interloper': 263, 'Phantasm': 219, 'Ossuary_6_Air': 250, 'Crypto': 204, 'Impact_Lento': 240}
PALETTE = {
    'H': ['Lost_Frontier', 'Oppressive_Gloom'],
    'P': ['Teller_of_the_Tales', 'Lightless_Dawn'],
    'I': ['Oppressive_Gloom', 'Despair_and_Triumph'],
    'II': ['Virtutes_Instrumenti', 'Teller_of_the_Tales'],
    'III': ['Dark_Times', 'Interloper'],
    'IV': ['Night_Vigil', 'Mysterioso_March'],
    'V': ['Despair_and_Triumph', 'The_Pyre', 'Long_Note_Two'],
    'VI': ['Angevin', 'Unwritten_Return', 'Phantasm'],
    'VII': ['Sovereign', 'Ossuary_6_Air', 'Crypto'],
}


def music_edl(S, total, ident, phrase_after, phrase_end):
    def cue(cid, name, track, start, end, offset, fade_in=1.5, fade_out=2.5, gain_db=0, **kw):
        return dict(cue=cid, name=name, track=track, start=round(start, 2), end=round(end, 2), offset=offset,
                    fade_in=fade_in, fade_out=fade_out, gain_db=gain_db, **kw)
    order = [s[0] for s in SECTIONS]
    chap = {}            # chapter -> [timeline sids]
    for s in SECTIONS:
        sec = s[0] if s[0] in ('H', 'CA', 'CB') else s[0][:-1]
        chap.setdefault(sec, []).append(s[0])
    nxt = {sec: S[sids[-1]]['end'] for sec, sids in chap.items()}
    cues = [cue('M1', 'The Cold (hook)', 'Lost_Frontier', 0.0, ident[0] + 1.2, 0.0, fade_in=0.0, gain_db=-2, hp=110),
            cue('M2', 'Archive (ident)', 'Deliberate_Thought', ident[0] - 1.2, S['Pa']['start'] + 2.0, 30.0,
                fade_in=1.2, gain_db=-1)]
    n = 3
    for sec in ['P', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII']:
        sids = chap[sec]
        bounds = [S[x]['gap_start'] for x in sids[1:]]
        start = S[sids[0]]['gap_start'] - 0.4
        end_all = nxt[sec] + 0.6
        for ti, tr in enumerate(PALETTE[sec]):
            room = TRACK_LEN[tr] - 4.0
            last = ti == len(PALETTE[sec]) - 1
            if end_all - start <= room or last:
                cues.append(cue(f'M{n}', f'{sec} ({tr})', tr, start, min(end_all, start + room), 0.0)); n += 1
                break
            fit = [b for b in bounds if start + 20 < b <= start + room]
            stop = fit[-1] if fit else start + room
            cues.append(cue(f'M{n}', f'{sec} ({tr})', tr, start, stop + 1.0, 0.0)); n += 1
            start = stop - 1.0
        if sec == 'II':
            cues.append(cue('M2b', 'Subscribe (archive theme)', 'Deliberate_Thought', S['CAa']['gap_start'] - 0.2,
                            S['IIIa']['gap_start'] + 0.8, 30.0, fade_in=1.0, fade_out=2.0, gain_db=-1))
    cues.append(cue('M99', 'Outro (archive theme)', 'Deliberate_Thought', S['CBa']['gap_start'] - 0.6, total, 30.0,
                    fade_in=2.0, fade_out=3.0, gain_db=-2))
    # ---- SFX layer: synthesised, anchored to the narration for impact moments
    def sfxev(kind, anchor, dur=1.4, level_db=-22, note=''):
        st = phrase_after(anchor, 0.0)
        return dict(type=kind, start=round(st, 2), end=round(st + dur, 2), level_db=level_db, note=note)
    sfx = [
        dict(type='wind', start=0.0, end=22.0, level_db=-38, note='low wind under the hook (the cold beyond the Wall)'),
        sfxev('icecrack', 'shatters like glass', 1.0, -16, 'the knight blade shatters'),
        sfxev('crystal', 'a thing that should not exist', 1.6, -20, 'the Other reveals'),
        sfxev('boom', 'the dead walk', 1.8, -18, 'the dead walk into Castle Black'),
        sfxev('horn', 'three long blasts mean the others', 2.0, -18, 'the three-blast horn'),
        sfxev('dissolve', 'dissolving them back into mist', 2.2, -20, 'the Other dissolves'),
        sfxev('crystal', 'and they laugh', 1.4, -22, 'the Others laugh'),
        sfxev('boom', 'winter is coming', 2.0, -17, 'the Stark motto as a countdown'),
        sfxev('icecrack', 'the cold follows them south', 1.2, -20, 'the cold pursues'),
        sfxev('horn', 'the archive is always open', 2.2, -18, 'the outro horn'),
    ]
    return dict(episode='GOT004', timeline=f'voice-17 VO, programme {total} s', bed_lufs=-23.0,
                notes='start/end = programme seconds; offset = seconds into the source track. Kevin MacLeod '
                      '(incompetech.com), CC BY 4.0. Provisional palette; the CI mix check validates it.',
                cues=cues, sfx=sfx, silences=[])
