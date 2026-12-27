# Input Archive (2026-12-27)

This folder is the archive target for ABSORB->ARCHIVE inputs from `dependency-map.md`.

## Status
- Archive folder created.
- **No mass move executed yet** for tool-coupled/active-referenced files.
- Reason: tools/context pack/checks still read many `input/bible/*`, `input/outline/*`, `input/style/*`, and some modules/rules files. Moving them now would break gates.

## Safe to archive later (after refactor/sync verification)
See `process/records/dependency-map.md` for per-file classification.

## Rule
- `process/records/master-canon.md` is the single canon source.
- Archived files are historical copies only, not canon.
