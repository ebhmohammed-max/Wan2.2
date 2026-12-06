"""LOTR002 data shim for the v2 pipeline (timeline is authored externally).

The LOTR002 v2 timeline (shots + graphics + captions) is built by
tools-external authoring and written to 22_edit/LOTR002/LOTR002_v2_timeline.json.
This module only satisfies episode.py's import contract (MAPS, SECTIONS, IDENT_SHOT,
END_HOLD, CLIPS). No map clips are used for LOTR002.
"""
MAPS = {}
SECTIONS = ()
IDENT_SHOT = ('L2-001', 'DRIFT', {'title': 'THE MYTHIC ARCHIVES'})
END_HOLD = 5.0
CLIPS = []
VERSION = 'v2'
