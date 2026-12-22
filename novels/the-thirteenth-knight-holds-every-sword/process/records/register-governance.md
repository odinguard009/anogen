# Register Governance
Kind: RECORD | Owns: register/governance rules for input records | Not here: canon -> input/; chapter logs -> chapter-log.md
Code: GOV-001

Kind: PROCESS | Owns: how canon input is registered | Not here: the register entries themselves

Canon register (single source): `novels/the-thirteenth-knight-holds-every-sword/process/records/canon-register.md` and `.../canon-register.jsonl`. Both must contain the same entry for the same ID.

## Rule
- Every canon input fact, rule, decision, scene record, and plan in any `input/` or `process/` file must have a register ID.
- No unregistered canon input. New input gets the next ID before/when it is added.

## ID format
- `CR-` + zero-padded number, at least 4 digits (e.g. `CR-0001`, `CR-5214`).
- IDs are unique and never reused. Next ID = highest existing numeric ID + 1.
- Check the current tail: `canon-register.jsonl` last line, or the "Total entries" line in `canon-register.md`.

## Required fields
| Field | Meaning |
|---|---|
| `ID` | Register ID (`CR-####`). |
| `type` | Entry type (e.g. `RULE`, `OUTLINE`, `DECISION`, `SCENE`, `PLAN`, `FACT`, `PROCESS`). Use the clearest existing type; do not invent near-duplicates. |
| `source` | Repo-relative source file/path that owns the input (e.g. `novels/.../input/rules/world-lock.md`). |
| `fact` | The canon input stated in one clear line (the rule/decision/scene fact/plan item). |
| `status` | `active`, `proposed`, `superseded`, or `retired` (match canon status when relevant). |
| `date` | Date added/confirmed (`YYYY-MM-DD`). |

Optional compat field: `key` (legacy JSONL field; keep empty unless needed).

Storage: `canon-register.jsonl` is the machine record and must include all required fields. `canon-register.md` is the human index (current table columns: ID, Type, Source, Fact); keep it in sync for the same ID.

## How to add an entry
1. Confirm the fact/rule/decision/scene/plan is canon input (not a scratch note).
2. Pick the next ID (highest + 1). Do not guess if others may be editing; recheck tail.
3. Add the entry to `canon-register.jsonl` (one JSON object per line) with all required fields.
4. Add the matching row to `canon-register.md` table (same ID/type/source/fact). Keep the MD "Total entries" count in sync.
5. If the source file is the input itself, include the register ID in that source where practical (e.g. header/note/field) so the input is visibly registered.
6. Run a quick sanity check: IDs unique, JSONL and MD counts match, no duplicate ID.

## Safe helper
Use the script (dry-run first if unsure):

```powershell
python tools/register_input.py --type RULE --source novels/the-thirteenth-knight-holds-every-sword/input/rules/world-lock.md --fact "..." --status active --date 2026-12-18
```

The script appends to JSONL and MD using the next ID and updates the total.
