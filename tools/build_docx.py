#!/usr/bin/env python3
"""Build a DOCX with python-docx (same chapter source as build_epub).

Usage:
  build_docx.py --arc K [--force]
  build_docx.py --range A-B [--force]
Gate: an arc is built only if its status is 'complete' in process/engine.json (exit 2 otherwise).
"""
from __future__ import annotations
import argparse
import sys
from pathlib import Path

from common import OUT, OPS, chapter_path, chapter_word, load_json, read, settings

try:
    from docx import Document
    from docx.shared import Pt
except Exception as e:
    raise SystemExit("python-docx is required: pip install python-docx") from e

import chapter_model


def arc_status(arc):
    data = load_json(OPS / "engine.json", {})
    for a in data.get("arcs", []):
        if a.get("arc") == arc:
            return a.get("status", "planned")
    return "planned"


def chapters_for_arc(arc):
    s = settings()
    per = int(s.get("chapters_per_arc") or 50)
    start = (arc - 1) * per + 1
    return list(range(start, start + per))


def build(numbers, out_path: Path, book_title: str, author: str):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)

    p = doc.add_paragraph(); p.alignment = 1
    r = p.add_run(book_title); r.bold = True; r.font.size = Pt(20)
    p = doc.add_paragraph(); p.alignment = 1
    r = p.add_run(f"Chapters {numbers[0]}-{numbers[-1]}"); r.font.size = Pt(14)
    p = doc.add_paragraph(); p.alignment = 1
    r = p.add_run(author); r.italic = True; r.font.size = Pt(11)
    doc.add_page_break()

    for n in numbers:
        cp = chapter_path(n)
        if not cp.exists():
            sys.exit(f"missing chapter file: {cp.name}")
        md = read(cp)
        title, blocks = chapter_model.parse(md, f"{chapter_word()} {n}")
        h = doc.add_paragraph(); run = h.add_run(title); run.bold = True; run.font.size = Pt(16)
        for b in blocks:
            if b[0] == "p":
                para = doc.add_paragraph()
                for t, bold, ital in b[1]:
                    rr = para.add_run(t)
                    rr.bold = bool(bold)
                    rr.italic = bool(ital)
            elif b[0] == "brk":
                para = doc.add_paragraph("* * *"); para.alignment = 1
            elif b[0] == "h2":
                para = doc.add_paragraph(); rr = para.add_run(b[1]); rr.bold = True; rr.font.size = Pt(13)
            else:  # epigraph
                for q in b[1]:
                    para = doc.add_paragraph(); para.paragraph_format.left_indent = Pt(24)
                    for t, bold, ital in q:
                        rr = para.add_run(t); rr.italic = True; rr.bold = bool(bold)
        if n != numbers[-1]:
            doc.add_page_break()
    doc.save(out_path)
    return out_path


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--arc", type=int)
    g.add_argument("--range")
    g.add_argument("--all-complete", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--out")
    args = ap.parse_args()

    s = settings()
    book = s.get("title") or "Novel"
    author = s.get("author") or ""

    if args.arc:
        st = arc_status(args.arc)
        if st != "complete" and not args.force:
            sys.exit(f"arc {args.arc} is '{st}' (need complete). Use --force for a partial build.")
        numbers = chapters_for_arc(args.arc)
        out = Path(args.out) if args.out else OUT / "books" / f"arc-{args.arc}.docx"
        label = f"arc {args.arc}"
    elif args.range:
        a, b = (int(x) for x in args.range.split("-", 1))
        numbers = list(range(a, b + 1))
        out = Path(args.out) if args.out else OUT / "books" / f"chapters-{a}-{b}.docx"
        label = f"chapters {a}-{b}"
    else:
        # all complete arcs
        data = load_json(OPS / "engine.json", {})
        built = 0
        for a in data.get("arcs", []):
            if a.get("status") == "complete":
                arc = int(a["arc"])
                nums = chapters_for_arc(arc)
                outp = OUT / "books" / f"arc-{arc}.docx"
                build(nums, outp, book, author)
                print(f"Published {outp}")
                built += 1
        if not built:
            print("no complete arcs")
        return

    out.parent.mkdir(parents=True, exist_ok=True)
    build(numbers, out, book, author)
    print(f"Published {out}")


if __name__ == "__main__":
    main()
