#!/usr/bin/env python3
"""Build the output formats a novel ordered (output_formats in input/modules.json settings; change with `novel.py set`).

Formats: epub, txt, md, html, rtf, docx (standard library only); odt, doc, pdf (need LibreOffice `soffice`; pdf falls back to
reportlab with a Unicode TTF font). Every format is built from the same chapter model (chapter_model.py), cumulative
chapters 1..arc end, and the same gate as the EPUB: only a complete arc (or --force on the owner's order).
Usage:
  export.py --arc K [--force] [--formats docx,pdf]     default formats = the novel's output_formats
  export.py --all-complete [--formats ...]
Exit: 0 built, 1 a format failed, 2 arc not complete.
"""
import argparse
import datetime
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

import chapter_model as cm
from common import OPS, OUT, OUTPUT_FORMATS, chapter_path, chapter_word, load_json, read, settings, story_language

TOOLS = Path(__file__).resolve().parent


def book(numbers):
    """[(title, blocks)] for every chapter."""
    out = []
    for n in numbers:
        p = chapter_path(n)
        if not p.exists():
            sys.exit(f"missing chapter file: {p.name}")
        out.append(cm.parse(read(p), f"{chapter_word()} {n}"))
    return out


def text_of(rs):
    return cm.plain(rs)


# ---------- standard-library builders ----------
def build_txt(chs, title, author, path):
    parts = [title, author, ""]
    for t, blocks in chs:
        parts += ["", "", t.upper(), ""]
        for b in blocks:
            if b[0] == "p":
                parts += [text_of(b[1]), ""]
            elif b[0] == "brk":
                parts += ["* * *", ""]
            elif b[0] == "h2":
                parts += [b[1], ""]
            else:
                parts += [text_of(q) for q in b[1]] + [""]
    path.write_text("\n".join(parts).rstrip() + "\n", encoding="utf-8")


def build_md(chs, title, author, path):
    parts = [f"# {title}", "", author, ""]
    for t, blocks in chs:
        parts += ["", f"## {t}", ""]
        for b in blocks:
            if b[0] == "p":
                parts += [md_runs(b[1]), ""]
            elif b[0] == "brk":
                parts += ["* * *", ""]
            elif b[0] == "h2":
                parts += [f"### {b[1]}", ""]
            else:
                parts += ["> " + md_runs(q) for q in b[1]] + [""]
    path.write_text("\n".join(parts).rstrip() + "\n", encoding="utf-8")


def md_runs(rs):
    out = ""
    for t, bold, ital in rs:
        out += ("***%s***" if bold and ital else "**%s**" if bold else "*%s*" if ital else "%s") % t
    return out


def html_runs(rs):
    out = ""
    for t, bold, ital in rs:
        t = escape(t)
        out += ("<strong><em>%s</em></strong>" if bold and ital else "<strong>%s</strong>" if bold else "<em>%s</em>" if ital else "%s") % t
    return out


def build_html(chs, title, author, path):
    body = [f"<h1>{escape(title)}</h1>", f"<p class='by'>{escape(author)}</p>", "<nav><ol>"]
    body += [f"<li><a href='#c{i}'>{escape(t)}</a></li>" for i, (t, _) in enumerate(chs, 1)] + ["</ol></nav>"]
    for i, (t, blocks) in enumerate(chs, 1):
        body.append(f"<h2 id='c{i}'>{escape(t)}</h2>")
        for b in blocks:
            if b[0] == "p":
                body.append("<p>" + html_runs(b[1]) + "</p>")
            elif b[0] == "brk":
                body.append("<p class='brk'>* * *</p>")
            elif b[0] == "h2":
                body.append("<h3>" + escape(b[1]) + "</h3>")
            else:
                body.append("<blockquote>" + "".join("<p>" + html_runs(q) + "</p>" for q in b[1]) + "</blockquote>")
    page = (f"<!doctype html>\n<html lang=\"{story_language()}\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            f"<title>{escape(title)}</title><style>body{{font-family:serif;line-height:1.6;max-width:42em;margin:0 auto;padding:1em}}"
            "h1,h2,.by,.brk{text-align:center}blockquote{font-style:italic;text-align:center}</style></head><body>\n" + "\n".join(body) + "\n</body></html>\n")
    path.write_text(page, encoding="utf-8")


def rtf_esc(s):
    out = []
    for ch in s:
        o = ord(ch)
        if ch in "\\{}":
            out.append("\\" + ch)
        elif o < 128:
            out.append(ch)
        else:
            if o > 0xFFFF:
                o -= 0x10000
                for u in (0xD800 + (o >> 10), 0xDC00 + (o & 0x3FF)):
                    out.append(f"\\u{u - 65536 if u > 32767 else u}?")
            else:
                out.append(f"\\u{o - 65536 if o > 32767 else o}?")
    return "".join(out)


def rtf_runs(rs):
    out = ""
    for t, bold, ital in rs:
        s = rtf_esc(t)
        if ital:
            s = "{\\i " + s + "}"
        if bold:
            s = "{\\b " + s + "}"
        out += s
    return out


def build_rtf(chs, title, author, path):
    o = ["{\\rtf1\\ansi\\ansicpg1252\\deff0{\\fonttbl{\\f0\\froman Times New Roman;}}\\f0\\fs24",
         "\\pard\\qc{\\b\\fs40 " + rtf_esc(title) + "}\\par\\qc " + rtf_esc(author) + "\\par"]
    for t, blocks in chs:
        o.append("\\page\\pard\\qc{\\b\\fs32 " + rtf_esc(t) + "}\\par\\par")
        for b in blocks:
            if b[0] == "p":
                o.append("\\pard\\sa180 " + rtf_runs(b[1]) + "\\par")
            elif b[0] == "brk":
                o.append("\\pard\\qc * * *\\par")
            elif b[0] == "h2":
                o.append("\\pard\\qc{\\b " + rtf_esc(b[1]) + "}\\par")
            else:
                for q in b[1]:
                    o.append("\\pard\\qc{\\i " + rtf_runs(q) + "}\\par")
    o.append("}")
    path.write_text("\n".join(o) + "\n", encoding="ascii")


W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'


def d_runs(rs):
    out = []
    for t, bold, ital in rs:
        pr = ("<w:b/>" if bold else "") + ("<w:i/>" if ital else "")
        out.append(f'<w:r>{"<w:rPr>" + pr + "</w:rPr>" if pr else ""}<w:t xml:space="preserve">{escape(t)}</w:t></w:r>')
    return "".join(out)


def d_para(style, runs_xml, extra=""):
    return f'<w:p><w:pPr><w:pStyle w:val="{style}"/>{extra}</w:pPr>{runs_xml}</w:p>'


def build_docx(chs, title, author, path):
    lang = story_language()
    body = [d_para("Title", d_runs([(title, False, False)])), d_para("Subtitle", d_runs([(author, False, False)]))]
    for t, blocks in chs:
        body.append(d_para("Heading1", d_runs([(t, False, False)]), "<w:pageBreakBefore/>"))
        for b in blocks:
            if b[0] == "p":
                body.append(d_para("Normal", d_runs(b[1])))
            elif b[0] == "brk":
                body.append(d_para("SceneBreak", d_runs([("* * *", False, False)]), "<w:jc w:val=\"center\"/>"))
            elif b[0] == "h2":
                body.append(d_para("Heading2", d_runs([(b[1], False, False)])))
            else:
                body += [d_para("Quote", d_runs(q)) for q in b[1]]
    doc = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:document {W}><w:body>' + "".join(body) +
           '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="708" w:footer="708" w:gutter="0"/></w:sectPr></w:body></w:document>')

    def style(sid, name, ppr="", rpr="", based="Normal"):
        return (f'<w:style w:type="paragraph" w:styleId="{sid}"><w:name w:val="{name}"/><w:basedOn w:val="{based}"/><w:qFormat/>'
                f'<w:pPr>{ppr}</w:pPr><w:rPr>{rpr}</w:rPr></w:style>')
    styles = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:styles {W}><w:docDefaults><w:rPrDefault><w:rPr>'
              f'<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:sz w:val="24"/><w:lang w:val="{lang}"/></w:rPr></w:rPrDefault>'
              '<w:pPrDefault><w:pPr><w:spacing w:after="160" w:line="276" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
              '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>' +
              style("Title", "Title", '<w:jc w:val="center"/><w:spacing w:before="3000" w:after="240"/>', '<w:b/><w:sz w:val="56"/>') +
              style("Subtitle", "Subtitle", '<w:jc w:val="center"/>', '<w:sz w:val="28"/>') +
              style("Heading1", "heading 1", '<w:keepNext/><w:jc w:val="center"/><w:spacing w:before="480" w:after="360"/><w:outlineLvl w:val="0"/>', '<w:b/><w:sz w:val="36"/>') +
              style("Heading2", "heading 2", '<w:keepNext/><w:jc w:val="center"/><w:outlineLvl w:val="1"/>', '<w:b/><w:sz w:val="28"/>') +
              style("SceneBreak", "Scene Break", '<w:jc w:val="center"/><w:spacing w:before="240" w:after="240"/>') +
              style("Quote", "Quote", '<w:ind w:left="1134" w:right="1134"/><w:jc w:val="center"/>', '<w:i/>') + '</w:styles>')
    ct = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'
          '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
          '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
          '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
            '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>')
    drels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
             '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>')
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    core = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
            f'<dc:title>{escape(title)}</dc:title><dc:creator>{escape(author)}</dc:creator><dc:language>{lang}</dc:language>'
            f'<dcterms:created xsi:type="dcterms:W3CDTF">{now}</dcterms:created></cp:coreProperties>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct)
        z.writestr("_rels/.rels", rels)
        z.writestr("word/document.xml", doc)
        z.writestr("word/styles.xml", styles)
        z.writestr("word/_rels/document.xml.rels", drels)
        z.writestr("docProps/core.xml", core)


# ---------- LibreOffice / reportlab builders ----------
def soffice():
    return shutil.which("soffice") or shutil.which("libreoffice")


def convert_with_office(docx, fmt, path):
    so = soffice()
    if not so:
        sys.exit(f"ERROR: format '{fmt}' needs LibreOffice (soffice), which is not installed here. Install it, or order docx instead.")
    filt = {"pdf": "pdf", "odt": "odt", "doc": "doc:MS Word 97"}[fmt]
    with tempfile.TemporaryDirectory() as td:
        r = subprocess.run([so, f"-env:UserInstallation=file://{td}/profile", "--headless", "--convert-to", filt, "--outdir", td, str(docx)],
                           capture_output=True, text=True, timeout=300)
        made = Path(td) / (docx.stem + "." + fmt)
        if r.returncode != 0 or not made.exists():
            sys.exit(f"ERROR: LibreOffice could not make {fmt}: {(r.stdout + r.stderr).strip()[-300:]}")
        shutil.copyfile(made, path)


def find_ttf():
    for d in ("/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/dejavu", "/usr/share/fonts/truetype/noto", "/Library/Fonts", "C:/Windows/Fonts"):
        reg = Path(d) / "DejaVuSerif.ttf"
        if reg.exists():
            return reg, (Path(d) / "DejaVuSerif-Bold.ttf"), (Path(d) / "DejaVuSerif-Italic.ttf")
    return None


def build_pdf_reportlab(chs, title, author, path):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import ParagraphStyle
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer
    except ImportError:
        sys.exit("ERROR: pdf needs LibreOffice (soffice) or the python package reportlab; neither is installed.")
    ttf = find_ttf()
    if not ttf:
        sys.exit("ERROR: pdf through reportlab needs a Unicode TTF font (DejaVu Serif); none found. Install LibreOffice or the font.")
    pdfmetrics.registerFont(TTFont("Body", str(ttf[0])))
    fam = {"normal": "Body", "bold": "Body", "italic": "Body", "boldItalic": "Body"}
    if ttf[1].exists():
        pdfmetrics.registerFont(TTFont("Body-B", str(ttf[1]))); fam["bold"] = "Body-B"
    if ttf[2].exists():
        pdfmetrics.registerFont(TTFont("Body-I", str(ttf[2]))); fam["italic"] = "Body-I"
    pdfmetrics.registerFontFamily("Body", **fam)
    from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
    base = ParagraphStyle("b", fontName="Body", fontSize=11, leading=16, spaceAfter=8, alignment=TA_JUSTIFY)
    ctr = ParagraphStyle("c", parent=base, alignment=TA_CENTER)
    h1 = ParagraphStyle("h1", parent=ctr, fontSize=18, leading=24, spaceAfter=18)

    def rl(rs):
        o = ""
        for t, bold, ital in rs:
            t = escape(t)
            if ital:
                t = f"<i>{t}</i>"
            if bold:
                t = f"<b>{t}</b>"
            o += t
        return o
    st = [Spacer(1, 200), Paragraph(escape(title), ParagraphStyle("t", parent=h1, fontSize=26, leading=32)), Paragraph(escape(author), ctr)]
    for t, blocks in chs:
        st += [PageBreak(), Paragraph(escape(t), h1)]
        for b in blocks:
            if b[0] == "p":
                st.append(Paragraph(rl(b[1]), base))
            elif b[0] == "brk":
                st.append(Paragraph("* * *", ctr))
            elif b[0] == "h2":
                st.append(Paragraph(escape(b[1]), ctr))
            else:
                st += [Paragraph(rl(q), ctr) for q in b[1]]
    SimpleDocTemplate(str(path), pagesize=A4, title=title, author=author).build(st)


# ---------- verify ----------
def verify(path, fmt):
    """Open what was written; a file that exists but cannot be opened is a failure."""
    if not path.exists() or path.stat().st_size < 100:
        return "file missing or empty"
    head = path.read_bytes()[:8]
    if fmt in ("docx", "odt", "epub"):
        try:
            with zipfile.ZipFile(path) as z:
                if z.testzip():
                    return "corrupt zip"
                from xml.etree import ElementTree as ET
                for n in z.namelist():
                    if n.endswith(".xml") or n.endswith(".rels") or n.endswith(".xhtml"):
                        ET.fromstring(z.read(n))
        except Exception as e:
            return f"cannot open: {e}"
    elif fmt == "pdf" and not head.startswith(b"%PDF"):
        return "not a PDF"
    elif fmt == "doc" and head[:4] != b"\xd0\xcf\x11\xe0":
        return "not an MS Word 97 file"
    elif fmt == "rtf" and not head.startswith(b"{\\rtf"):
        return "not RTF"
    elif fmt in ("txt", "md", "html"):
        path.read_text(encoding="utf-8")
    return ""


def build_format(fmt, chs, title, author, out_base, arc_args):
    path = out_base.with_suffix("." + fmt)
    if fmt == "epub":
        r = subprocess.run([sys.executable, str(TOOLS / "build_epub.py")] + arc_args, capture_output=True, text=True)
        if r.returncode != 0:
            return None, (r.stdout + r.stderr).strip()[-300:]
        return path, ""
    simple = {"txt": build_txt, "md": build_md, "html": build_html, "rtf": build_rtf}
    OUT.mkdir(parents=True, exist_ok=True)
    if fmt in simple:
        simple[fmt](chs, title, author, path)
    elif fmt == "docx":
        build_docx(chs, title, author, path)
    elif fmt in ("odt", "doc", "pdf"):
        if soffice():
            with tempfile.TemporaryDirectory() as td:
                tmp = Path(td) / out_base.name
                build_docx(chs, title, author, tmp.with_suffix(".docx"))
                convert_with_office(tmp.with_suffix(".docx"), fmt, path)
        elif fmt == "pdf":
            build_pdf_reportlab(chs, title, author, path)
        else:
            convert_with_office(path, fmt, path)  # exits with the clear message
    return path, ""


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--arc", type=int)
    g.add_argument("--all-complete", action="store_true")
    g.add_argument("--upto", type=int, help="partial release: chapters 1..N as chapters-1-N (owner order 2026-12-15)")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--formats", default="")
    a = ap.parse_args()
    st = settings()
    fmts = [x.strip().lower() for x in (a.formats or st.get("output_formats", "epub")).split(",") if x.strip()]
    bad = [x for x in fmts if x not in OUTPUT_FORMATS]
    if bad:
        sys.exit(f"ERROR: unknown format {bad}; available: {', '.join(OUTPUT_FORMATS)}")
    if a.upto is not None:
        if a.upto < 1:
            sys.exit("--upto must be 1 or more")
        chs = book(list(range(1, a.upto + 1)))
        title = f"{st['title']} - chapters 1-{a.upto}"
        code = 0
        for fmt in fmts:
            try:
                path, err = build_format(fmt, chs, title, st["author"], OUT / f"chapters-1-{a.upto}", ["--range", f"1-{a.upto}"])
            except SystemExit as e:
                path, err = None, str(e.code)
            bad = err or (verify(path, fmt) if path else "not built")
            print(f"{'FAIL' if bad else 'OK'}: {fmt} chapters 1-{a.upto}" + (f": {bad}" if bad else f" -> {path}"))
            code = code or (1 if bad else 0)
        sys.exit(code)
    arcs = load_json(OPS / "engine.json", {}).get("arcs", {})
    ks = [a.arc] if a.arc is not None else sorted(int(k) for k, v in arcs.items() if v.get("status") == "complete")
    code = 0
    for k in ks:
        arc = arcs.get(str(k))
        if not arc:
            sys.exit(f"arc {k} is not planned")
        if arc["status"] != "complete" and not a.force:
            print(f"GATE: arc {k} is '{arc['status']}', not complete. Nothing built.")
            sys.exit(2)
        title = f"{st['title']} - {arc.get('name') or 'Arc ' + str(k)}"
        chs = book(list(range(1, arc["end"] + 1)))
        for fmt in fmts:
            try:
                path, err = build_format(fmt, chs, title, st["author"], OUT / f"arc-{k}", ["--arc", str(k)] + (["--force"] if a.force else []))
            except SystemExit as e:   # one failing format must not hide the others
                path, err = None, str(e.code)
            bad = err or (verify(path, fmt) if path else "not built")
            print(f"{'FAIL' if bad else 'OK'}: {fmt} arc {k}" + (f": {bad}" if bad else f" -> {path}"))
            if not bad and fmt != "epub" and st.get("output_dir", "").strip():   # same copy-out the EPUB does (build_epub.publish)
                import build_epub
                build_epub.publish(path)
            code = code or (1 if bad else 0)
    sys.exit(code)


if __name__ == "__main__":
    main()
