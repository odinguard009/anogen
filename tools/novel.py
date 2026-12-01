#!/usr/bin/env python3
"""Manage novels. Each novel lives in its own folder novels/<slug>/ (story, chapters, ops, out, archive).

  novel.py list                         all novels, marking the active one
  novel.py new <slug> --title "..." --language CODE [--formats epub,txt,...]
                                        create novels/<slug>/ from templates/novel/ (and make it active); the story
                                        language is the owner's choice and has no default (codes: see common.LATIN_LANGS)
  novel.py set KEY VALUE                change a machine setting of the novel (story_language, chapter_word, output_formats, title, author)
  novel.py chat-language NAME           the language the AI uses when talking to the owner (factory level, engine/owner.json)
                                        [--style-from <slug>] copies another novel's style profile (optional)
  novel.py use <slug>                   make a novel the active one (written to novels/active)
  novel.py status                       the active novel and its progress

The scheduler/agents always work on the active novel only. Standard library only.
"""
import argparse
import os
import re
import shutil
import sys

os.environ["ANOGEN_NO_NOVEL_OK"] = "1"  # allowed to run with no active novel
from common import DEFAULTS, LATIN_LANGS, NOVEL_ERROR, OUTPUT_FORMATS, REPO, ROOT, SLUG_RE, STORY, chapter_files, read, write  # noqa: E402

NOVELS = REPO / "novels"
TEMPLATE = REPO / "templates" / "novel"


def slugs():
    return sorted(p.name for p in NOVELS.iterdir() if p.is_dir() and SLUG_RE.match(p.name)) if NOVELS.is_dir() else []


def active():
    return "" if NOVEL_ERROR else ROOT.name


def title_of(slug):
    m = re.search(r"(?m)^title:\s*(.+)$", read(NOVELS / slug / "story" / "brief.md"))
    return m.group(1).strip() if m else "(no title)"


def cmd_list(_):
    if not slugs():
        print("No novels yet. Create one: novel.py new <slug> --title \"...\"")
    for s in slugs():
        n = sum(1 for _ in (NOVELS / s / "chapters").glob("chapter-*.md")) if (NOVELS / s / "chapters").is_dir() else 0
        print(f"{'*' if s == active() else ' '} {s}  |  {title_of(s)}  |  {n} chapters")


def cmd_use(a):
    if not SLUG_RE.match(a.slug) or not (NOVELS / a.slug).is_dir():
        sys.exit(f"ERROR: no novel '{a.slug}'. Existing: {', '.join(slugs()) or '(none)'}")
    write(NOVELS / "active", a.slug + "\n")
    print(f"Active novel: {a.slug}  ({title_of(a.slug)})")


CHAPTER_WORDS = {"en": "Chapter", "id": "Bab", "ms": "Bab", "es": "Capítulo", "fr": "Chapitre", "de": "Kapitel", "it": "Capitolo",
                 "pt": "Capítulo", "nl": "Hoofdstuk", "tr": "Bölüm", "pl": "Rozdział", "sv": "Kapitel", "da": "Kapitel",
                 "no": "Kapittel", "fi": "Luku", "cs": "Kapitola", "ro": "Capitolul", "tl": "Kabanata"}


def check_language(code):
    code = code.strip().lower()
    if code not in LATIN_LANGS:
        sys.exit(f"ERROR: story language '{code}' is not supported. This engine counts words in Latin-script languages only: "
                 + ", ".join(f"{k} ({v})" for k, v in LATIN_LANGS.items()) + ". Other scripts need a new tool first.")
    return code


def check_formats(value):
    fm = [x.strip().lower() for x in value.split(",") if x.strip()]
    bad = [x for x in fm if x not in OUTPUT_FORMATS]
    if bad or not fm:
        sys.exit(f"ERROR: unknown output format {bad or value!r}. Available: {', '.join(OUTPUT_FORMATS)}")
    return ",".join(dict.fromkeys(fm))


def set_machine_setting(brief_path, key, value):
    txt = read(brief_path)
    m = re.search(r"(?ms)^##\s+Machine settings\s*$(.*?)(?=^##\s|\Z)", txt)
    if not m:
        sys.exit("ERROR: brief.md has no '## Machine settings' section")
    block = m.group(1)
    if re.search(rf"(?m)^{key}\s*[:=]", block):
        block = re.sub(rf"(?m)^{key}\s*[:=].*$", f"{key}: {value}", block)
    else:
        block = block.rstrip("\n") + f"\n{key}: {value}\n\n"
    write(brief_path, txt[:m.start(1)] + block + txt[m.end(1):])


def cmd_set(a):
    key, value = a.key, a.value.strip()
    if key == "story_language":
        value = check_language(value)
        if chapter_files():
            print("WARNING: this novel already has chapters; they are not rewritten. Only new chapters follow the new language.")
    elif key == "chapter_word":
        if chapter_files():
            sys.exit("ERROR: chapters already exist with the old heading word; changing it would break every heading.")
    elif key == "output_formats":
        value = check_formats(value)
    elif key not in ("title", "author"):
        sys.exit("ERROR: settable keys: story_language, chapter_word, output_formats, title, author")
    set_machine_setting(STORY / "brief.md", key, value)
    print(f"{key}: {value}  ({ROOT.name})")


def cmd_chat_language(a):
    import json
    p = REPO / "engine" / "owner.json"
    p.write_text(json.dumps({"_about": "Language the AI uses when talking to the owner (factory level, one value for every novel).", "chat_language": a.name.strip()}, indent=1) + "\n", encoding="utf-8")
    print("chat language:", a.name.strip())


def cmd_new(a):
    if not SLUG_RE.match(a.slug):
        sys.exit("ERROR: slug must be lowercase letters, digits and hyphens (example: the-thirteenth-knight)")
    dest = NOVELS / a.slug
    if dest.exists():
        sys.exit(f"ERROR: novels/{a.slug} already exists; nothing changed.")
    if not TEMPLATE.is_dir():
        sys.exit("ERROR: templates/novel/ is missing.")
    if a.style_from and not (NOVELS / a.style_from / "story" / "style" / "profile.md").exists():
        sys.exit(f"ERROR: novel '{a.style_from}' has no style profile to copy.")
    lang = check_language(a.language)
    fmts = check_formats(a.formats)
    NOVELS.mkdir(exist_ok=True)
    shutil.copytree(TEMPLATE, dest)
    brief = dest / "story" / "brief.md"
    write(brief, read(brief).replace("{{TITLE}}", a.title).replace("{{LANGUAGE}}", lang)
          .replace("{{CHAPTER_WORD}}", CHAPTER_WORDS.get(lang, "Chapter")).replace("{{FORMATS}}", fmts))
    if a.style_from:
        shutil.copyfile(NOVELS / a.style_from / "story" / "style" / "profile.md", dest / "story" / "style" / "profile.md")
    write(NOVELS / "active", a.slug + "\n")
    print(f"Created novels/{a.slug} (title: {a.title}); it is now the active novel.")


def novel_settings(slug):
    """Every stored setting of ONE novel, read straight from its own folder (never from another novel). Returns rows."""
    import json
    base = NOVELS / slug
    brief = read(base / "story" / "brief.md")
    m = re.search(r"(?ms)^##\s+Machine settings\s*$(.*?)(?=^##\s|\Z)", brief)
    stored = {}
    for line in (m.group(1).splitlines() if m else []):
        mm = re.match(r"^\s*([a-z_]+)\s*[:=]\s*(.+?)\s*$", line)
        if mm:
            stored[mm.group(1)] = mm.group(2)
    rows = [(k, stored.get(k, DEFAULTS[k]), "story/brief.md" if k in stored else "factory default, not set in this novel") for k in DEFAULTS]
    rows += [(k, v, "story/brief.md") for k, v in stored.items() if k not in DEFAULTS]

    def jload(rel):
        try:
            return json.loads(read(base / rel) or "{}")
        except ValueError:
            return {}
    mods = jload("story/modules.json").get("modules", [])
    rows.append(("modules (ordered optional tools)", ", ".join(mods) or "none", "story/modules.json"))
    gj = jload("story/genres.json")
    rows.append(("genres", ", ".join(g.get("name", "?") for g in gj.get("entries", [])) or "none", "story/genres.json"))
    ex = jload("story/lang-exceptions.json")
    rows.append(("language exceptions", f"{len(ex.get('allow_words', []))} words, {len(ex.get('allow_phrases', []))} phrases", "story/lang-exceptions.json"))
    lang = stored.get("story_language", DEFAULTS["story_language"]).strip().lower()
    import lang_check
    rows.append(("language-rule check for this language", "yes (spelling and punctuation rules)" if lang in lang_check.RULES else "NO rule set yet: only language-neutral checks run", "tools/lang_check.py"))
    rows.append(("style pack", "present" if (base / "story" / "style" / "style-pack.md").exists() else "missing", "story/style/style-pack.md"))
    rows.append(("chapters written", str(len(list((base / "chapters").glob("chapter-*.md")))), "chapters/"))
    return rows


def cmd_settings(a):
    import json
    for sl in ([a.slug] if a.slug else (slugs() if a.all else [ROOT.name])):
        if not (NOVELS / sl).is_dir():
            sys.exit(f"ERROR: novel '{sl}' not found")
        print(f"== novels/{sl}/  ({title_of(sl)}) ==")
        for k, v, src in novel_settings(sl):
            print(f"  {k}: {v}   [{src}]")
    print("  chat language (one value for every novel): " + json.loads(read(REPO / "engine" / "owner.json") or "{}").get("chat_language", "Indonesian") + "   [engine/owner.json]")


def cmd_status(_):
    if NOVEL_ERROR:
        sys.exit(NOVEL_ERROR)
    print(f"Active novel: {ROOT.name}  ({title_of(ROOT.name)}); chapters: {len(chapter_files())}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list").set_defaults(f=cmd_list)
    p = sub.add_parser("new"); p.add_argument("slug"); p.add_argument("--title", required=True)
    p.add_argument("--language", required=True, help="story language code, the owner's choice (en, id, es, ...)")
    p.add_argument("--formats", default="epub", help="output formats the novel orders (comma list)")
    p.add_argument("--style-from", default=""); p.set_defaults(f=cmd_new)
    p = sub.add_parser("use"); p.add_argument("slug"); p.set_defaults(f=cmd_use)
    sub.add_parser("status").set_defaults(f=cmd_status)
    p = sub.add_parser("settings"); p.add_argument("slug", nargs="?", default=""); p.add_argument("--all", action="store_true"); p.set_defaults(f=cmd_settings)
    p = sub.add_parser("set"); p.add_argument("key"); p.add_argument("value"); p.set_defaults(f=cmd_set)
    p = sub.add_parser("chat-language"); p.add_argument("name"); p.set_defaults(f=cmd_chat_language)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
