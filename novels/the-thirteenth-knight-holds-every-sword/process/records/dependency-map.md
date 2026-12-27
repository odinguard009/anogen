# DEPENDENCY_MAP â€” 13th Knight Input Files
Kind: WORK | Owns: file dependency classification for MASTER_PLAN Fase 3.0 | Not here: canon -> master-canon.md
Status: DRAFT (Fase 3.0 audit complete; 3.1 absorbed baseline; 3.2 partial sync; 3.3-3.6 pending)
Last updated: 2026-12-27

## Rules
- master-canon.md = only canon source.
- DERIVED-KEEP files stay at tool paths until tool refactor; sync from master-canon.md.
- ABSORB->ARCHIVE files move to `input/_archive/2026-12-27/` only after absorption confirmed and gates green.
- Never archive a tool-coupled file before replacement/sync path is verified.

## File Map
| ID | Path | Class | Reason | Action |
|---|---|---|---|---|
| DM-001 | novels/the-thirteenth-knight-holds-every-sword/input/bible/appearance.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-002 | novels/the-thirteenth-knight-holds-every-sword/input/bible/characters.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-003 | novels/the-thirteenth-knight-holds-every-sword/input/bible/combat.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-004 | novels/the-thirteenth-knight-holds-every-sword/input/bible/creatures.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-005 | novels/the-thirteenth-knight-holds-every-sword/input/bible/equipment.md | DERIVED-KEEP (until tool refactor) | battle_check references equipment.md rule | Keep for now; sync from master-canon.md |
| DM-006 | novels/the-thirteenth-knight-holds-every-sword/input/bible/glossary.md | DERIVED-KEEP (until tool refactor) | common.py/cast_check read glossary Names | Keep for now; later generate/sync from master-canon.md or refactor tools |
| DM-007 | novels/the-thirteenth-knight-holds-every-sword/input/bible/groups.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-008 | novels/the-thirteenth-knight-holds-every-sword/input/bible/kits.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-009 | novels/the-thirteenth-knight-holds-every-sword/input/bible/premise.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-010 | novels/the-thirteenth-knight-holds-every-sword/input/bible/relationships.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-011 | novels/the-thirteenth-knight-holds-every-sword/input/bible/secrets.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-012 | novels/the-thirteenth-knight-holds-every-sword/input/bible/systems.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-013 | novels/the-thirteenth-knight-holds-every-sword/input/bible/timeline.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-014 | novels/the-thirteenth-knight-holds-every-sword/input/bible/world.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-015 | novels/the-thirteenth-knight-holds-every-sword/input/brief.md | ABSORB->ARCHIVE | input/process material; absorbed/indexed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-016 | novels/the-thirteenth-knight-holds-every-sword/input/inbox.md | ABSORB->ARCHIVE | input/process material; absorbed/indexed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-017 | novels/the-thirteenth-knight-holds-every-sword/input/index.md | ABSORB->ARCHIVE | input/process material; absorbed/indexed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-018 | novels/the-thirteenth-knight-holds-every-sword/input/modules.json | TOOL-CONFIG (keep) | Tool/config index read by common/layout/build tools; contains module slots/settings | Keep; align settings with master-canon when needed |
| DM-019 | novels/the-thirteenth-knight-holds-every-sword/input/modules/.gitkeep | ABSORB->ARCHIVE | canon/style/module source material; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-020 | novels/the-thirteenth-knight-holds-every-sword/input/modules/genres/comedy-voices.json | DERIVED-KEEP (tool-config) | genre_advisor/genre_check/feel_check read genres/voices config | Keep; treat as tool config, align with master-canon.md style rules |
| DM-021 | novels/the-thirteenth-knight-holds-every-sword/input/modules/genres/genre-guard.json | DERIVED-KEEP (tool-config) | genre_advisor/genre_check/feel_check read genres/voices config | Keep; treat as tool config, align with master-canon.md style rules |
| DM-022 | novels/the-thirteenth-knight-holds-every-sword/input/modules/genres/genres.json | DERIVED-KEEP (tool-config) | genre_advisor/genre_check/feel_check read genres/voices config | Keep; treat as tool config, align with master-canon.md style rules |
| DM-023 | novels/the-thirteenth-knight-holds-every-sword/input/modules/genres/genres.md | DERIVED-KEEP (tool-config) | genre_advisor/genre_check/feel_check read genres/voices config | Keep; treat as tool config, align with master-canon.md style rules |
| DM-024 | novels/the-thirteenth-knight-holds-every-sword/input/modules/romance/romance-pairs.json | ABSORB->ARCHIVE | canon/style/module source material; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-025 | novels/the-thirteenth-knight-holds-every-sword/input/modules/romance/romance-plan.md | ABSORB->ARCHIVE | canon/style/module source material; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-026 | novels/the-thirteenth-knight-holds-every-sword/input/novel.md | ABSORB->ARCHIVE | input/process material; absorbed/indexed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-027 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-0.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-028 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-1.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-029 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-10.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-030 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-11.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-031 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-12.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-032 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-13.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-033 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-14.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-034 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-15.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-035 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-16.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-036 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-17.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-037 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-18.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-038 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-19.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-039 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-2.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-040 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-20.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-041 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-3.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-042 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-4.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-043 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-5.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-044 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-6.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-045 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-7.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-046 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-8.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-047 | novels/the-thirteenth-knight-holds-every-sword/input/outline/arc-9.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-048 | novels/the-thirteenth-knight-holds-every-sword/input/outline/epigraphs.md | DERIVED-KEEP (until tool refactor) | epigraph_check reads epigraphs.md | Keep for now; sync from master-canon.md |
| DM-049 | novels/the-thirteenth-knight-holds-every-sword/input/outline/pacing.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-050 | novels/the-thirteenth-knight-holds-every-sword/input/outline/reveals.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-051 | novels/the-thirteenth-knight-holds-every-sword/input/outline/series.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-052 | novels/the-thirteenth-knight-holds-every-sword/input/proposals-audit.md | ABSORB->ARCHIVE | input/process material; absorbed/indexed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-053 | novels/the-thirteenth-knight-holds-every-sword/input/proposals.md | ABSORB->ARCHIVE | input/process material; absorbed/indexed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-054 | novels/the-thirteenth-knight-holds-every-sword/input/research/.gitkeep | ABSORB->ARCHIVE (reference) | reference only, not canon | Archive after index in master-canon.md |
| DM-055 | novels/the-thirteenth-knight-holds-every-sword/input/research/reference-patterns-2026-12-10.md | ABSORB->ARCHIVE (reference) | reference only, not canon | Archive after index in master-canon.md |
| DM-056 | novels/the-thirteenth-knight-holds-every-sword/input/rules/appearance-guard.json | DERIVED-KEEP | Tool-read rule/guard JSON; sync from master-canon.md, do not hand-edit after sync tool exists | Keep path; add derived note |
| DM-057 | novels/the-thirteenth-knight-holds-every-sword/input/rules/canon-facts.json | DERIVED-KEEP (tool-config) | Read by setting_audit/canon_check helpers for pinned facts; stale values cause drift | Keep path; sync from master-canon (Fase 3.2/3.5) |
| DM-058 | novels/the-thirteenth-knight-holds-every-sword/input/rules/lang-exceptions.json | DERIVED-KEEP | Tool-read rule/guard JSON; sync from master-canon.md, do not hand-edit after sync tool exists | Keep path; add derived note |
| DM-059 | novels/the-thirteenth-knight-holds-every-sword/input/rules/reveal-guard.json | DERIVED-KEEP | Tool-read rule/guard JSON; sync from master-canon.md, do not hand-edit after sync tool exists | Keep path; add derived note |
| DM-060 | novels/the-thirteenth-knight-holds-every-sword/input/rules/text-guard.json | DERIVED-KEEP | Tool-read rule/guard JSON; sync from master-canon.md, do not hand-edit after sync tool exists | Keep path; add derived note |
| DM-061 | novels/the-thirteenth-knight-holds-every-sword/input/rules/world-lock.json | DERIVED-KEEP | Tool-read rule/guard JSON; sync from master-canon.md, do not hand-edit after sync tool exists | Keep path; add derived note |
| DM-062 | novels/the-thirteenth-knight-holds-every-sword/input/rules/world-lock.md | DERIVED-KEEP | Human-readable rule mirror used by workflow/docs; derive from master-canon.md | Keep/sync or replace with pointer |
| DM-063 | novels/the-thirteenth-knight-holds-every-sword/input/style/audience.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-064 | novels/the-thirteenth-knight-holds-every-sword/input/style/banned.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-065 | novels/the-thirteenth-knight-holds-every-sword/input/style/capitalization.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-066 | novels/the-thirteenth-knight-holds-every-sword/input/style/profile.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-067 | novels/the-thirteenth-knight-holds-every-sword/input/style/style-pack.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |
| DM-068 | novels/the-thirteenth-knight-holds-every-sword/input/style/techniques.md | ABSORB->ARCHIVE | canon/outline/style source; absorbed into master-canon.md | Archive after 3.1 absorption confirmed |

Total: 68 files

## Tool-Coupled Paths (DO NOT MOVE before refactor/sync)
| Tool | Reads |
|---|---|
| common.py | input/rules/world-lock.json, input/bible/glossary.md |
| canon_check.py / chapter_canon / cast_check | input/rules/world-lock.json, text-guard.json |
| reveal_guard.py / card_check | input/rules/reveal-guard.json |
| appearance_check.py | input/rules/appearance-guard.json |
| lang_check.py | input/rules/lang-exceptions.json (if present) |
| battle_check.py | input/bible/equipment.md |
| epigraph_check.py | input/outline/epigraphs.md |
| genre_advisor/genre_check/feel_check | input/modules/genres/* |
| context_pack.py | input/rules/world-lock.md, bible/outline files |

## Conflicts / Decisions Needed
| ID | Issue | Impact | Proposed handling |
|---|---|---|---|
| DMC-001 | `bible/glossary.md` is tool-coupled but also canon source | cannot archive blindly | Absorb into master-canon.md, then keep derived glossary synced for tool or refactor common/cast_check |
| DMC-002 | `bible/equipment.md` referenced by battle_check | archive breaks check | Keep derived or refactor battle_check to read master-canon.md/derived JSON |
| DMC-003 | `outline/epigraphs.md` referenced by epigraph_check | archive breaks check | Keep derived or refactor tool |
| DMC-004 | `modules/genres/*` referenced by genre tools | archive breaks checks | Treat as tool-config; keep and align with master-canon.md |
| DMC-005 | `world-lock.json` currently conflicts with master-canon.md decisions (Vault Zerphinia-only, old names etc.) | canon drift | Sync in Fase 3.2 from master-canon.md (master-canon.md wins) |
| DMC-006 | Many bible/outline/style files duplicate master-canon.md after 3.1 | drift risk | Archive after absorption verification |