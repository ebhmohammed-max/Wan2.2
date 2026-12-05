# LOTR002 — Image-Development Closure and QA Summary (v1)

Date: 4 December 2026 (UTC)
Branch: `arena/e01ea136-wan2-2`

Owner authorized staged continuation. This document consolidates the state of the LOTR002 image-development work after the final safe gap-fill (batch 41). **It is an accounting and QA record, not an approval of any asset, and not recording/publication clearance.**

## Scope and status

The approved 200-image manifest (`18_storyboards/LOTR002/LOTR002_SHOT_MANIFEST_v0.1.csv`) has **200 rows**. Image development has now reached every ID that can be safely developed under the current source and design gates.

- **193 / 200** planned IDs have a generated candidate or attempt **INCLUDING holds**.
- **7 / 200** planned IDs remain without candidates—**all seven are deliberately restricted** and cannot be safely developed yet (detailed below).

**No safe gap IDs remain undeveloped.** This is **not** a 200-of-200 generation and **not** final image approval.

## What was produced

- **41 development batches** (`19_batches/LOTR002/batch_04` through `batch_41`) plus three style-reset sample directories.
- **276 PNG files** on disk across the LOTR002 batch directories. The count exceeds 193 because earlier batches retained **QA predecessors** (superseded correction attempts) and **style-reset samples** alongside the distinct candidates.
- Each batch has a `REVIEW.md` (per-image limits and findings) and a `generation_log.json` (call accounting, references, validation hashes).
- Every generated PNG was visually inspected and validated for valid PNG structure, CRC integrity, dimensions, 16:9 aspect ratio and SHA-256 hash. No cropping, upscaling, filters or code-drawing were applied.

## Candidate status distribution

The 193 candidates carry layered status flags reflecting that **source detail, design/likeness, originality, geography, continuity, editorial redundancy and final-QC gates remain open** for essentially all of them. The dominant statuses are:

- **SOURCE-SCOPE + DESIGN/PROP/GEOGRAPHY/EDITORIAL CONTINUITY HOLD / PRELIMINARY STUDY / NOT FOR EDIT** (67)
- Various **REVIEW CANDIDATE / DESIGN REVIEW / CONCEPTUAL** statuses with **SOURCE, CONTINUITY and/or FINAL QC OPEN** (the remainder)
- A small number of earlier **STYLE SAMPLE** and **REPLACEMENT/REVIEW CANDIDATE** entries from the earliest batches.

**None of the 193 candidates is cleared for edit.** Visual appeal is not source, likeness, final or voice-over clearance.

## The 7 restricted IDs and what each is waiting on

These are held by the source/design gates and must not be generated until their gates clear.

| ID | Beat | Composition | Claim | Blocking gate |
|----|------|-------------|-------|---------------|
| L2-113 | V — A task remaining | White sleeve at rider side; no reins/harness | C12 | **Shadowfax tack/harness passage + design check.** Reins were withdrawn from the plan; no Shadowfax equipment clearance. Do not generate reins/harness without the passage and design check. |
| L2-157 | VI — Faramir rescue | Route toward closed funerary building | C19 | **C19 OPEN** — pyre rescue (Return V.7) not primary-verified. |
| L2-158 | VI — Faramir rescue | Closed threshold with tense guards, no graphic staging | C19 | **C19 OPEN** — pyre rescue not primary-verified. |
| L2-159 | VI — Faramir rescue | Gandalf carrying unconscious adult, distant | C19 | **C19 OPEN** — pyre rescue not primary-verified; carrying-specific staging unverified. |
| L2-160 | VI — Faramir rescue | Faramir carried toward help, no flames touching people | C19 | **C19 OPEN** — pyre rescue not primary-verified; no flame staging. |
| L2-166 | VI — Risk without certainty | Leaders debating around empty floor | C21 | **C21 OPEN + deliberate hold.** Meeting location and participant list unverified; generating a plausible council scene would dress interpretation as documented event. |
| L2-167 | VI — Risk without certainty | Several listeners considering speaker | C21 | **C21 OPEN + deliberate hold.** Same as above. |

**C18 remains partly open** (the earlier outdoor Faramir rescue in Return V.4 was checked; the detailed emergency direction of the city's defenders was not). **C19 remains fully open** and must not be conflated with the C18/C20 material.

## Source gates — unchanged

- **PRIMARY PASSAGE CHECKED (narrative beats only; staging/design unverified):** C06 (Fellowship I.2 Ring refusal), C29 (Fellowship I.2 Gollum questioning), C20 (Return V.4 interrupted gate confrontation).
- **BOOK CHECK OPEN / web-corroborated:** C10, C12, C15, C16, C17, C18 (partial), C19, C21, C22, C23.
- **C08/C09** (Council) remain BOOK CHECK OPEN; the Fellowship retailer sample ends at Book I.3.
- **C15/C16/C17** detailed primary passages remain OPEN.
- No whole-script clearance. Recording remains **HOLD**.

## Standing constraints preserved

- No actor likenesses or identifiable screen-production designs; no movie copies.
- AI images first, then code animate; no fully code-drawn maps.
- No title/context cards; original full-screen backgrounds only.
- Photoreal, not painterly; no arches/columns/text; no author name in any asset.
- TTS neutral euphemisms, blocks ≤1495 chars; ≤10 image/speech calls per turn.
- No `build_episode.py` or got002_images write_all; no map mp4 commits; force-add `.ci_upload_session` when required.
- No VO, motion, video or publication; recording HOLD.
- The 200-image scope was accepted **with staged source/review gates**, not as 200 final approvals.

## Checkout note

The working tree regressed to the base commit `a0070b8` twice during this work, each time with the local branch ref reset alongside it. Both times the remote branch tip was intact; the branch was re-fetched and reset to the remote tip, restoring all manifests and batches. This is recorded here so the pattern is known and the current tip (`7985db6`) is verified as the pushed state.

## What remains before any use

1. **Source clearance** for the open claims (C08/C09, C15/C16/C17, C18-full, C19, C21–C23) via authorized primary passages, or explicit downgrade of the script claims.
2. **Design/likeness, originality, geography and continuity review** of the 193 candidates before any are cleared for edit.
3. **Resolution of the 7 restricted IDs** once their specific gates clear (C19 for 157–160; C21 for 166–167; Shadowfax tack/design for 113).
4. **Voice selection, narration authorization, rights/disclosure, broader catalog review and final-export QC** at their appropriate stages.
5. **Recording and publication** remain unapproved and on HOLD.
