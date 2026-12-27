# Input Folder (derived/tool-config + legacy sources)

`process/records/master-canon.md` is the single canon source.

## Current state (Fase 3)
- Canon source: `../process/records/master-canon.md`
- This `input/` folder still contains legacy source files + tool-coupled files.
- Do **not** hand-edit canon in legacy files. Update master-canon, then sync derived files.
- Archive target: `input/_archive/2026-12-27/` (pending safe moves per `../process/records/dependency-map.md`).

## Keep in place (tool-coupled / derived)
- `rules/*.json` (derived/machine)
- `rules/world-lock.md` (derived mirror)
- `bible/glossary.md`, `bible/equipment.md`, `outline/epigraphs.md` (tool-coupled until refactor)
- `modules/genres/*` (tool config)
- `modules.json` (tool config)

## Pending archive (after verification)
- Bible/outline/style/modules prose/reference files classified ABSORB->ARCHIVE in dependency-map.
