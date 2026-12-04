# LOTR002 — Visual direction correction

Date: 23 November 2026 (UTC)

## Owner correction — controlling for subsequent images

The owner found the first LOTR002 batch weaker than previous work and asked for **book-accurate, ultra-realistic 3D cinematic images that spark fantasy and imagination and feel like the books brought to life**. This supersedes the provisional acceptance of the flatter pastoral style. Pause batch expansion until the corrected sample is reviewed.

This is not a request for painterly illustrations, arbitrary magical effects, invented lore or copies of film designs.

## What drifted

The earlier LOTR002 prompts repeatedly emphasized ordinary, muted, documentary-like countryside and discouraged spectacle without replacing it with strong cinematic design. This produced a visually generic treatment, especially in the conceptual village imagery. It is an art-direction diagnosis, not a claim that a particular generation service or model changed.

We inspected these existing LOTR001 images as actual visual references:

- `19_batches/LOTR001/stills_jpg/LOTR001_BATCH003_SCENE021_RING_MACRO_PALM.jpg` — tactile skin and luminous gold.
- `19_batches/LOTR001/stills_jpg/LOTR001_BATCH002_SCENE017_RIVENDELL_AUTUMN.jpg` — rich materials, environmental depth and layered light.
- `19_batches/LOTR001/stills_jpg/LOTR001_BATCH003_SCENE027_FORGE_UNDER_MOUNTAIN.jpg` — readable monumental scale, motivated warm light within deep shadow.

Their earlier prompts in `data/lotr001_images.py` explicitly used ultra-realistic 3D cinematic reconstruction and a mythic palette. Restore that baseline; do not transplant their depicted buildings, characters or geography into unrelated scenes.

## Prompt baseline

> Ultra-realistic 3D cinematic reconstruction, photoreal, physically based lighting and materials, fine film grain, full-bleed wide 16:9 cinematic frame. Rich tactile surfaces, motivated light, strong subject separation, dimensional foreground/midground/distance, atmospheric depth appropriate to the scene. Mythic rather than generic stock photography; materially convincing rather than plastic or painterly. Original book-based character and environment design.

Then specify the actual subject, action, source context, framing, materials, motivated lighting and canon exclusions. Do not let a long list of negatives displace a clear positive visual idea.

### Scene-dependent execution

- **Ring detail:** precise gold reflections, skin microtexture and comfortable domestic materials; tension through scale, focus and light. A plain Ring stays plain—no inscriptions or glow without the relevant scene.
- **Countryside:** carefully composed topography and scale references, layered mist, luminous directional sun and richly differentiated natural materials. Generic geography is reconstruction, not a named canonical place.
- **Gate:** steadfast lone rider, monumental threshold, broken iron doors, fire against darkness, tactile stone and cloth. No invented duel, broken wizard's staff, magical beam, or opponent victory.
- Do not apply gold/blue grading, fog, embers or huge scale indiscriminately to every scene. Atmosphere must have a physical source and dramatic purpose.
- The Shire is not inherently a filthy impoverished medieval village. Cozy, well-tended detail can be cinematic too.

## Accuracy and framing remain non-negotiable

- No actor likenesses or recognizable screen-production designs. Use rear, distant, obscured or hands-only framing for the vulnerable cast.
- No arches/columns or generated text in compositions; exclude them by framing rather than pretend the books forbid such architecture.
- Shadowfax: no saddle, bridle, bit, reins, stirrups or harness. Bareback riding. This added visual-detail check uses a secondary reproduced book quotation, not a newly checked primary edition passage; see style reset log.
- The gate's destruction is not permission to invent an overhead portcullis or depict the entire city wall as demolished.
- No graphic harm, title/context cards, photo/desk mockups or foreground creature overlays.
- Keep source-check statuses honest. A beautiful image is not a fact-check PASS.

## Current review set

`19_batches/LOTR002/style_reset_01/` contains three candidates:

1. L2-001 v2 — replacement Ring detail.
2. L2-016 v2 — replacement valley visualization.
3. L2-156 v1 — new gate-scene candidate, testing the same direction on a primary-checked narrative moment.

Two replacements do **not** count as two additional shots. There are now 11 distinct planned shot IDs with generated candidates, but no new quality acceptance is assumed. The previous ten images are on STYLE HOLD, not silently approved for the final edit. The three new candidates require owner review before expanding or redoing the rest.

The 200-shot budget is unchanged. Full-script source clearance, voiceover and final video remain on hold independently of this visual correction.

## Corrected direction accepted; replacement round

Owner replied “go on” after the three corrected samples. Their restored style is the accepted baseline. Eight remaining legacy shot IDs were regenerated under `19_batches/LOTR002/style_reset_02/`, without expanding the 200-shot budget. Six replacements are ready for owner visual review; L2-003 is a face-safe cropped framing proof pending native-resolution regeneration, and L2-004 remains on scale/pose QC hold. Do not promote those two simply because an image file exists.

Ten image calls this round include one failure/retry and one generated correction. No additional image calls are permitted within this turn's standing ten-call cap. The current manifest continues to cover 200 planned IDs and 11 distinct IDs with candidates, not 19 completed shots.

## Round 03 — repaired candidates and limited expansion

Owner authorized continuation. `19_batches/LOTR002/style_reset_03/REVIEW.md` records native-resolution L2-003 and improved-scale/open-palm L2-004 candidates replacing the prior holds. These are ready for review, not final-approved. Four new conceptual journey/arrival candidates cover L2-010–013. Boat/hair/hat continuity remains open; do not present arrival inserts as a verified continuous historical event. Manifest now contains 200 planned IDs and 15 distinct IDs with candidate paths. Ten image calls included one failure and three QA exclusions. All source, rights, continuity and final-edit gates remain independent; no VO or video made. Earlier 11-ID and two-current-hold descriptions above are historical snapshots superseded by this update.

## Batch 04 — staged hook and mission continuation

Owner “Go on” authorized continued visual development. `19_batches/LOTR002/batch_04/REVIEW.md` records eight additional planned IDs: L2-006/008/009/014/015/021/022/023. Seven are review candidates; L2-006 remains on architectural QC hold despite a corrected flat bridge span. L2-007 is deferred pending clarification of its black-staff/Orthanc-rail planning shorthand, not silently certified. Ten calls yielded ten inspected PNGs including two superseded attempts. Current total: 200 planned IDs, 23 with generated candidates (including holds), 177 without. Actual older LOTR001 forge/Rivendell images and accepted LOTR002 visual references were supplied to generation. No source claim was upgraded, and VO/final video remain on hold. Prior 15-ID totals are historical snapshots. Next repair the bridge, clarify Orthanc staging and resolve arrival continuity before treating these as an edit-ready sequence.

## Batch 05 — repairs and embodied mission

Owner authorized continuation. `19_batches/LOTR002/batch_05/REVIEW.md` supplies repaired L2-006 (natural bedrock replaces unwanted architecture) and L2-011 (long grey hair/blue hat continuity). Six new review candidates cover L2-024–029; L2-030 is a seventh new generated ID but remains on duplicate-staff QC HOLD. Initial modern-soled L2-026 was rejected and corrected. Ten calls, ten inspected/validated PNGs: eight current review candidates, one current hold, one superseded attempt. Current total: 30 distinct IDs with generated candidates INCLUDING holds, 170 without, 200 planned. No source claim upgraded; exact arrival staging and mission/embodiment primary checks remain open. Earlier 23-ID counts and bridge architectural hold are historical snapshots superseded only for the specified repair. Next repair L2-030, clarify L2-007, and develop active-assistance scenes. No VO/motion/video/publication.

## Faces and narrative variety — clarification

Owner asked why faces were hidden. Explained that this was mainly a cast-likeness safeguard, not a story requirement or ban on faces. Keep the no-actor/no-identifiable-screen-design rule. Balance rear/distant framing of vulnerable canonical cast with expressive original unnamed faces where appropriate; do not turn all scenes into back views. No frontal named-cast design is accepted by this exchange. Original-face prompting still requires final likeness review. Batch 06 applies this to listeners/helpers and preserves source/review gates.

## Batch 06 — active assistance and reactions

Owner authorized continuation and queried face avoidance. `19_batches/LOTR002/batch_06/REVIEW.md` records eight review candidates: repaired L2-030 plus new L2-031–035/040/041. Original unnamed people now have readable faces/reactions; canonical cast remains carefully framed, not newly face-approved. Ten calls include two superseded attempts (unsolicited bird on staff repair, wizard profile leak); both corrected and inspected. Current manifest: 37 distinct IDs with generated candidates including earlier holds, 163 without, 200 planned. No source claim upgraded; likeness, continuity, rights and final-QC gates remain independent. Earlier 30-ID counts and duplicate-staff hold are historical snapshots superseded for the specified repair. No VO/motion/video/publication.

## Batch 07 — refusal and temptation imagery

Owner authorized continuation. `19_batches/LOTR002/batch_07/REVIEW.md` records eight new IDs: L2-036–039/042–045. Ten successful calls include two corrected/superseded attempts (window-like surface in Ring opening, short balding counselor hair). All inspected and validated; eight current review candidates, not final-approved. Count: 45 distinct IDs with generated candidates including earlier holds, 155 without, 200 planned. Visible original unnamed faces continue; named cast remains carefully framed. C06 passage is checked, exact blocking/props independent; I:C06 scenes are metaphors, not canonical events. Closed-door/hovering-hand placement MUST read as interpretation in narration, never as Gandalf actually taking control; withhold if that distinction is unclear, no title cards. Check Ring-insert frequency and L2-034/L2-044 staging overlap before edit. No claim/source upgrade or VO/motion/video/publication. Earlier 37-ID totals are historical snapshots.

## Batch 08 — anonymous control metaphors / refusal detail

Owner authorized continuation. `19_batches/LOTR002/batch_08/REVIEW.md` records eight new IDs L2-046–053: seven review candidates and L2-047 on shadow/pose QC hold. Two generated corrections clarified L2-052 withdrawal and removed L2-053 arched hearth; all ten PNG outputs inspected/validated. Interpretive authority figures are anonymous noncanonical short-haired adults, not Gandalf ruling; final narration/placement must make metaphor legible without title cards, otherwise withhold. L2-053 still-life is conceptual, not verified Ring placement. Current total: 53 distinct IDs with generated candidates INCLUDING holds, 147 without, 200 planned. Earlier 45-ID totals historical. Check repeated Ring macros, listener-face similarity, character/room continuity and original likenesses before editing. No source upgrade, VO, motion, final video or publication. Next repair L2-047 then develop L2-054–060; L2-007 staging clarification remains open.

## Batch 09 — refusal/help resolution and shadow repair

Owner authorized continuation. `19_batches/LOTR002/batch_09/REVIEW.md` records repaired L2-047 plus seven new IDs L2-054–060. Ten successful calls include two superseded attempts: failed first shadow correction and Ring on table instead of palm. Simplified shadow/pose and corrected Ring placement inspected. Eight current review candidates; exact ray physics, hand anatomy, hobbit proportions and room/window continuity remain final checks. All section-II IDs L2-036–060 now have candidates, NOT final approval. Current total: 60 distinct IDs with generated candidates including any earlier holds, 140 without, 200 planned. Earlier 53-ID counts and L2-047 hold are historical snapshots superseded for that repair. Shoulder reassurance, shared outlook and still-life arrangements are interpretive/reconstructed, not automatically verified by C06. No source upgrade or VO/motion/video/publication. Next review section-II sequencing and clarify/check Saruman reported-encounter details before narrative-specific expansion; L2-007 still deferred.

## Batch 10 — reported argument, explicit source-held studies

Owner authorized continuation. `19_batches/LOTR002/batch_10/REVIEW.md` records eight new IDs L2-061/062/066–070/080. Six are design-review candidates, NOT edit-cleared; L2-067/070 additionally on blocking HOLD because grey visitor faces wall/away from speaker. Seven scene-specific IDs remain SOURCE HOLD; L2-080 is conceptual. Ten calls include two superseded Council framing corrections; all PNGs inspected/validated. No source check or claim upgraded: C08/C09, roster, robe weave/jewelry and tower material/construction/vista remain unresolved. White-sleeve studies are not accepted Saruman design. Avoid actor likeness through readable reverse/side camera geometry, not characters ignoring interlocutors; this round exposes that failure. Current coverage: 68/200 distinct IDs with attempts/candidates INCLUDING holds, 132 without. Earlier 60-ID totals historical. No VO/motion/video/publication. Prioritize primary passage/design clarification and blocking repairs before expanding scene-specific depictions; L2-007/063–065 still ungenerated.

## Batch 11 — repair before expansion

Owner authorized continuation. `19_batches/LOTR002/batch_11/REVIEW.md` replaces L2-067/070 with torso-level reciprocal dialogue inserts, improving wall-facing blocking without frontal actor-like faces. Two calls, two inspected/validated PNGs, ZERO new IDs. Both remain SOURCE + CONTINUITY HOLD / NOT FOR EDIT: collar/beard/grey cloth and wall treatment differ; not approved matched coverage. Publisher-attributed Fellowship sample rechecked chunks 24/29/30/31: explicit free-sample end in Book I chapter 3, not Council chapter. C08/C09 remain open, no source upgrade. Need legitimate relevant excerpt with edition ID before further narrative-specific expansion. Current coverage unchanged 68/200 IDs including attempts/holds, 132 absent. No VO/motion/video/publication.

## Batch 12 — conceptual people-versus-plan studies

Owner authorized continuation. Three new IDs L2-071/072/073 in `19_batches/LOTR002/batch_12/REVIEW.md`: cooperative workers beside an unnamed pale tower, original adult petitioners beyond plain counters, unnamed burgundy official above an assembly. All CONCEPTUAL DESIGN REVIEW, editorial boundary/final QC open, NOT canonical reconstruction. Actual LOTR001 forge artwork viewed/referenced for light/depth/scale; L2-049 viewed/referenced for original adult faces/materials. No actor-like named cast intentionally introduced. No new source verification. C08/C09 and recording HOLD unchanged. Tower is NOT Orthanc, official NOT Saruman; cooperation/platform height do not themselves prove coercion. Use only after explicit narration identifies analysis; proposed moving existing analysis disclaimer earlier is not an approved script change. No title cards. Check redundancy with L2-047–050, worker stride/beam contacts, face/hand quality and assembly uniformity. Three calls/three inspected validated native PNGs; 71/200 distinct IDs now have attempts/candidates INCLUDING holds, 129 absent. No VO/motion/video/publication. Batch-11 source/continuity gates remain.

## Batch 13 — C29 counterevidence, restrained partial studies

Owner authorized continuation. Re-read existing primary retailer sample Fellowship I.2 chunk 22: Gandalf admits using fear; this does not establish physical application of flame, nor attribute Gollum’s recalled old torture to him. No new claim cleared; C09 and recording HOLD unchanged. `19_batches/LOTR002/batch_13/REVIEW.md`: L2-077_v2 long-hand study removes unsupported black sleeves from v1; design/anatomy/final QC open. L2-078_v1 neutral cropped grey stance held for near-duplication of L2-070_v2 and character continuity; NOT FOR EDIT. Do not present it as useful distinct coverage or an expressive stern face. Three calls, three inspected/validated PNGs, two new IDs including one held. 73/200 distinct IDs with attempts/candidates INCLUDING holds; 127 absent. No full interrogation room/blocking invented; L2-076/079 absent. No flame/injury crosscut to imply torture; no soothing edit to erase admitted coercion. No VO/motion/video/publication.

## Batch 14 — preliminary Moria spatial studies

Owner authorized continuation. `19_batches/LOTR002/batch_14/REVIEW.md` records L2-081_v2/082_v1/083_v2/085_v3, all SOURCE + CONTINUITY HOLD / PRELIMINARY DESIGN REVIEW / NOT FOR EDIT. Nine calls (one failure), eight inspected/validated PNGs: four current and four superseded. Corrected eight-person approach to nine visible travelers (roster proportions still unapproved), removed raised edge strips in boot insert, and repaired wrong turn direction/missing staff via fresh composition. Actual LOTR001 forge artwork viewed/referenced for light/material/depth, no lava retained. Natural cavern versus constructed hall, crossing/landing/door geometry and character/weapon/hat timing remain unresolved; not matched coverage. C10 source search yielded secondary locators only, no primary upgrade. L2-084 creature design withheld, no definitive wing anatomy or movie Balrog introduced. 77/200 distinct IDs now have attempts/candidates INCLUDING holds, 123 absent. No VO/motion/video/publication. Prioritize source-checked shared architecture before expanding confrontation.

## Batch 15 — protective relation / escape inserts, no source upgrade

Owner authorized continuation. `19_batches/LOTR002/batch_15/REVIEW.md`: L2-087_v2 (eight companions after extra-traveler correction), L2-088_v2 (continuous plain staff/sleeve after stub-grip correction), L2-090_v1 (route beyond cropped counselor) are SOURCE + CONTINUITY HOLD / preliminary design review / NOT FOR EDIT. L2-086_v3 additionally BLOCKING HOLD: several companions still read left-facing despite escape intended right; count correction does not clear action. Eight successful calls, eight inspected/validated native PNGs; four new IDs, three review studies, one blocking-held, four superseded attempts. References viewed/supplied: batch-14 081v2/085v3, inheriting prior LOTR001 lighting ancestry, not new canon evidence. Bridge/landing/door/cloth/prop continuity remains unapproved. No source research this round, C10 and recording HOLD unchanged. 81/200 distinct planned IDs with attempts/candidates INCLUDING holds, 119 absent. No VO/motion/video/publication; no monster/break/fall action added. Prioritize chapter/shared architecture and a different blocking strategy over repeating failed side-profile lineup.

## Batch 16 — reverse angle and explicitly interpretive routes

Owner authorized continuation. `19_batches/LOTR002/batch_16/REVIEW.md`: L2-086_v4 replaces failed side lineup with camera on escape landing looking back; two cropped foreground companions are partial company, no total-roster assertion. Protective relation improved, SOURCE + CONTINUITY HOLD remains; foreground gait/profile, props and geography unapproved. New L2-101_v3/104_v1/105_v2 are conceptual unnamed mountain-distance/route/dawn studies, NOT literal escape/Mordor/return chronology or power-ranking evidence; editorial boundary/final QC open. Actual LOTR001 Rivendell artwork viewed/supplied for atmosphere/material quality, batch-14 085v3 for reverse-angle materials. 101v1/v2 rejected for overprocessed textures; fresh v3 improved; 105v1 ordinary moor superseded by stronger fantasy scale. Seven successful calls/validated PNGs, four current studies, three superseded; THREE new IDs plus replacement. Coverage 84/200 distinct IDs with attempts/candidates INCLUDING holds, 116 absent. No source work/claim upgrade. Source/shared architecture remains a blocker for canonical action. No VO/motion/video/publication; landscapes not mandatory scenic montage, use only where they advance explicit analysis.

## Batch 17 — crossing cost/departure and interpretation details

Owner authorized continuation. `19_batches/LOTR002/batch_17/REVIEW.md`: six new IDs. L2-091_v1 fracture, L2-094_v2 empty broken gap, L2-095_v3 eight companions outside all SOURCE + CONTINUITY HOLD / NOT FOR EDIT; cause/timing/geography/cast unverified. L2-098_v2 journey landscape, L2-102_v1 anonymous staff beside stone, L2-103_v1 hand/staff are interpretation-only design review, editorial boundary/final QC open. Staff is NOT a recovered Gandalf relic or proof of magic; withhold if misleading after aftermath. Corrected upright rock fins, unintended long weapon-like prop, correction-induced seven-person count (restored eight), and overprocessed cobbled-road landscape. Ten successful calls/visually inspected CRC/hash-validated PNGs; six current studies, four superseded attempts. Actual LOTR001 Ring macro viewed/referenced for skin/lens quality only; batch-14 crossing and batch-16 mountain assets viewed/referenced without clearing inherited holds. 90/200 distinct IDs with attempts/candidates INCLUDING holds, 110 absent. No source research or C10/C11/C03 upgrade. No fall/rescue-hand/Balrog design, VO/motion/video/publication. Primary chapter/shared architecture remains blocker; no accidental-break implication, film ledge rescue or recovered relic invented as fact.

## Batch 18 — return woodland, provisional design only

Owner authorized continuation. `19_batches/LOTR002/batch_18/REVIEW.md`: new L2-106_v2/107_v1/108_v1/110_v2 all SOURCE + CHARACTER/LOCATION CONTINUITY HOLD / preliminary design review / NOT FOR EDIT. Three travelers, white-under-grey cloth, footwear/staff, distant white figure; no primary passage upgrade or returned-character design approval. Check sash introduced in 107, footwear/prop/layer/forest differences, roster/hair and exact action timing. Six successful calls/inspected validated PNGs: four current studies/two superseded after reducing oversized figures and overprocessed surfaces. Actual LOTR001 Rivendell artwork viewed/supplied for initial wide quality references, not geography/canon evidence. L2-109 absent. Planned L2-113 reins wording withdrawn in favor of sleeve-at-side with no harness pending primary Shadowfax check; still ungenerated/planning prop HOLD, not new primary PASS. Same-branch checkout restored from regressed a0070b8 to remote 359047f via API-confirmed fast-forward; 11 conflict files preserved ignored and hash-identical, unrelated hook_audio untouched. Current coverage 94/200 distinct IDs with attempts/candidates INCLUDING holds, 106 absent. No VO/motion/video/publication, no unlimited-power inference from white cloth.

## Batch 19 — provisional riding and settled-country approach

Owner authorized continuation. `19_batches/LOTR002/batch_19/REVIEW.md`: L2-111_v3/112_v2 source/cast/prop/continuity-held riding studies, L2-114_v1 conceptual unnamed settled-country transition, L2-115_v2 additionally roster/design-held approach. Eight successful calls/eight inspected CRC/aspect/hash-validated native PNGs, four current/four superseded. Corrected shared-horse elf/dwarf seating; removed conspicuous silver-horse facial tack from 111v2 via v3, fine tack/anatomy still unapproved. 115 added rear rider but overlapping head silhouettes not count-cleared. No primary C12/Shadowfax upgrade, riding arrangement/horse colors/costume/geography remain provisional. L2-113 prop/source HOLD unchanged, no reins instruction restored. Hill/golden-hall approach needs explicit film-design originality review, not cleared by prompt; native aspect/full-screen framing also pending. Actual LOTR001 Rivendell viewed/referenced for selected initial light/material/depth, not geography; 107 cloth viewed only. Current coverage 98/200 distinct IDs with attempts/candidates INCLUDING holds, 102 absent. No VO/motion/video/publication.

## Batch 20 — royal hall / daylight, source-held designs

Owner authorized continuation. `19_batches/LOTR002/batch_20/REVIEW.md`: new L2-116_v1/117_v1/120_v1/122_v3/123_v1 all SOURCE + CAST/LOCATION CONTINUITY HOLD / preliminary design review / NOT FOR EDIT. Seven successful calls/seven inspected CRC/aspect/hash-validated native PNGs, five current studies/two superseded hand attempts. Fresh overhead 122v3 improves palm-down support after v1/v2 failed gesture, not canon-certified action. 117 exposes more profile than requested: named-cast likeness still open. Green/brown clothes, hair/beard, chair/hall/roof/floor/hearth/brazier/door/terrace/geography are reconstructed, not matched coverage or approved Meduseld. Actual LOTR001 scene123 bow-to-king artwork viewed/supplied for selected light/material quality only, no army/armor content; 115 viewed for unverified exterior context. No possession/exorcism or de-aging effects, but do NOT deny script’s supernatural nuance or turn help into royal submission. No C15/source upgrade or script change. 103/200 distinct planned IDs now have attempts/candidates INCLUDING holds, 97 absent; not half an approved episode. No VO/motion/video/publication.

## Batch 21 — hall interactions / household agency, no source upgrade

Owner authorized continuation. `19_batches/LOTR002/batch_21/REVIEW.md`: L2-118_v2 reciprocal counselor/king blocking (hair/beard corrected, named profiles still unapproved), L2-124_v1 two expressive ORIGINAL UNNAMED adult male attendants, L2-125_v1 old king ahead/counselor alongside are source/cast/location-held preliminary review only, NOT FOR EDIT. L2-119_v1 additionally named-design/likeness-held due oversized identifiable adviser; wider v2 rejected for palatial/arched architecture and younger king drift. Six successful calls/six inspected CRC/aspect/hash-validated native PNGs, four new IDs/three review studies/one additionally held attempt/two QA exclusions. Batch-20 king/terrace references viewed/supplied without clearing inherited holds; actual LOTR001 scene123 art viewed/supplied for adviser initial material/light only. Visible unnamed faces support readable interaction, not factual roster; no primary C15 upgrade or exact gestures verified. L2-121 remains absent. Coverage 107/200 distinct IDs with attempts/candidates INCLUDING holds, 93 absent. No VO/motion/video/publication, title cards, film possession/de-aging or claim supernatural dimension absent.

## Batch 22 — Orthanc conditional-offer development, C16 still open

Owner authorized continuation. `19_batches/LOTR002/batch_22/REVIEW.md`: L2-126_v1 intact black four-point tower/ruined wet enclosure, L2-127_v1 counselor looking up to empty iron-guarded opening, L2-128_v1 hand holding intact plain dark staff at rail, L2-129_v2 closed door with keyhole. All SOURCE + DESIGN/CAST/PROP/LOCATION CONTINUITY HOLD / NOT FOR EDIT. Five successful calls/five visually inspected CRC/aspect/hash-validated native PNGs, four new IDs/one superseded door. Door v2 removes wall masonry grid and replaces peaks with low hills; hardware/geography still invented. 127 figure/profile much larger than prompt, named-design/likeness review open. Tower silhouette may evoke screen design: no originality clearance; architecture/material/window/step/water phase not matched. Actual LOTR001 forge viewed/supplied only for 126 material/light/scale; held 066 hand supplied only for 128 realism, not Saruman identity. No new primary research: local verification limits read, C16 detailed chapter check OPEN. Conditional offer NOT accepted key surrender; later refusal/command/compelled return/staff-breaking not depicted or denied. Coverage 111/200 distinct planned IDs with attempts/candidates INCLUDING holds, 89 absent, not final approvals. No VO/motion/video/publication; recording HOLD.

## Batch 23 — Orthanc separation / turn / command / return studies

Owner authorized continuation. `19_batches/LOTR002/batch_23/REVIEW.md`: current L2-130_v1 two vertically separated speakers, L2-131_v2 elder turns away, L2-132_v4 upward speaking command, L2-133_v3 smaller elder back at rail. All SOURCE + NAMED-CAST/PROP/LOCATION/AXIS CONTINUITY HOLD / NOT FOR EDIT. Ten successful calls/ten inspected CRC/aspect/hash-validated native PNGs; four new IDs/six QA-held predecessors. 131/133 reduce conspicuous wall joints; 132v2 rejected prison bars/masonry/rear framing, freshv3 chasm/sandals corrected in v4 to broad terrace/closed shoes. Profiles still too exposed, proportions/hair/robe/rail/props not approved, 130/133 reverse direction not matched axis. Command must not become polite invitation; image/posture alone does not prove refusal/compulsion. No force beams, staff-breaking or accepted surrender depicted. Held batch22 refs viewed/supplied, actual LOTR001 forge viewed/supplied for fresh132 material/light only, no inherited clearance. C16 detailed primary check OPEN, no new research/script changes. 115/200 distinct IDs with attempts/candidates INCLUDING holds, 85 absent, not approvals. No VO/motion/video/publication; recording HOLD.
