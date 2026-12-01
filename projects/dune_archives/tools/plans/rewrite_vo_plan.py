#!/usr/bin/env python3
"""Rewrite GOT004 narration for a stronger hook and dopamine-driven arc.
Emits 20_voiceover/GOT004/GOT004_vo_plan.json with the SAME subsection structure
(ids + counts) as v0.1 so the CLIPS partition, shot plan and graphics anchors stay
compatible, but every line is rewritten for grip, escalation and payoff.

Keep the factual backbone (The Others: the dead who walk, the cold, the war not yet
come) but restructure the hook to cold-open on the most shocking image, promise a
reveal, escalate stakes each chapter, deliver the Sam-the-Slayer dopamine hit, reframe
what they are, and end on a teasing countdown + CTA.
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]

# subsection id -> list of sentences (rewritten narration).
# Order and ids match v0.1 so CLIPS / shot plan / GFX anchors resolve.
SUBS = {
    # ---------------- H: Hook (cold open on the shocking image, promise the reveal)
    'Ha': ["Beyond the Wall, in a forest of black trees and falling snow, a knight draws his sword against a thing that should not exist."],
    'Hb': ["It is tall and thin, pale as milk. Its armor shifts colour with every step — white as snow, then black as shadow. Its blade is a sliver of blue crystal, so thin it vanishes when you turn it edge-on."],
    'Hc': ["When steel meets that crystal, the knight's sword shatters like glass."],
    'Hd': ["The creatures do not shout. One of them speaks, in a voice like ice cracking on a winter lake. Then they close in, laughing, sharp as icicles."],
    'He': ["When it is over, the knight lies still in the snow."],
    'Hf': ["And then — he gets back up."],
    'Hg': ["For eight thousand years, Westeros has called them a children's story. A curse men snarl over dice. A tale old women tell to frighten children, and men laugh at over a cup of wine."],
    'Hh': ["But the story was never a story. It was a warning. A door that was shut, and latched, and left unguarded so long that everyone forgot it was a door at all."],
    'Hi': ["This is the record of the Others — the dead who walk, the cold at the edge of the world, and the war that has not yet come."],
    # ---------------- P: Prologue: The Haunted Forest
    'Pa': ["The Wall is not a wall you can climb. It is a wall of ice, raised by the old powers, three hundred miles long and seven hundred feet high — so tall the men on its top look down on the treetops."],
    'Pb': ["Behind it lies the North. And beyond the North — past the ruined castles, past the riverlands, past the haunted forest where the trees do not grow straight and the snow falls even in summer — lies the country the old tales call the land of the Others."],
    'Pc': ["It is here, in that forest, that the story begins."],
    'Pd': ["Three men of the Night's Watch ride north of the Wall."],
    'Pe': ["Ser Waymar Royce, an eighteen-year-old lord's son in a cloak of sable fur. Gared, a veteran who lost both his ears to the frost long ago. And Will, a former poacher who knows the woods better than any man alive."],
    'Pf': ["They are tracking a party of wildlings. Will has already seen the bodies of two of them lying in the snow, frozen and still."],
    'Pg': ["When the rangers reach the place, the bodies are gone."],
    'Ph': ["The air turns bitterly cold, colder than winter has any right to be. The horses sense it first, and refuse to go on, rolling their eyes and backing away."],
    'Pi': ["Will climbs a tree to watch. From the dark between the black trunks, the Others come, making no sound at all."],
    'Pj': ["One of them steps forward and speaks to Ser Waymar in a language no man knows. Its voice is like the cracking of ice on a winter lake."],
    'Pk': ["Waymar is young, and brave, and a lord of the North. He draws his steel and fights. For a moment it is almost a fair duel — a knight with a good sword against one creature with a blade of crystal."],
    'Pl': ["Then his sword breaks apart in his hands, shattering like glass against the crystal edge."],
    'Pm': ["The Others close in. Their laughter is sharp as icicles."],
    'Pn': ["When Will climbs down, the knight is standing over him. One of Waymar's eyes is gone. The other burns a bright, unnatural blue."],
    'Po': ["Only Gared escapes south. Days later, he pays with his life for deserting the Watch. No one asks what he was running from. The forest keeps its silence, and the cold keeps what it took."],
    # ---------------- I: The Long Night
    'Ia': ["Far to the south, in Winterfell, an old woman named Nan tells the Stark children the oldest story in the North."],
    'Ib': ["Once, she says, there was a winter that lasted a whole generation. Children grew up without ever seeing the sun. The seas froze. The rivers froze solid, and men walked across them. The snow fell year after year, and the cold did not lift, and the dark went on and on."],
    'Ic': ["And in that darkness, the Others came for the first time."],
    'Id': ["'They were cold things, dead things,' she says, her voice lowered, 'that hated iron and fire and the touch of the sun, and every creature with hot blood in its veins.'"],
    'Ie': ["They rode pale dead horses, whose hooves made no sound on the snow. Behind them came hosts of the slain — men who had died in the cold, and walked again, leading their killers south. And the swords of living men could not stop them."],
    'If': ["The whole North nearly fell. The free folk were driven into the forests. The lords of the old days threw down their halls one by one, and the light went out of the world."],
    'Ig': ["Then one man — the last hero — set out to end it. He went to find the children of the forest, the small, secret people who had been there before men, and to learn their ancient magic, the magic that could break a winter that had lasted a generation."],
    'Ih': ["It was the hardest journey ever told. One by one, his friends died beside him. Then his horse. Then his dog, who had walked at his side through every mile of it. His sword froze so hard in his hand that it snapped. And the Others followed his trail through the snow, with packs of pale white spiders as big as hounds, swarming over the ground where he had passed."],
    'Ii': ["In the end, the last hero fought with a blade of dragonsteel, the magic steel of the old days. The darkness broke. And at the edge of the world, men raised a wall of ice, tall beyond imagining, to hold the cold behind it."],
    'Ij': ["That wall is the Wall. And for eight thousand years, it has held."],
    # ---------------- II: The Forgetting
    'IIa': ["For eight thousand years, the black-cloaked brothers of the Night's Watch have stood on the Wall, sworn to be 'the shield that guards the realms of men.'"],
    'IIb': ["It is the oldest and most honoured duty in the North. And over the centuries, the duty has become a ritual."],
    'IIc': ["The Watch has forgotten what it was sworn to guard against."],
    'IId': ["It hunts wildlings now, and fights the free folk over the borders of the Gift. It fills its ranks with thieves, exiles, broken men and bastards who have nowhere else to go. The great lords send their sons, and the brothers grow old on the Wall, and the reason they are there turns into a line in an oath nobody thinks about anymore."],
    'IIe': ["In the south, 'the Others take you' has become nothing more than a curse. Men snarl it over a roll of dice. Children laugh at it. It is a story, and stories do not hurt anyone."],
    'IIf': ["Even in Winterfell, the young lords laugh at the idea."],
    'IIg': ["'The Others are as dead as the children of the forest,' one of them says. 'Gone eight thousand years. The maester will tell you they never lived at all.'"],
    'IIh': ["Far beyond the Wall, in the frozen wood, a wildling named Craster keeps many wives and many daughters, but no sons. When a son is born, Craster carries him into the woods alone, at night, and comes back alone, and says nothing."],
    'IIi': ["The Watch shelters under his roof through the hard winters, and does not ask why. The brothers do not want to know. Because knowing what waits beyond the treeline means admitting that the Wall was built for something real — something that did not simply ride away and vanish into a tale."],
    # ---------------- CA: Subscribe
    'CAa': ["Before the dead walk into Castle Black: if you want the story of Westeros told the way it was written — the people, the places, and the small details that make a world feel real — subscribe to the Mythic Archives. The archive is always open."],
    'CAb': ["Now, the dead walk."],
    # ---------------- III: The Dead Walk
    'IIIa': ["Benjen Stark, First Ranger of the Night's Watch, rides north into the haunted forest with a small party of men. And he does not come back."],
    'IIIb': ["The Watch searches for him for weeks. They find his tracks. They find his horse. They do not find him."],
    'IIIc': ["Months later, in the woods just beyond the Wall, Jon Snow's white direwolf, Ghost, finds two of Benjen's men. They have been there a long time. The wolves have not touched them."],
    'IIId': ["The brothers carry them back to Castle Black, and lay them out in the Lord Commander's tower, and wait through the night."],
    'IIIe': ["They do not smell of death."],
    'IIIf': ["A dead thing has a smell. It has a weight, a stillness, a way of settling. These two men have none of it. Their hands are black, as if dipped in ink. Their eyes are a bright, unnatural blue, bright as a frozen lake under a moon."],
    'IIIg': ["That night, Benjen's nephew Jon wakes to find Ghost clawing at his door, urgent and silent, and knows something is wrong. In the tower, one of the dead men is moving."],
    'IIIh': ["A sword does not stop it. A blade passes through it, and it keeps coming, heedless of the wound."],
    'IIIi': ["Jon grabs a burning lamp and hurls it. The dead man goes up in flames, and does not rise again. Jon's hand is badly burned, but the Lord Commander is alive."],
    'IIIj': ["Lord Commander Mormont gives Jon his family's Valyrian steel sword, Longclaw, its pommel recarved as a wolf's head with garnet eyes. And the Watch learns a lesson that will shape everything after it."],
    'IIIk': ["You do not cut the dead. You do not reason with them. You do not turn your back."],
    'IIIl': ["You burn them."],
    # ---------------- IV: Three Blasts
    'IVa': ["The Watch decides to go north — to find the Others, to find Benjen, and to find out what is happening beyond the treeline."],
    'IVb': ["Lord Commander Mormont leads three hundred brothers into the wild — the greatest ranging in a century. They push deep into the haunted forest, through the snow and the black trees, until they come to an ancient ring fort of earth and stone, older than any man living, and older than the stories that tell of it. The brothers call it the Fist of the First Men."],
    'IVc': ["There, Jon finds a buried cache of black dragonglass, wrapped in an old ranger's cloak, hidden in the ground for reasons no one can say. He gives a dagger of it to his friend Samwell Tarly — the most frightened brother at the Wall, a fat, gentle boy who has never won a fight in his life, and who should not have been on the Wall at all."],
    'IVd': ["Then the snow begins to fall. And it does not stop."],
    'IVe': ["One night, a horn sounds from the dark. Once."],
    'IVf': ["Then again. Twice."],
    'IVg': ["And a third time."],
    'IVh': ["One blast means rangers returning. Two means wildlings. The brothers know the signals as well as their own names. Sam stands shaking in the snow, his breath pluming white, and whispers the rule every boy of the Watch was taught. 'They never blow three. Not for hundreds and thousands of years.'"],
    'IVi': ["Three long blasts mean the Others."],
    'IVj': ["Out of the storm, the dead climb the hill. They come on without shouting, without hurry. Fire holds them back for a while — the flames bite at them, and they fall back, and come on again. Not long enough. The brothers break and run, and the cold follows them south through the trees, and the horn does not sound again."],
    # ---------------- V: Sam the Slayer (the dopamine hit)
    'Va': ["About fifty brothers escape through the haunted forest, a ragged line of men stumbling south through the snow. Sam is too exhausted to walk, so a huge, gentle ranger named Small Paul hoists him onto his back and carries him, slogging through the drifts, and does not put him down."],
    'Vb': ["Then the cold arrives — not the cold of the winter, but a cold that settles in the bones and stops the heart."],
    'Vc': ["An Other rides out of the trees, on a dead horse. It strikes down Small Paul with a single blow of its crystal sword, and comes on, riding through the snow toward the boy on the ground."],
    'Vd': ["Sam, who has never won a fight in his life, reaches into his cloak, pulls out the black dragonglass dagger, and stabs."],
    'Ve': ["There is a sound like ice cracking beneath a man's foot. Pale blue blood hisses and steams around the blade, and the air fills with a smell like cold metal."],
    'Vf': ["The Other's armor runs down its body like water. Its flesh dissolves into white mist. Beneath it are bones like milk glass, and they melt too, until there is nothing left."],
    'Vg': ["In twenty heartbeats, only the dagger is left, standing in the snow, steaming as if it were alive."],
    'Vh': ["The brothers who see it call him Sam the Slayer, half as a joke, half in awe. Sam only shakes his head, and says what he believes."],
    'Vi': ["'It was the dragonglass that slew it. Not me. The dragonglass.'"],
    'Vj': ["But the men who were there do not forget it. A frightened boy, a black dagger, and a dead thing that should not have died — and did. The lesson travels back to the Wall faster than the survivors: fire holds them, steel does not, and dragonglass kills them."],
    # ---------------- VI: What They Are
    'VIa': ["So what, exactly, are the Others?"],
    'VIb': ["They are not the shambling, mindless things the tales make them out to be. They are tall and gaunt and pale, with smooth, flawless skin like polished bone — not the rot of a corpse, but the cold of something that was never warm. Their armor shifts colour as they move — white as snow, then black as shadow, then a blue so deep it seems to drink the light. Their swords are blue crystal, so thin they vanish when turned edge-on."],
    'VIc': ["They ride dead horses, whose hooves make no sound. They speak, in a language no man knows, in a voice like ice cracking on a winter lake. And they laugh."],
    'VId': ["They are not dead. The old descriptions are careful about this. They are strange and beautiful, made of ice — a different sort of life. Inhuman, elegant, dangerous. Not a horde of walking corpses. A people. An ancient, patient, terrible people."],
    'VIe': ["And they are not mindless. They choose. They duel a man before they kill him. They speak. They ride, and they hunt, and they know the forest as only the free folk know it, and better. The dead that follow them are tools, and the Others are the hand that wields them."],
    'VIf': ["They hate fire. Fire dismays them, drives them back. Dragonglass — obsidian, the black volcanic glass of the old lands — destroys them outright, dissolving them back into mist. The ancient tales speak of dragonsteel, the magic steel of the old Valyrian lords, and of whether it too can kill one. The Watch would very much like to know the answer to that."],
    'VIg': ["And here is the part the tales never quite say."],
    'VIh': ["No one in the realm knows where the Others came from. No one knows what they want. They came once, in the Long Night, and they were turned back — or perhaps they simply went away, and the Wall was raised behind them, and the snow covered their tracks."],
    'VIi': ["For eight thousand years there has been no word from beyond the Wall, and no one has thought to ask one."],
    'VIj': ["The Others have not forgotten. They have simply been waiting."],
    # ---------------- VII: The Wall Holds
    'VIIa': ["In the last book, Jon Snow is Lord Commander of the Night's Watch. And against the will of his own brothers, against the oath and the older men who say the Wall is not the place for politics, he lets thousands of wildlings through the gates."],
    'VIIb': ["It is a hard, desperate, hated choice. Because every living person left out beyond the Wall is one more soldier for the dead — one more pair of hands for the cold to turn."],
    'VIIc': ["Far to the east, on the coast at Hardhome, desperate letters reach Castle Black. The wildlings there are not fighting the cold, and not fighting the Watch. They are running from it. Dead things in the woods. Dead things in the water. The words come out in a hurried, terrible hand, and they do not make sense, and then they make the only kind of sense there is."],
    'VIId': ["And behind the Wall, in the deep caves beneath a weirwood tree, a ranger with cold black hands guides a boy who cannot walk, through the dark and the roots. The old powers are waking. The dead are stirring. The things that were forgotten are remembering that they were never gone."],
    'VIIe': ["The words of House Stark have always sounded like a motto. Winter is coming."],
    'VIIf': ["But heard now, in the snow beyond the Wall, with the cold closing in and the horns going silent, they sound less like a motto than a countdown."],
    'VIIg': ["The Long Night fell once, and the world nearly ended. It has not fallen again. Not yet."],
    'VIIh': ["The Others are still out there, in the black forest and the falling snow, exactly where they have always been. Watching the Wall. Waiting for the moment the cold comes again."],
    # ---------------- CB: Outro
    'CBa': ["So — what do the Others want? Mindless monsters bringing an endless winter? Or an ancient people, older than the Wall, with reasons of their own, who have simply been patient?"],
    'CBb': ["Tell us what you think in the comments. If this record stayed with you, give the video a like, and subscribe to the Mythic Archives. Next, we climb the Wall, to the sworn brothers of the Night's Watch. The archive is always open."],
}

ORDER = ['H', 'P', 'I', 'II', 'CA', 'III', 'IV', 'V', 'VI', 'VII', 'CB']

# map section prefix -> subsection prefix (id minus trailing letter)
def prefix(sid):
    return sid[:-1]

order = ORDER
subs = {}
for sec in order:
    prefixes = [prefix(s) for s in SUBS if prefix(s) == sec]
    # preserve the original subsection ordering within each section
    orig = ['Ha','Hb','Hc','Hd','He','Hf','Hg','Hh','Hi','Pa','Pb','Pc','Pd','Pe','Pf','Pg','Ph','Pi','Pj','Pk','Pl','Pm','Pn','Po',
            'Ia','Ib','Ic','Id','Ie','If','Ig','Ih','Ii','Ij','IIa','IIb','IIc','IId','IIe','IIf','IIg','IIh','IIi',
            'CAa','CAb','IIIa','IIIb','IIIc','IIId','IIIe','IIIf','IIIg','IIIh','IIIi','IIIj','IIIk','IIIl',
            'IVa','IVb','IVc','IVd','IVe','IVf','IVg','IVh','IVi','IVj','Va','Vb','Vc','Vd','Ve','Vf','Vg','Vh','Vi','Vj',
            'VIa','VIb','VIc','VId','VIe','VIf','VIg','VIh','VIi','VIj','VIIa','VIIb','VIIc','VIId','VIIe','VIIf','VIIg','VIIh',
            'CBa','CBb']
    for sid in orig:
        if prefix(sid) == sec:
            subs[sid] = SUBS[sid]

# clips partition (same as v0.1)
CLIPS = [('c01', ['Ha','Hb','Hc','Hd','He','Hf','Hg','Hh','Hi','Pa']),
         ('c02', ['Pb','Pc','Pd','Pe','Pf','Pg','Ph','Pi','Pj','Pk','Pl']),
         ('c03', ['Pm','Pn','Po','Ia','Ib','Ic','Id','Ie','If']),
         ('c04', ['Ig','Ih','Ii','Ij','IIa','IIb','IIc']),
         ('c05', ['IId','IIe','IIf','IIg','IIh','IIi']),
         ('c06', ['CAa','CAb','IIIa','IIIb','IIIc','IIId','IIIe','IIIf','IIIg','IIIh','IIIi']),
         ('c07', ['IIIj','IIIk','IIIl','IVa','IVb','IVc','IVd','IVe','IVf','IVg']),
         ('c08', ['IVh','IVi','IVj','Va','Vb','Vc','Vd']),
         ('c10', ['Ve','Vf','Vg','Vh','Vi','Vj','VIa','VIb','VIc']),
         ('c11', ['VIIa','VIIb','VIIc','VIId','VIIe','VIIf','VIIg']),
         ('c12', ['VIIh','CBa','CBb']),
         ('c13', ['VId','VIe','VIf','VIg','VIh','VIi','VIj'])]

plan = dict(clips=CLIPS, subsections=subs, order=order)
out = ROOT / '20_voiceover/GOT004/GOT004_vo_plan.json'
out.write_text(json.dumps(plan, indent=1))
nwords = sum(len(s.split()) for v in subs.values() for s in v)
print(f'wrote {out}: {len(subs)} subsections, {nwords} words')
