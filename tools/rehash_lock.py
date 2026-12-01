#!/usr/bin/env python3
"""Recompute every style-lock hash (engine/style-lock.sha256 and novels/*/input/style/style-lock.sha256) after an ORDERED change to a
locked file. Usage: rehash_lock.py   (log the owner's order in the novel's process/decisions.md first)."""
import hashlib
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def main():
    for lock in [REPO / "engine" / "style-lock.sha256"] + sorted(REPO.glob("novels/*/input/style/style-lock.sha256")):
        out = []
        for line in lock.read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.startswith("#"):
                out.append(line)
                continue
            _, _, rel = line.partition("  ")
            f = REPO / rel.strip()
            h = hashlib.sha256(f.read_text(encoding="utf-8").replace("\r\n", "\n").encode("utf-8")).hexdigest()
            out.append(f"{h}  {rel.strip()}")
        lock.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
        print("rehashed", lock.relative_to(REPO))


if __name__ == "__main__":
    main()
