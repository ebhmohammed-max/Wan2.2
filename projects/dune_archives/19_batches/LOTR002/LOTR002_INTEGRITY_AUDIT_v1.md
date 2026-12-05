# LOTR002 — Integrity Audit (v1)

Date: 4 December 2026 (UTC)
Branch: `arena/e01ea136-wan2-2`

Companion to `LOTR002_CLOSURE_AND_QA_SUMMARY_v1.md`. This record verifies the physical and bookkeeping integrity of the delivered image assets after the final safe gap-fill (batch 42). **It is an audit, not an approval or recording clearance.**

## Scope

Audit of the 200-row manifest (`18_storyboards/LOTR002/LOTR002_SHOT_MANIFEST_v0.1.csv`) and the 42 batch directories under `19_batches/LOTR002/`.

## Method

1. **File resolution:** every manifest `candidate_path` checked for existence on disk.
2. **PNG integrity:** every candidate file checked for valid PNG signature, chunk CRC integrity, dimensions, and 16:9 aspect ratio.
3. **Log cross-check:** every `generation_log.json` `current_studies` entry reconciled against the manifest candidate path.
4. **Orphan detection:** PNGs on disk not referenced as manifest candidates, expected to be QA predecessors and style-reset samples.

## Findings

### File integrity — PASS

- **194 manifest candidates.** All 194 resolve to files on disk.
- **194 valid PNGs.** All pass PNG signature, chunk CRC, dimension and 16:9 aspect checks.
- **0 missing files, 0 corrupt files.**
- **0 duplicate candidate paths.**

### Orphan files — EXPECTED

- **83 PNGs on disk not referenced as manifest candidates.** These are the expected **QA predecessors** (superseded correction attempts retained in `qa_hold/` and batch folders) and **style-reset samples** (`style_reset_01/02/03`). They are intentionally not current candidates.

### Bookkeeping inconsistency — FOUND AND CORRECTED

- **L2-098 appeared as a current study in two batches with different compositions.**
  - `batch_17/L2-098_v2.png` — "small figures moving beyond mountains"
  - `batch_37/L2-098_v1.png` — "company pausing (variant)" (the manifest candidate)
- Batch 17's `generation_log.json` still listed its `L2-098_v2.png` as a **current** study, a stale duplicate of the manifest candidate.
- **Correction:** batch 17's log was updated to move `L2-098` from `current_studies` to `superseded`, with a note that batch 37's regeneration is the manifest candidate. The batch 17 file is retained for history but is no longer counted as a current candidate.
- **Re-audit: 0 remaining log/manifest mismatches.**

## Corrected accounting

- **194 / 200** distinct planned IDs have generated candidates/attempts INCLUDING holds.
- **6 / 200** remain absent, **all blocked on source gates**:
  - **L2-157–160** — pyre rescue (C19 OPEN).
  - **L2-166–167** — debate scene (C21 OPEN, deliberately held).
- All 194 candidates remain held (source, design/likeness, originality, geography, continuity, editorial redundancy, final-QC). **Not for edit. Not a 200-of-200 completion.**

## Notes

- The working tree regressed to the base commit `a0070b8` twice earlier in this work; both times the branch was restored from the remote tip. This audit confirms the current tip (`feba784`) is intact and all manifest-referenced files are present and valid.
- The 83 non-candidate PNGs are retained intentionally as QA/style artifacts; they are not part of the candidate set and carry no edit clearance.

## Status

**Assets physically and bookkeeping-intact.** The only correction required (L2-098 duplicate) has been applied and re-verified. Remaining work remains source-dependent (C19/C21 passages), design/QC review of the 194 candidates, and the recording/publication gates—all unchanged and on HOLD.
