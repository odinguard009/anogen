"""Shared helpers for the Anogen tools. Standard library only. No AI calls."""
import hashlib
import json
import os
import sys
import re
import shutil
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")


def _resolve():
    """Return (REPO, ROOT, ENGINE, LOCK_DIR, error).

    REPO     git work tree (holds tools/, engine/, templates/, novels/)
    ROOT     the active novel folder (input/, process/, output/ live here)
    ENGINE   engine-level shared files (prices.json)
    LOCK_DIR where the lock lives (per novel by default; novels/ with ANOGEN_LOCK_SCOPE=global)
    ANOGEN_ROOT (tests, scratch copies) wins and keeps the old flat layout: everything under that folder.
    Otherwise: ANOGEN_NOVEL, then novels/active; a repo with no novels/ folder keeps the old flat layout.
    """
    if "--novel" in sys.argv:  # any tool: `--novel <slug>` selects the novel for this run (also passed to child tools)
        i = sys.argv.index("--novel")
        if i + 1 < len(sys.argv):
            os.environ["ANOGEN_NOVEL"] = sys.argv[i + 1]
            del sys.argv[i:i + 2]
    env = os.environ.get("ANOGEN_ROOT")
    if env:
        r = Path(env)
        return r, r, r / "process", r / "process" / "cache", ""
    repo = TOOLS.parent
    novels = repo / "novels"
    engine = repo / "engine"
    if not novels.is_dir():
        return repo, repo, repo / "process", repo / "process" / "cache", ""
    slug = (os.environ.get("ANOGEN_NOVEL") or read(novels / "active")).strip()
    if not slug:
        return repo, novels / "_none", engine, novels, "no active novel: run `python3 tools/novel.py use <slug>` (see `novel.py list`)"
    if not SLUG_RE.match(slug) or not (novels / slug).is_dir():
        return repo, novels / "_none", engine, novels, f"novel '{slug}' not found in novels/ (see `novel.py list`)"
    # lock scope: "novel" (default: one lock per novel, so two sessions may write two different novels at once) or "global" (ANOGEN_LOCK_SCOPE=global: one lock for all novels)
    lock_dir = novels / slug / "process" / "cache" if os.environ.get("ANOGEN_LOCK_SCOPE", "novel") != "global" else novels
    return repo, novels / slug, engine, lock_dir, ""


DEFAULTS = {
    "title": "Untitled Serial",
    "author": "Anogen",
    "chapter_words_min": "2000",
    "chapter_words_max": "3000",
    "context_pack_max_chars": "40000",
    "repeat_window": "5",
    "arc_default_max": "50",
    "arc_min": "25",
    "arc_max": "60",
    "novel_min_chapters": "600",
    "novel_max_chapters": "1000",
    "story_language": "en",       # language the chapters are written in (owner's choice per novel; Latin-script codes only, see LATIN_LANGS)
    "chapter_word": "Chapter",    # the word in the chapter heading: "# Chapter 1: Title" (for example "Bab" for Indonesian)
    "output_formats": "epub",     # what the novel orders as output: epub, txt, md, html, rtf, docx, odt, doc, pdf
}
# Languages whose script this engine can count words in (Latin letters). Others are refused, not passed silently.
LATIN_LANGS = {"en": "English", "id": "Indonesian", "ms": "Malay", "es": "Spanish", "fr": "French", "de": "German",
               "it": "Italian", "pt": "Portuguese", "nl": "Dutch", "tr": "Turkish", "pl": "Polish", "sv": "Swedish",
               "da": "Danish", "no": "Norwegian", "fi": "Finnish", "cs": "Czech", "ro": "Romanian", "tl": "Filipino"}
OUTPUT_FORMATS = ("epub", "txt", "md", "html", "rtf", "docx", "odt", "doc", "pdf")

_CH_RE = re.compile(r"^chapter-(\d+)\.md$")
WORD_RE = re.compile(r"[A-Za-z0-9À-ɏ]+(?:['’\-][A-Za-z0-9À-ɏ]+)*")
SENT_RE = re.compile(r"(?<=[.!?…])[\"”’')\]]*\s+")
_BREAK_RE = re.compile(r"^\s*(?:(?:\*\s*){3,}|-{3,}|_{3,})\s*$")


def decode_mixed(raw):
    """Decode bytes as UTF-8; any line that is not valid UTF-8 is read as Windows-1252 (a PowerShell Add-Content leftover)."""
    try:
        return raw.decode("utf-8"), 0
    except UnicodeDecodeError:
        out, bad = [], 0
        for ln in raw.split(b"\n"):
            try:
                out.append(ln.decode("utf-8"))
            except UnicodeDecodeError:
                bad += 1
                out.append(ln.decode("cp1252", errors="replace"))
        return "\n".join(out), bad


def normalize_utf8(path):
    """Rewrite a text file as clean UTF-8 if it holds mixed encodings. Returns the number of lines fixed."""
    p = Path(path)
    text, bad = decode_mixed(p.read_bytes())
    clean = text.replace("\r\n", "\n").replace("\r", "")  # stray CR (e.g. "\r\r\n") makes line numbers lie
    if bad or clean != text:
        p.write_bytes(clean.encode("utf-8"))
    return bad


def read(path, default=""):
    p = Path(path)
    try:
        text, bad = decode_mixed(p.read_bytes())
    except (FileNotFoundError, IsADirectoryError):
        # archive fallback for novel input files moved during Fase 3 cleanup
        try:
            s = str(p).replace('\\','/')
            marker = '/input/'
            if '/input/_archive/' not in s and marker in s:
                base, rel = s.split(marker, 1)
                alt = Path(base + '/input/_archive/2026-12-27/' + rel)
                text, bad = decode_mixed(alt.read_bytes())
            else:
                return default
        except (FileNotFoundError, IsADirectoryError):
            return default
    if bad:
        print(f"WARNING: {path} is not valid UTF-8 ({bad} lines read as Windows-1252); run python3 tools/save.py to normalize it", file=sys.stderr)
    # A Windows checkout (core.autocrlf) makes every line end CRLF: paragraph splits on a blank line then find nothing and the checks go blind.
    return text.replace(chr(13) + chr(10), chr(10)) if chr(13) in text else text




REPO, ROOT, ENGINE, LOCK_DIR, NOVEL_ERROR = _resolve()
if NOVEL_ERROR and not os.environ.get("ANOGEN_NO_NOVEL_OK"):
    raise SystemExit("ERROR: " + NOVEL_ERROR)
# The three groups of a novel (docs/standard.md): INPUT (what the owner decides), PROCESS (what changes per chapter), OUTPUT (the product).
STORY = ROOT / "input"
RULES = STORY / "rules"
BIBLE = STORY / "bible"
STYLE = STORY / "style"
OUTLINE = STORY / "outline"
MODDIR = STORY / "modules"
OPS = ROOT / "process"
RECORDS = OPS / "records"
DRAFTS = OPS / "drafts"
CACHE = OPS / "cache"
OUTPUT = ROOT / "output"
CHAPTERS = OUTPUT / "chapters"
OUT = OUTPUT / "books"
PAGE = OUTPUT / "reading-page"


def write(path, text, backup=False):
    """Atomic write: temp file in the same folder, then os.replace (a crash never leaves a half file).
    backup=True keeps the previous version as <name>.bak."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    if backup and p.exists():
        shutil.copyfile(p, p.with_name(p.name + ".bak"))
    tmp = p.with_name(f".{p.name}.tmp{os.getpid()}")
    try:
        tmp.write_bytes(text.encode("utf-8"))
        os.replace(tmp, p)
    finally:
        if tmp.exists():
            tmp.unlink()


def load_json(path, default):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default
    except ValueError as e:
        raise SystemExit(f"ERROR: {path} is not valid JSON ({e}). Fix it; nothing was overwritten.")


def save_json(path, data, backup=False):
    write(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n", backup=backup)


def file_hash(path):
    """Short content hash of a file ('' if missing). Used to know whether a reviewed chapter changed."""
    try:
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:16]
    except FileNotFoundError:
        return ""


def chapter_files():
    out = []
    if CHAPTERS.is_dir():
        for p in CHAPTERS.iterdir():
            m = _CH_RE.match(p.name)
            if m:
                out.append((int(m.group(1)), p))
    return sorted(out)


def chapter_path(n):
    return CHAPTERS / f"chapter-{n:03d}.md"


def next_chapter_number():
    """Lowest chapter number that does not exist yet (fills gaps first)."""
    n = 1
    while chapter_path(n).exists():
        n += 1
    return n


def story_language():
    return settings().get("story_language", "en").strip().lower()


def chapter_word():
    return settings().get("chapter_word", "Chapter").strip() or "Chapter"


def heading_re():
    return re.compile(r"^#\s+" + re.escape(chapter_word()) + r"\s+(\d+):\s+\S.*$")


def heading_issue(text, n=None):
    """'' if the first non-empty line is `# Chapter N: Title` (N = n when given), else the reason (owner order 2026-11-25)."""
    first = next((ln.strip() for ln in text.splitlines() if ln.strip()), "")
    m = heading_re().match(first)
    cw = chapter_word()
    if not m:
        return f"first line must be '# {cw} N: Title' (example: # {cw} 1: Forty Minutes of Grass)"
    if n is not None and int(m.group(1)) != n:
        return f"heading says {cw} {m.group(1)} but the file is chapter {n}"
    return ""


def chapter_title(text, fallback=""):
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("#"):
            return s.lstrip("#").strip()
        if s:
            break
    return fallback


def body_text(text):
    """Chapter text without the leading title line."""
    lines = text.splitlines()
    i = 0
    while i < len(lines) and (not lines[i].strip() or lines[i].lstrip().startswith("#")):
        i += 1
    return "\n".join(lines[i:])


def clean_body(text):
    """Body without scene-break lines and emphasis marks (for counting and analysis)."""
    kept = [ln for ln in body_text(text).splitlines()
            if not _BREAK_RE.match(ln) and not ln.lstrip().startswith(">")]
    return "\n".join(kept).replace("*", "")


def words(text):
    return WORD_RE.findall(text)


def word_count(text):
    return len(words(clean_body(text)))


def sentences(text):
    parts = SENT_RE.split(text.strip())
    return [p.strip() for p in parts if p.strip()]


def _modules_file():
    return load_json(STORY / "modules.json", {}) or {}


def settings():
    """Production settings of the chosen novel: factory DEFAULTS overridden by input/modules.json "settings"."""
    d = dict(DEFAULTS)
    for k, v in (_modules_file().get("settings") or {}).items():
        d[k] = str(v)
    return d


WORDS_MIN_FLOOR = 2000  # owner order 2026-11-26, rule E4: never lower, whatever a brief says


def chapter_word_range(n=None):
    """(min, max) words for chapter n. The novel may raise the maximum for single chapters in input/rules/text-guard.json
    `length_max_by_chapter` (owner order 2026-12-15: chapter 1 may run to 3000 words); the floor never changes."""
    lo, hi = setting_int("chapter_words_min"), setting_int("chapter_words_max")
    try:
        ex = (load_json(RULES / "text-guard.json", {}) or {}).get("length_max_by_chapter", {}) or {}
        if n is not None and str(n) in ex:
            hi = max(hi, int(ex[str(n)]))
    except Exception:
        pass
    return lo, hi


def setting_int(key):
    s = settings()
    try:
        v = int(s[key])
        if key == "chapter_words_min":
            v = max(v, WORDS_MIN_FLOOR)
        return v
    except (ValueError, KeyError):
        return int(DEFAULTS[key])


def canon_names():
    """Registered names: the lines '- Name | home file | meaning' under '## Names' in input/bible/glossary.md."""
    names = set()
    txt = read(BIBLE / "glossary.md")
    m = re.search(r"(?ms)^##\s+Names\s*$(.*?)(?=^##\s|\Z)", txt)
    for line in (m.group(1).splitlines() if m else []):
        s = line.strip()
        if s.startswith("- "):
            name = s[2:].split("|")[0].strip()
            if name:
                names.add(name)
    return names


_NAME_STOP = {"of", "the", "a", "an", "and", "de", "von", "van", "la", "le", "el", "al", "bin", "ibn"}


def canon_tokens():
    toks = set()
    for n in canon_names():
        for t in re.split(r"[\s,]+", n.lower().replace("’", "'")):
            if t and t not in _NAME_STOP:
                toks.add(t)
    return toks



def novel_cfg():
    """The active novel's machine rules (input/rules/world-lock.json). Keys used by engine tools: cast (main character names),
    surname_exempt, monster_main_name. Missing file or key = empty, so a new novel needs no engine edit."""
    return load_json(RULES / "world-lock.json", {}) or {}


def modules():
    """Optional tools the active novel has ordered (input/modules.json: {"modules": ["genres", "romance"]}).
    The factory runs an optional tool only for a novel that lists it; a novel that orders nothing gets none."""
    return set(_modules_file().get("modules", []))


def context_cfg():
    """The novel's own context settings (input/modules.json "context": situational_re, style_cuts)."""
    return _modules_file().get("context") or {}


def module_on(name):
    return name in modules()
