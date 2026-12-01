#!/usr/bin/env python3
"""Language-rule check (owner order 2026-12-01): is the chapter written in the correct spelling and punctuation of its story language?

Usage: lang_check.py N-M | N | path.md ...   [--lang CODE] [--novel SLUG]     Exit 1 when there is an ERROR.
The language is the novel's `story_language` (settings of its input/modules.json). Rules exist for:
  id  Indonesian: common rules of the Ejaan Yang Disempurnakan (EYD): di/ke/dari written apart from place words,
      -nya/-kah/-lah written together, reduplication with a hyphen, spelling of well-known words, capital letter after a full stop,
      punctuation spacing, comma before a speech tag inside the quote. Informal words in narration are a WARNING.
  en  English: lone lowercase i, doubled words, "could of", punctuation spacing, curated typos. a/an and US/UK mixing are WARNINGs.
Any other language: one NOTE line, exit 0 (no rule set exists yet; add one to RULES below and a test).
HONEST LIMIT: this is a rule list, not a dictionary or a grammar engine. It catches the listed, well-known mistakes with
few false alarms. It does NOT find typos in general, wrong word choice, most di-/ke- prefix errors, or style. A human or a
strong model still has to read the chapter. Only high-precision rules are ERROR; the rest are WARNING.
Per-novel exceptions (invented words, character slang): input/rules/lang-exceptions.json {"allow_words": [...], "allow_phrases": [...]}.
Standard library only."""
import json
import re
import sys

from common import LATIN_LANGS, STORY, chapter_files, load_json, read, story_language, RULES as RULES_DIR

QUOTE_RE = re.compile(r'"[^"\n]*"|“[^”\n]*”')


def exceptions():
    d = load_json(RULES_DIR / "lang-exceptions.json", {}) or {}
    return ({w.lower() for w in d.get("allow_words", [])}, [p.lower() for p in d.get("allow_phrases", [])])


def body_lines(text):
    """(line number, text) for every prose line: heading, scene breaks and blank lines are skipped."""
    for i, ln in enumerate(text.splitlines(), 1):
        s = ln.strip()
        if not s or s.startswith("#") or re.match(r"^(?:\*\s*){3,}$|^-{3,}$|^_{3,}$", s):
            continue
        yield i, ln


def narration(line):
    """The line without dialogue (inside quotes), so informal speech is not flagged as narration."""
    return QUOTE_RE.sub(" ", line)


def ctx(line, m, width=28):
    a, b = max(0, m.start() - width), min(len(line), m.end() + width)
    return line[a:b].strip()


# ---------------------------------------------------------------------------------------------------------------- Indonesian
ID_PLACE = ("sini|sana|situ|mana|atas|bawah|dalam|luar|depan|belakang|samping|sebelah|antara|sekitar|kanan|kiri|tengah|seberang|hadapan")
ID_JOINED_PLACE = re.compile(r"\b(?:di|ke|dari)(?:sini|sana|situ|mana)\b|\b(?:di|ke|dari)(?:atas|bawah|dalam|luar|depan|belakang|samping|sebelah|antara|sekitar|kanan|kiri|tengah|seberang)\b", re.I)
# Real Indonesian words that look like ke/di + place word. They are never flagged.
ID_REAL_WORDS = {"keluar", "kemeja"}
ID_NOUN_GLUED = re.compile(r"\b(?:di|ke)(?:rumah|kota|desa|sekolah|pasar|taman|hutan|jalan|kamar|dapur|halaman|istana|kastil|gerbang|pintu|meja|lantai|tanah|laut|sungai|gunung|tangga|jendela|ruangan|lapangan)\b", re.I)
ID_SPLIT_ENCLITIC = re.compile(r"(?<=[a-z]) (nya|kah|lah)\b")
ID_SPLIT_PUN = re.compile(r"\b(walau|meski|bagaimana|kendati|sungguh|biar|kalau) pun\b", re.I)
ID_DIGIT_REDUP = re.compile(r"\b[a-z]{2,}2\b", re.I)
ID_DOUBLED = re.compile(r"\b([a-z]{3,}) \1\b", re.I)
ID_DOUBLED_OK = {"yang", "bahwa", "ada"}  # words allowed to be written twice in a row without a hyphen (rare, but not a spelling error)
ID_DOUBLE_DOT = re.compile(r"(?<![.\d])\.\.(?!\.)")
ID_SPEECH_TAG = re.compile(r"[.]([\"”])\s+(kata|ujar|tanya|sahut|jawab|seru|bisik|gumam|ucap|bentak|teriak|desis|sambung|lanjut|balas|timpal|tegas|sela|perintah|ungkap|tukas|sergah|geram|keluh)(nya)?\b")
ID_MISSPELL = {
    "sekedar": "sekadar", "resiko": "risiko", "analisa": "analisis", "ijin": "izin", "jaman": "zaman", "apotik": "apotek",
    "nasehat": "nasihat", "hakekat": "hakikat", "mengkonsumsi": "mengonsumsi", "propinsi": "provinsi", "praktek": "praktik",
    "silahkan": "silakan", "antri": "antre", "obyek": "objek", "subyek": "subjek", "aktifitas": "aktivitas",
    "kreatifitas": "kreativitas", "produktifitas": "produktivitas", "efektifitas": "efektivitas", "telpon": "telepon",
    "ekstrim": "ekstrem", "standart": "standar", "sistim": "sistem", "tehnik": "teknik", "sholat": "salat", "fikir": "pikir",
    "kwalitas": "kualitas", "kwantitas": "kuantitas", "frekwensi": "frekuensi", "konsekwen": "konsekuen", "hapal": "hafal",
    "kuatir": "khawatir", "merubah": "mengubah", "menterjemahkan": "menerjemahkan",
}
ID_ABBREV_BEFORE_LOWER = {"dll", "dsb", "dst", "dkk", "yg", "dg", "tsb", "no", "hlm", "dr", "tn", "ny", "sdr", "pt", "cv", "vs", "jl", "sm", "mis", "mr", "ir", "kh", "prof", "bpk", "ibu", "st"}
ID_INFORMAL = re.compile(r"\b(gak|nggak|ngga|enggak|aja|udah|banget|bgt|emang|gimana|kayak|makasih|trus|gue|lu|loe|sih|dong|kok|tdk|yg|dgn|utk|krn|jg|sdh|blm|dlm|sy|knp)\b", re.I)
ID_DI_VERB = re.compile(r"\bdi (bawa|ambil|lihat|makan|buat|beri|kirim|tulis|baca|ikat|buka|tutup|pukul|tarik|dorong|panggil|temukan|bunuh|selamatkan|tahan|angkat|letakkan|jaga|ajar|minum|pakai|ucap|sebut|tinggal|pegang|tangkap|lempar|jatuh|beli|jual|cari|tolong)\b", re.I)


def check_id(text, lo_ex, ph_ex):
    out = []

    def add(level, ln, msg, line, m):
        word = (m.group(0) if m else "").lower()
        if word in lo_ex or any(p in line.lower() for p in ph_ex if word and word in p):
            return
        out.append((level, ln, f"{msg} ('{ctx(line, m)}')" if m else msg))

    for ln, line in body_lines(text):
        for m in ID_JOINED_PLACE.finditer(line):
            w = m.group(0).lower()
            if w in ID_REAL_WORDS:
                continue
            pre = re.match(r"(di|ke|dari)(.*)", w)
            add("ERROR", ln, f"tulis terpisah: '{pre.group(1)} {pre.group(2)}' (kata depan di/ke/dari dipisah dari kata tempat)", line, m)
        for m in ID_NOUN_GLUED.finditer(line):
            w = m.group(0).lower()
            if w in ID_REAL_WORDS:
                continue
            add("ERROR", ln, f"tulis terpisah: '{w[:2]} {w[2:]}' (di/ke sebagai kata depan dipisah)", line, m)
        for m in ID_SPLIT_ENCLITIC.finditer(line):
            add("ERROR", ln, f"'{m.group(1)}' ditulis serangkai dengan kata sebelumnya", line, m)
        for m in ID_SPLIT_PUN.finditer(line):
            add("ERROR", ln, f"tulis serangkai: '{m.group(1).lower()}pun' (konjungsi)", line, m)
        for m in ID_DIGIT_REDUP.finditer(line):
            add("ERROR", ln, "kata ulang ditulis dengan tanda hubung, bukan angka 2", line, m)
        for m in ID_DOUBLED.finditer(line):
            w = m.group(1).lower()
            if w not in ID_DOUBLED_OK and w not in {"itu", "ini"}:
                add("ERROR", ln, f"kata ulang ditulis dengan tanda hubung: '{w}-{w}' (atau hapus pengulangan)", line, m)
        for m in ID_DOUBLE_DOT.finditer(line):
            add("ERROR", ln, "dua titik berturut-turut (tiga titik untuk elipsis)", line, m)
        for m in re.finditer(r"\s[,;:!?]|\s\.(?!\.)", line):
            add("ERROR", ln, "ada spasi sebelum tanda baca", line, m)
        for m in re.finditer(r"[,;!?][A-Za-z]|[a-z]{3,}\.[A-Z][a-z]", line):
            add("ERROR", ln, "tidak ada spasi setelah tanda baca", line, m)
        for m in ID_SPEECH_TAG.finditer(line):
            add("ERROR", ln, "dalam kutipan sebelum keterangan ucapan dipakai koma, bukan titik", line, m)
        for m in re.finditer(r"(?<![.…])([A-Za-z]+)([.!?])\s+([a-z])", line):
            if m.group(2) == "." and (m.group(1).lower() in ID_ABBREV_BEFORE_LOWER or len(m.group(1)) == 1):
                continue
            add("ERROR", ln, "huruf pertama kalimat harus kapital", line, m)
        low = line.lower()
        for wrong, right in ID_MISSPELL.items():
            for m in re.finditer(r"\b" + wrong + r"\b", low):
                add("ERROR", ln, f"ejaan baku: '{right}', bukan '{wrong}'", line, m)
        nar = narration(line)
        for m in ID_INFORMAL.finditer(nar):
            add("WARNING", ln, f"kata tidak baku di narasi: '{m.group(0)}'", nar, m)
        for m in re.finditer(r"\bdikarenakan\b", low):
            add("WARNING", ln, "'karena' lebih lazim daripada 'dikarenakan'", line, m)
        for m in ID_DI_VERB.finditer(line):
            add("WARNING", ln, f"'di' awalan pasif ditulis serangkai: 'di{m.group(1).lower()}'", line, m)
    return out


# ---------------------------------------------------------------------------------------------------------------- English
EN_DOUBLED_OK = {"had", "that", "no", "so", "ha", "bye", "very", "never", "knock", "yes", "is", "do", "can", "bora", "well", "go", "oh", "ah", "hey", "now", "please", "far", "again"}
EN_TYPOS = {
    "teh": "the", "recieve": "receive", "definately": "definitely", "seperate": "separate", "occured": "occurred", "untill": "until",
    "wich": "which", "adress": "address", "beleive": "believe", "wierd": "weird", "accomodate": "accommodate", "occurence": "occurrence",
    "begining": "beginning", "tommorow": "tomorrow", "alot": "a lot", "truely": "truly", "comming": "coming", "writting": "writing",
    "goverment": "government", "enviroment": "environment", "thier": "their", "becuase": "because", "freind": "friend",
    "neccessary": "necessary", "existance": "existence", "wether": "whether", "rythm": "rhythm", "tounge": "tongue", "suprise": "surprise",
}
EN_UK = {"colour", "honour", "armour", "favour", "centre", "theatre", "realise", "travelled", "defence", "metre", "neighbour", "behaviour", "labour", "grey", "realised", "colours", "honours"}
EN_US = {"color", "honor", "armor", "favor", "center", "theater", "realize", "traveled", "defense", "meter", "neighbor", "behavior", "labor", "gray", "realized", "colors", "honors"}
EN_A_BEFORE_VOWEL_OK = ("uni", "use", "usu", "uti", "one", "once", "eu", "ubi", "ura", "uri", "ute", "uk", "ukr", "usa")
EN_AN_BEFORE_CONS_OK = ("hour", "honest", "honor", "honour", "heir")


def check_en(text, lo_ex, ph_ex):
    out = []
    uk, us = {}, {}

    def add(level, ln, msg, line, m):
        word = (m.group(0) if m else "").lower()
        if word in lo_ex or any(p in line.lower() for p in ph_ex if word and word in p):
            return
        out.append((level, ln, f"{msg} ('{ctx(line, m)}')" if m else msg))

    for ln, line in body_lines(text):
        for m in re.finditer(r"(?<![\w'’.\-])i(?![\w.\-])", line):
            add("ERROR", ln, "lowercase 'i' as a word (write 'I')", line, m)
        for m in re.finditer(r"\b([A-Za-z]+) \1\b", line, re.I):
            if m.group(1).lower() not in EN_DOUBLED_OK:
                add("ERROR", ln, f"doubled word '{m.group(1)}'", line, m)
        for m in re.finditer(r"\b(could|should|would|must|might) of\b", line, re.I):
            add("ERROR", ln, f"'{m.group(1)} of' should be '{m.group(1)} have'", line, m)
        for m in re.finditer(r"\s[,;:!?]|\s\.(?!\.)", line):
            add("ERROR", ln, "space before punctuation", line, m)
        for m in re.finditer(r"[,;!?][A-Za-z]|[a-z]{3,}\.[A-Z][a-z]", line):
            add("ERROR", ln, "missing space after punctuation", line, m)
        for m in re.finditer(r"(?<![.\d])\.\.(?!\.)", line):
            add("ERROR", ln, "two dots in a row (use three for an ellipsis)", line, m)
        low = line.lower()
        for wrong, right in EN_TYPOS.items():
            for m in re.finditer(r"\b" + wrong + r"\b", low):
                add("ERROR", ln, f"spelling: '{right}', not '{wrong}'", line, m)
        for m in re.finditer(r"\ba ([aeiou][a-z]+)", line):
            w = m.group(1).lower()
            if not w.startswith(EN_A_BEFORE_VOWEL_OK):
                add("WARNING", ln, f"'a {m.group(1)}' should be 'an {m.group(1)}'", line, m)
        for m in re.finditer(r"\ban ([b-df-hj-np-tv-z][a-z]+)", line):
            w = m.group(1).lower()
            if not w.startswith(EN_AN_BEFORE_CONS_OK):
                add("WARNING", ln, f"'an {m.group(1)}' should be 'a {m.group(1)}'", line, m)
        for w in re.findall(r"[a-z]+", low):
            if w in EN_UK:
                uk[w] = uk.get(w, 0) + 1
            elif w in EN_US:
                us[w] = us.get(w, 0) + 1
    if uk and us:
        out.append(("WARNING", 0, f"British and American spelling mixed: {sorted(uk)} and {sorted(us)}; choose one"))
    return out


RULES = {"id": check_id, "en": check_en}


def check_text(text, lang, lo_ex=frozenset(), ph_ex=()):
    return RULES[lang](text, lo_ex, ph_ex)


def targets(args):
    paths = []
    for a in args:
        m = re.match(r"^(\d+)(?:-(\d+))?$", a)
        if m:
            lo, hi = int(m.group(1)), int(m.group(2) or m.group(1))
            paths += [(n, p) for n, p in chapter_files() if lo <= n <= hi]
        elif not a.startswith("--"):
            paths.append((0, a))
    return paths


def main():
    args = sys.argv[1:]
    lang = story_language()
    if "--lang" in args:
        i = args.index("--lang")
        lang = args[i + 1].lower()
        del args[i:i + 2]
    files = targets(args) if args else [(n, p) for n, p in chapter_files()]
    if lang not in RULES:
        name = LATIN_LANGS.get(lang, lang)
        print(f"NOTE: no language-rule check exists for {name} ({lang}) yet; spelling and punctuation are not checked by the factory. Add a rule set to tools/lang_check.py RULES.")
        return 0
    lo_ex, ph_ex = exceptions()
    errors = warns = 0
    for n, p in files:
        for level, ln, msg in check_text(read(p), lang, lo_ex, ph_ex):
            where = f"ch {n}:" if n else f"{p}:"
            print(f"{level} {where} line {ln}: {msg}")
            errors += level == "ERROR"
            warns += level == "WARNING"
    print(f"LANG CHECK ({lang}): {errors} error(s), {warns} warning(s) in {len(files)} file(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
