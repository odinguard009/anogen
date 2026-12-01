#!/usr/bin/env python3
"""Optional tools a novel can order from the factory (input/modules.json). Nothing optional runs unless the novel lists it.
Available: genres  (genre_advisor.py input/arc genre check; genre_check.py chapter-window guard; genre section in the context pack)
           romance (romance_check.py pairs/stages guard; romance plan in the context pack)
Usage: modules.py list | on NAME | off NAME      (add --novel SLUG for another novel)"""
import json
import sys

from common import STORY, load_json, modules

AVAILABLE = {"genres": "genre advisor + genre guard (8 genres of the first novel: action, adventure, fantasy, comedy, horror, romance, mystery, shounen)",
             "romance": "romance pair/stage guard"}


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    on = modules()
    if cmd == "list":
        for k, v in AVAILABLE.items():
            print(f"{'ON ' if k in on else 'off'} {k}: {v}")
        for k in sorted(on - set(AVAILABLE)):
            print(f"ON  {k}: UNKNOWN module (the factory has no such tool yet; it must be built first)")
        return
    if cmd in ("on", "off") and len(sys.argv) > 2:
        name = sys.argv[2]
        if cmd == "on" and name not in AVAILABLE:
            sys.exit(f"the factory has no tool '{name}' yet. Available: {', '.join(AVAILABLE)}. A new genre system must be built first (docs/decisions.md).")
        d = load_json(STORY / "modules.json", {}) or {}
        cur = set(d.get("modules", []))
        cur = cur | {name} if cmd == "on" else cur - {name}
        d["modules"] = sorted(cur)
        (STORY / "modules.json").write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")
        if cmd == "on":  # create the ordered slot's files (headers only) so the layout check passes
            import layout_check
            layout_check.init(STORY.parent, layout_check.ordered_slots(STORY.parent))
        print(f"{name}: {cmd}")
        return
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
