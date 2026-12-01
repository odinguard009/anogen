#!/usr/bin/env python3
"""One parser for a chapter's markdown, used by EVERY output format (epub, txt, html, rtf, docx, pdf, ...).

parse(md, fallback_title) -> (title, blocks). A block is one of:
  ("p", runs)        a paragraph; runs = [(text, bold, italic), ...]
  ("brk",)           a scene break (* * *)
  ("h2", text)       an inner heading
  ("quote", [runs])  an epigraph block: one runs-list per line
Standard library only. Language-neutral: it only knows markdown, not any language."""
import re

BREAK = re.compile(r"^\s*(?:(?:\*\s*){3,}|-{3,}|_{3,})\s*$")
_BOLD = re.compile(r"\*\*(.+?)\*\*|__(.+?)__")
_ITAL = re.compile(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])|(?<![\w_])_(?!\s)(.+?)(?<!\s)_(?![\w_])")


def runs(s):
    """Split one paragraph into (text, bold, italic) runs."""
    out = []

    def italics(text, bold):
        pos = 0
        for m in _ITAL.finditer(text):
            if m.start() > pos:
                out.append((text[pos:m.start()], bold, False))
            out.append((m.group(1) or m.group(2), bold, True))
            pos = m.end()
        if pos < len(text):
            out.append((text[pos:], bold, False))
    pos = 0
    for m in _BOLD.finditer(s):
        if m.start() > pos:
            italics(s[pos:m.start()], False)
        italics(m.group(1) or m.group(2), True)
        pos = m.end()
    if pos < len(s):
        italics(s[pos:], False)
    return [r for r in out if r[0]]


def plain(rs):
    return "".join(t for t, _, _ in rs)


def parse(md, fallback_title):
    lines = md.splitlines()
    title, i = fallback_title, 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].lstrip().startswith("#"):
        title = lines[i].lstrip("#").strip().replace("*", "").replace("_", " ").strip() or fallback_title
        i += 1
    blocks, buf, quote = [], [], []

    def flush():
        if buf:
            txt = " ".join(x.strip() for x in buf)
            if txt.startswith("#"):
                blocks.append(("h2", txt.lstrip("#").strip().replace("*", "")))
            else:
                blocks.append(("p", runs(txt)))
            buf.clear()

    def flush_quote():
        if quote:
            blocks.append(("quote", [runs(q) for q in quote if q]))
            quote.clear()
    for ln in lines[i:]:
        if ln.lstrip().startswith(">"):
            flush()
            quote.append(ln.lstrip()[1:].strip())
            continue
        flush_quote()
        if BREAK.match(ln):
            flush()
            blocks.append(("brk",))
        elif not ln.strip():
            flush()
        else:
            buf.append(ln)
    flush_quote()
    flush()
    return title, blocks
