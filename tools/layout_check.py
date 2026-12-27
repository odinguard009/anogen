#!/usr/bin/env python3
"""Standard layout check (owner order 2026-12-01; docs/standard.md). Every novel has the SAME files, each with one kind of content.

Usage: layout_check.py [--novel SLUG] [--headers] [--init] [--dir PATH]
  (no flag)  check the chosen novel against engine/layout.json: required files, no unknown files, contract header on line 2
             ("Kind: X | Owns: ... | Not here: ..." or "_kind" in JSON), fixed H2 headings, optional slots only when ordered
             (input/modules.json "slots" and "modules"), entry titles not repeated in two FACT files, long lines copied between files.
  --headers  insert a missing contract header into existing files (never touches the text below it)
  --init     create every missing required file with its header and 'unused' sections (a new novel, or a repair)
  --dir      with --init: build the novel skeleton in PATH instead of the chosen novel (used for templates/novel)
Exit: 0 ok (warnings allowed), 1 ERROR found. Standard library only."""
import json
import re
import sys
from pathlib import Path

import common
from common import REPO, ROOT

LAYOUT = json.loads((REPO / "engine" / "layout.json").read_text(encoding="utf-8"))
FILES = {f["path"]: f for f in LAYOUT["files"]}
DIRS = {d["path"]: d["kind"] for d in LAYOUT["dirs"]}
# files that are allowed without a contract (tool-owned or free-form); patterns are relative to the novel folder
EXTRA = [r"input/readme\.md", r"input/_archive/.*", r"input/style/style-lock\.sha256", r"input/outline/arc-\d+\.md", r"input/outline/world-pack-arc-\d+\.md", r"input/research/.*", r"process/engine\.json(\.bak)?",
         r"process/records/(variety-log\.json|audit\.json|reading-page-url\.txt|arc-digest-\d+\.md|canon-register\.jsonl|master-canon\.md|master-plan\.md|dependency-map\.md|owner-input-.*\.md|relationships\.md|template-.*\.md|fase-3-.*\.md|archive/.*)", r"process/drafts/.*",
         r"process/cache/.*", r"process/checks/[a-z0-9_]+\.py", r"output/.*", r".*/\.gitkeep"]
ORDERED_BY_MODULE = {"genres", "romance"}


def ordered_slots(base):
    try:
        d = json.loads((base / "input" / "modules.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        d = {}
    return set(d.get("slots", [])) | set(d.get("modules", []))


def stub(path, spec):
    """Text of a new file: contract header, fixed H2 sections as 'unused'."""
    if path.endswith(".json"):
        return None
    title = spec.get("title") or Path(path).stem.replace("-", " ").title()
    out = [f"# {title}", f"Kind: {spec['kind']} | Owns: {spec['owns']} | Not here: {spec['not_here']}", ""]
    for h in spec.get("h2") or []:
        out += [f"## {h}", "unused", ""]
    return "\n".join(out).rstrip("\n") + "\n"


def contract_ok(text, path, spec):
    if path.endswith(".json"):
        try:
            d = json.loads(text)
        except ValueError:
            return "invalid JSON"
        return "" if isinstance(d, dict) and d.get("_kind") == spec["kind"] else f"JSON needs \"_kind\": \"{spec['kind']}\" as a key"
    lines = text.splitlines()
    if not lines or not lines[0].startswith("# "):
        return "line 1 must be '# Title'"
    if len(lines) < 2 or not re.match(r"^Kind:\s*([A-Z]+)\s*\|\s*Owns:.+\|\s*Not here:", lines[1]):
        return "line 2 must be the contract 'Kind: X | Owns: ... | Not here: ...'"
    k = re.match(r"^Kind:\s*([A-Z]+)", lines[1]).group(1)
    return "" if k == spec["kind"] else f"kind is {k}, the layout says {spec['kind']}"


def with_header(text, path):
    """Return text with the contract header of `path` (a layout path such as process/records/state.md) on line 2.
    Used by tools that overwrite a standard file with text written by the AI, so the header is never lost."""
    spec = FILES[path]
    if contract_ok(text, path, spec) == "" or path.endswith(".json"):
        return text
    lines = text.splitlines()
    if not lines or not lines[0].startswith("# "):
        lines.insert(0, f"# {spec.get('title') or Path(path).stem.replace('-', ' ').title()}")
    head = f"Kind: {spec['kind']} | Owns: {spec['owns']} | Not here: {spec['not_here']}"
    if len(lines) > 1 and lines[1].startswith("Kind:"):
        lines[1] = head
    else:
        lines.insert(1, head)
    return "\n".join(lines).rstrip("\n") + "\n"


def h2_of(text):
    return [m.group(1).strip() for m in re.finditer(r"(?m)^##\s+(.+?)\s*$", text)]


def entry_titles(text):
    return [m.group(1).strip().lower() for m in re.finditer(r"(?m)^###\s+(.+?)\s*$", text)]


def check(base):
    out = []
    slots = ordered_slots(base)
    seen = set()  # actual existing paths
    allowed = set(FILES.keys())
    for path, spec in FILES.items():
        f = base / path
        slot = spec.get("slot")
        must = spec.get("required", True) or (slot in slots)
        actual_path = path
        if not f.is_file():
            # accept archive/active fallback (Fase 3 cleanup)
            alt = None
            alt_path = None
            if '/input/_archive/2026-12-27/' in path:
                alt_path = path.replace('/input/_archive/2026-12-27/', '/input/')
                alt = base / alt_path
            elif path.startswith('input/'):
                alt_path = 'input/_archive/2026-12-27/' + path[len('input/'):]
                alt = base / alt_path
            if alt is not None and alt.is_file():
                f = alt
                actual_path = alt_path
            elif must:
                out.append(("ERROR", path, "required file is missing" + (f" (slot '{slot}' is ordered in input/modules.json)" if slot else "")))
                continue
            else:
                continue
        if not must:
            out.append(("ERROR", path, f"optional slot '{slot}' is not ordered in input/modules.json (order it, or remove the file)"))
            continue
        seen.add(actual_path)
        # allow the counterpart location as not-extra
        if '/input/_archive/2026-12-27/' in path:
            allowed.add(path.replace('/input/_archive/2026-12-27/', '/input/'))
        elif path.startswith('input/'):
            allowed.add('input/_archive/2026-12-27/' + path[len('input/'):])
        text = f.read_text(encoding="utf-8")
        why = contract_ok(text, path, spec)
        if why:
            out.append(("ERROR", path, why))
        if "h2" in spec and path.endswith(".md"):
            got = h2_of(text)
            if got != spec["h2"]:
                out.append(("ERROR", path, f"H2 headings must be exactly {spec['h2']}, found {got}"))
    extra = [re.compile("^" + p + "$") for p in EXTRA]
    for p in sorted(base.rglob("*")):
        if not p.is_file() or "__pycache__" in p.parts:
            continue
        rel = p.relative_to(base).as_posix()
        if rel in allowed or any(e.match(rel) for e in extra):
            continue
        out.append(("ERROR", rel, "file is not in engine/layout.json (put its content in its home file, or add a slot)"))
    for d in DIRS:
        if not (base / d).is_dir():
            out.append(("ERROR", d, "standard folder is missing"))
    # C3: one entry title, one home (FACT files only)
    owners = {}
    for path, spec in FILES.items():
        _p = path
        if '/input/_archive/2026-12-27/' in path and not (base/_p).is_file():
            _p = path.replace('/input/_archive/2026-12-27/','/input/')
        elif path.startswith('input/') and not (base/_p).is_file():
            _p = 'input/_archive/2026-12-27/' + path[len('input/'):]
        if spec["kind"] == "FACT" and (base / _p).is_file() and _p in seen:
            for t in set(entry_titles((base / _p).read_text(encoding="utf-8"))):
                owners.setdefault(t, []).append(path)
    for t, ps in sorted(owners.items()):
        if len(ps) > 1:
            out.append(("ERROR", ps[0], f"entry title '{t}' is in {len(ps)} FACT files ({', '.join(ps)}): one fact, one home"))
    # long lines copied between input files (C2): WARNING, because merged old text can hold repeats that need the owner's eye
    lines = {}
    for path in seen:
        if path.startswith("input/") and path.endswith(".md"):
            for ln in (base / path).read_text(encoding="utf-8").splitlines():
                s = ln.strip()
                if len(s) >= 80 and not s.startswith(("|", "#")):
                    lines.setdefault(s, set()).add(path)
    dup = sorted((sorted(v), k) for k, v in lines.items() if len(v) > 1)
    if dup:
        out.append(("WARNING", dup[0][0][0], f"{len(dup)} long line(s) (80+ chars) appear in two input files, for example in {', '.join(dup[0][0])}: '{dup[0][1][:60]}...'"))
    # inbox items marked done need a pointer
    ib = base / "input" / "inbox.md"
    if not ib.is_file():
        ib = base / "input" / "_archive" / "2026-12-27" / "inbox.md"
    if ib.is_file():
        m = re.search(r"(?ms)^##\s+Processed\s*$(.*)", ib.read_text(encoding="utf-8"))
        bad = [l for l in (m.group(1).splitlines() if m else []) if l.strip().startswith("- ") and "->" not in l and "see:" not in l.lower()]
        if bad:
            out.append(("WARNING", "input/inbox.md", f"{len(bad)} processed idea(s) without a pointer to their home file ('-> file')"))
    return out


def add_headers(base):
    n = 0
    for path, spec in FILES.items():
        f = base / path
        if not f.is_file():
            continue
        text = f.read_text(encoding="utf-8")
        if contract_ok(text, path, spec) == "":
            continue
        if path.endswith(".json"):
            d = json.loads(text or "{}")
            if isinstance(d, dict):
                d = {"_kind": spec["kind"], **{k: v for k, v in d.items() if k != "_kind"}}
                f.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
                n += 1
            continue
        lines = text.splitlines()
        title = spec.get("title") or Path(path).stem.replace("-", " ").title()
        if not lines or not lines[0].startswith("# "):
            lines.insert(0, f"# {title}")
        lines = [l for l in lines[:2]] + [l for l in lines[2:]]
        if len(lines) < 2 or not lines[1].startswith("Kind:"):
            lines.insert(1, f"Kind: {spec['kind']} | Owns: {spec['owns']} | Not here: {spec['not_here']}")
        else:
            lines[1] = f"Kind: {spec['kind']} | Owns: {spec['owns']} | Not here: {spec['not_here']}"
        f.write_text("\n".join(lines).rstrip("\n") + "\n", encoding="utf-8", newline="\n")
        n += 1
    return n


def init(base, slots=()):
    made = 0
    for d in DIRS:
        (base / d).mkdir(parents=True, exist_ok=True)
        if not any((base / d).iterdir()):
            (base / d / ".gitkeep").write_text("", encoding="utf-8")
    for path, spec in FILES.items():
        f = base / path
        if f.exists() or not (spec.get("required", True) or spec.get("slot") in slots):
            continue
        f.parent.mkdir(parents=True, exist_ok=True)
        text = stub(path, spec)
        if text is None:  # json file: just the kind marker (a tool fills it later)
            text = json.dumps({"_kind": spec["kind"]}, indent=1) + "\n"
        f.write_text(text, encoding="utf-8", newline="\n")
        made += 1
    return made


def main():
    a = sys.argv[1:]
    base = ROOT
    if "--dir" in a:
        base = Path(a[a.index("--dir") + 1])
    if "--init" in a:
        print(f"created {init(base, ordered_slots(base))} file(s) in {base}")
        return 0
    if "--headers" in a:
        print(f"contract header added to {add_headers(base)} file(s)")
        return 0
    res = check(base)
    for lvl, where, msg in res:
        print(f"{lvl} {where}: {msg}")
    errs = sum(1 for r in res if r[0] == "ERROR")
    print(f"LAYOUT CHECK: {errs} error(s), {len(res) - errs} warning(s) ({base.name})")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
