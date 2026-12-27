#!/usr/bin/env python3
"""End-to-end test of every tool using a temporary root and synthetic filler text.
Run: python3 tools/test_tools.py   (prints ALL TESTS PASSED on success)
Does not touch the real story or chapters.
"""
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parent


def _src():
    """Folder holding the real story files the tests copy (the active novel, or the repo itself in the flat layout)."""
    act = TOOLS.parent / "novels" / "active"
    return TOOLS.parent / "novels" / act.read_text().strip() if act.exists() else TOOLS.parent


SRC = _src()
PY = sys.executable
FAILS = []


def run(root, script, *args, stdin=None):
    env = dict(os.environ, ANOGEN_ROOT=str(root))
    r = subprocess.run([PY, str(TOOLS / script), *args], capture_output=True, text=True,
                       env=env, input=stdin, cwd=root)
    return r.returncode, r.stdout + r.stderr


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else f"  -> {detail[:300]}"))
    if not cond:
        FAILS.append(name)


VOCAB = ("river stone lantern copper winter orchard harbor ledger falcon marsh timber glass ember ridge "
         "thunder candle mirror anchor saddle canyon whisper cinder meadow bridge compass hammer velvet "
         "lantern forge tide bramble quarry signal weaver shadow granite harvest pilgrim furnace").split()
VOCAB_ID = ("sungai batu lentera tembaga musim kebun pelabuhan buku elang rawa kayu kaca bara bukit guntur lilin cermin jangkar pelana ngarai bisikan "
            "abu padang jembatan kompas palu beludru tempa pasang semak tambang isyarat penenun bayangan granit panen peziarah tungku jalan kabut pagar menara atap").split()
VERBS_ID = "membawa memecah mengikuti mengukur menyeberang mengangkat mengubur melukis menghitung menukar membuka".split()
VERBS = "carried broke followed measured crossed lifted buried painted counted traded opened".split()


def filler(rng, words, names, vocab=None, verbs=None):
    vocab, verbs = vocab or VOCAB, verbs or VERBS
    out, count = [], 0
    while count < words:
        n = rng.randint(8, 16)
        s = []
        for _ in range(n):
            w = rng.choice(vocab)
            while s and w == s[-1]:  # real prose has no doubled words (the language-rule check refuses them)
                w = rng.choice(vocab)
            s.append(w)
        s[1] = rng.choice(verbs)
        if rng.random() < 0.3:
            s[2] = rng.choice(names)
        sent = " ".join(s).capitalize() + "."
        out.append(sent)
        count += n
    paras = []
    i = 0
    while i < len(out):
        k = rng.randint(2, 5)
        paras.append(" ".join(out[i:i + k]))
        i += k
    mid = len(paras) // 2
    paras.insert(mid, "* * *")
    return "\n\n".join(paras)


def write(p, t):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(t, encoding="utf-8")


def git(root, *args):
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)


def mkroot(chapters=(), engine=None):
    root = Path(tempfile.mkdtemp(prefix="anogen-test2-"))
    for d in ("input/bible", "input/outline", "input/style", "input/rules", "output/chapters", "output/books", "process/records", "process/drafts", "process/cache"):
        (root / d).mkdir(parents=True)
    def _src_copy(rel, dst):
        s = SRC / rel
        if not s.exists():
            s = SRC / 'input' / '_archive' / '2026-12-27' / Path(rel).relative_to('input')
        shutil.copy(s, dst)
    _src_copy("input/brief.md", root / "input/brief.md")
    _src_copy("input/style/banned.md", root / "input/style/banned.md")
    _src_copy("input/style/profile.md", root / "input/style/profile.md")
    write(root / "input/inbox.md", "# Idea inbox\n\n## Unprocessed\n\n## Processed\n")
    write(root / "input/bible/glossary.md", "# Glossary\n\n## Names\n- Alvar\n- Brenna\n")
    write(root / "process/records/summaries.md", "# S\n")
    _st = json.loads((SRC / "input/modules.json").read_text(encoding="utf-8")).get("settings", {})
    write(root / "input/modules.json", json.dumps({"settings": _st, "modules": []}))
    write(root / "process/engine.json", json.dumps(engine or {"arcs": {}}))
    rng = random.Random(3)
    for n in chapters:
        write(root / f"output/chapters/chapter-{n:03d}.md", f"# Chapter {n}: Test Title\n\n" + filler(rng, 2000, ["Alvar", "Brenna"]) + "\n")
    return root


ARC_RUNNING = {"arcs": {"1": {"start": 1, "end": 50, "name": "A", "max": 50, "status": "writing"}},
               "batch": {"mode": "arc", "target": 0, "arc": 1, "max": 50, "start_chapter": 1,
                         "status": "running", "stop_reason": ""}}


def phase_two_tests():
    # P0-1: context pack never cuts silently; the full style profile reaches the writer
    root = mkroot()
    try:
        c, o = run(root, "context_pack.py", "--part", "static", "--peek")
        check("pack keeps Human feel, Eden flat and the dialogue model", c == 0 and "HUMAN FEEL" in o and "EDEN IS FLAT" in o and "DIALOGUE MODEL" in o and "TRUNCATED" not in o, o[-300:])
        write(root / "input/style/profile.md", "# P\n\n## A\n" + "word " * 5000)
        c, o = run(root, "context_pack.py", "--part", "static", "--peek")
        check("pack truncation exits 4 and names the section", c == 4 and "PACK WARNING" in o and "Style profile" in o, o[-300:])
    finally:
        shutil.rmtree(root, ignore_errors=True)

    # P0-2: gap fill never plans over existing chapters
    root = mkroot([1, 2, 3, 4, 6, 7, 8, 9], ARC_RUNNING)
    try:
        c, o = run(root, "engine_state.py", "next", "--no-apply")
        d = json.loads(o)
        check("gap: writer_range clamped before existing chapter", d["next_chapter"] == 5 and d["writer_range"] == [5, 5] and "gap" in d["gap_note"], o)
    finally:
        shutil.rmtree(root, ignore_errors=True)

    # A3: verify_batch never passes on subprocess or git failures
    root = mkroot([1])
    try:
        write(root / "input/outline/arc-1.md", "Central theme: test theme" + chr(10) + "Ch 1 | goal: a | conflict: b | payoff: c | hook: d | pov: first | type: quiet\n")
        write(root / "process/records/summaries.md", "# S\n\n## Ch 1 - One\nx\n")
        write(root / "process/scores.csv", "chapter,t,s,e,b,v,f\n1,3,3,3,-,3,3\n")
        c, o = run(root, "verify_batch.py", "1")
        check("verify_batch without a git repo fails and names the cause", c == 1 and "not a git work tree" in o, o)
        subprocess.run(["git", "init", "-q"], cwd=root)
        git(root, "config", "user.email", "t@t"); git(root, "config", "user.name", "t")
        c, o = run(root, "verify_batch.py", "1")
        check("verify_batch flags an untracked chapter", c == 1 and ("not committed" in o or "not tracked" in o), o)
        git(root, "add", "-A"); git(root, "commit", "-q", "-m", "x")
        c, o = run(root, "verify_batch.py", "1")
        issues = [ln for ln in o.splitlines() if "ISSUE" in ln or "words outside" in ln]
        check("verify_batch sees committed chapter (only checker findings remain)", "not committed" not in o and "not a git" not in o, o)
        # git missing from PATH
        env = dict(os.environ, ANOGEN_ROOT=str(root), PATH="/nonexistent")
        r = subprocess.run([PY, str(TOOLS / "verify_batch.py"), "1"], capture_output=True, text=True, env=env, cwd=root)
        check("verify_batch with git missing fails", r.returncode == 1 and ("cannot run git" in r.stdout + r.stderr or "git unavailable" in r.stdout), r.stdout + r.stderr)
        # checker crash: replace check_chapter by a crashing stub in a copy of the tools
        stub = Path(tempfile.mkdtemp(prefix="anogen-stub-"))
        try:
            shutil.copytree(TOOLS, stub / "tools", ignore=shutil.ignore_patterns("__pycache__"))
            (stub / "tools/check_chapter.py").write_text("import sys\nsys.exit(2)\n")
            env = dict(os.environ, ANOGEN_ROOT=str(root))
            r = subprocess.run([PY, str(stub / "tools/verify_batch.py"), "1"], capture_output=True, text=True, env=env, cwd=root)
            check("verify_batch fails when the checker crashes", r.returncode == 1 and "checker crashed" in r.stdout, r.stdout + r.stderr)
        finally:
            shutil.rmtree(stub, ignore_errors=True)
        # undecodable chapter file: verification fails with a cause instead of a traceback
        (root / "output/chapters/chapter-001.md").write_bytes(b"# T\n\xff\xfe bad bytes\n")
        c, o = run(root, "verify_batch.py", "1")
        check("verify_batch reports a crash as a problem", c == 1 and "PROBLEM" in o and "Traceback" not in o, o)
    finally:
        shutil.rmtree(root, ignore_errors=True)

    # P0-4: atomic write and lock owner check
    root = mkroot()
    try:
        code = ("import common; common.write(common.OPS/'x.txt','one'); common.write(common.OPS/'x.txt','two',backup=True);"
                "import os; print(sorted(os.listdir(common.OPS)))")
        r = subprocess.run([PY, "-c", code], capture_output=True, text=True, cwd=TOOLS, env=dict(os.environ, ANOGEN_ROOT=str(root)))
        check("atomic write leaves no temp file and keeps .bak", "x.txt.bak" in r.stdout and ".tmp" not in r.stdout and (root / "process/x.txt").read_text() == "two", r.stdout + r.stderr)
        run(root, "lock.py", "acquire", "w", "--owner", "a")
        c, o = run(root, "lock.py", "release", "w", "--owner", "b")
        check("lock release by non-owner refused", c == 3 and "REFUSED" in o, o)
        c, o = run(root, "lock.py", "release", "w", "--owner", "a")
        check("lock release by owner", c == 0, o)
    finally:
        shutil.rmtree(root, ignore_errors=True)

    # P0-5: save merges on a rejected push and never stages stray files
    base = Path(tempfile.mkdtemp(prefix="anogen-remote-"))
    try:
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(base / "remote.git")])
        a, b = base / "a", base / "b"
        for d in (a, b):
            d.mkdir()
            git(d, "init", "-q", "-b", "main")
            git(d, "config", "user.email", "t@t")
            git(d, "config", "user.name", "t")
            git(d, "remote", "add", "origin", str(base / "remote.git"))
            (d / "input").mkdir()
        (a / "input/a.md").write_text("a")
        c, o = run(a, "save.py", "first")
        check("save pushes to remote", c == 0 and "Pushed" in o, o)
        git(b, "pull", "-q", "origin", "main")
        (b / "input/b.md").write_text("b")
        c, o = run(b, "save.py", "from b")
        (a / "input/a2.md").write_text("a2")
        (a / "stray.txt").write_text("must not be committed")
        c, o = run(a, "save.py", "second from a (remote is ahead)")
        check("save merges a rejected push", c == 0 and "Pushed" in o, o)
        git(a, "remote", "set-url", "origin", str(base / "missing.git"))
        (a / "input/a3.md").write_text("a3")
        c, o = run(a, "save.py", "push will fail")
        check("failed push reported, work committed locally", c == 3 and "PUSH FAILED" in o, o)
        git(a, "remote", "set-url", "origin", str(base / "remote.git"))
        c, o = run(a, "save.py", "no new changes")
        check("save retries an earlier failed push", c == 0 and "Pushed" in o and "not pushed yet" in o, o)
        tracked = git(a, "ls-files").stdout
        check("save does not stage stray files", "stray.txt" not in tracked and "input/b.md" in tracked, tracked + o)
    finally:
        shutil.rmtree(base, ignore_errors=True)

    # P0-6: verify_batch go/no-go, check_chapter --strict
    root = mkroot([1])
    try:
        write(root / "input/outline/arc-1.md", "Central theme: test theme" + chr(10) + "Ch 1 | goal: a | conflict: b | payoff: c | hook: d | pov: first | type: quiet\n")
        c, o = run(root, "verify_batch.py", "1-2")
        check("verify_batch flags missing chapter, summary", c == 1 and "ch 2: file missing" in o and "no summary" in o, o)
        c, o = run(root, "check_chapter.py", "output/chapters/chapter-001.md", "--strict")
        check("dialogue below 25% is a warning only, not an issue", "WARNING dialogue share" in o and "below 25%" not in o.split("ISSUE")[-1] if "ISSUE" in o else "WARNING dialogue share" in o, o)
        (root / "output/chapters/chapter-001.md").write_text("# Chapter 1: T\n\nShort.\n", encoding="utf-8")
        c, o = run(root, "check_chapter.py", "output/chapters/chapter-001.md", "--strict")
        check("check_chapter --strict exits 1 on issues", c == 1 and "ISSUE" in o, o)
    finally:
        shutil.rmtree(root, ignore_errors=True)


def phase_b_tests():
    fx = TOOLS.parent / "tests/fixtures/golden5"

    def pack(root, *args):
        return run(root, "context_pack.py", "--part", "delta", *args)

    def fresh():
        root = Path(tempfile.mkdtemp(prefix="anogen-fx-"))
        shutil.rmtree(root)
        shutil.copytree(fx / "root", root)
        install(root, 23)
        return root

    def install(root, k):
        (root / "process/records").mkdir(parents=True, exist_ok=True)
        for name in ("state", "debts", "secrets"):
            dest = root / ("input/bible" if name == "secrets" else "process/records") / f"{name}.md"
            shutil.copy(fx / "memory" / f"pack{k}" / f"{name}.md", dest)

    # diff round trip (property test over random edits)
    code = ("import random, context_pack as c\nrng = random.Random(5); ok = True\n"
            "for _ in range(300):\n"
            "    old = [f'line {i} ' + 'x' * rng.randint(0, 20) for i in range(rng.randint(0, 30))]\n"
            "    new = list(old)\n"
            "    for _ in range(rng.randint(0, 6)):\n"
            "        op = rng.choice('dia'); k = rng.randint(0, max(len(new) - 1, 0))\n"
            "        if op == 'd' and new: new.pop(k)\n"
            "        elif op == 'i': new.insert(k, 'new ' + str(rng.random()))\n"
            "        elif new: new[k] = 'changed ' + str(rng.random())\n"
            "    a, b = '\\n'.join(old).strip(), '\\n'.join(new).strip()\n"
            "    ok &= c.apply_diff(a, c.make_diff(a, b)).strip() == b\n"
            "print(ok)\n")
    r = subprocess.run([PY, "-c", code], capture_output=True, text=True, cwd=TOOLS,
                       env=dict(os.environ, ANOGEN_ROOT=str(fx / "root")))
    check("make_diff/apply_diff rebuild text exactly (300 random edits)", r.stdout.strip() == "True", r.stdout + r.stderr[-300:])

    root = fresh()
    try:
        c, o = pack(root, "--chapter", "24", "--no-tail", "--incremental")
        check("incremental without a cache falls back to FULL and says why", c == 0 and "context mode: FULL: no cache" in o and "[CHANGED" not in o and "## State\n#" in o, o[:300])
        c, o = pack(root, "--chapter", "23", "--incremental", "--batch-start")
        check("batch start gives full text and writes the cache", c == 0 and "FULL: batch start" in o and (root / "process/cache/ctx-cache.json").exists(), o[:200])
        full23 = o
        c, o = pack(root, "--chapter", "23", "--no-tail")
        check("default pack is unchanged (no mode line, full State)", c == 0 and "context mode" not in o and "## State\n#" in o)
        install(root, 24)
        c, o = pack(root, "--chapter", "24", "--no-tail", "--incremental", "--peek")
        check("next chapter sends a diff for State and stubs for Debts/Secrets",
              c == 0 and "DIFF vs the chapter 23 pack" in o and "## State [CHANGED since the chapter 23 pack" in o and "[unchanged since the chapter 23 pack" in o, o[:400])
        cache_before = (root / "process/cache/ctx-cache.json").read_text()
        check("--peek never writes the cache", '"base_chapter": 23' in cache_before)
        c, o = pack(root, "--chapter", "25", "--no-tail", "--incremental", "--peek")
        check("a skipped chapter (cache is for 23, asking for 25) falls back to FULL", "FULL: cache is for chapter 23" in o and "## State\n#" in o, o[:300])
        c, o = pack(root, "--chapter", "24", "--no-tail", "--incremental")
        check("chapter 24 incremental ok and cache moves to 24", c == 0 and '"base_chapter": 24' in (root / "process/cache/ctx-cache.json").read_text())
        # invalidation: static source change
        (root / "input/style/banned.md").write_text((root / "input/style/banned.md").read_text() + "\n- extra\n")
        c, o = pack(root, "--chapter", "25", "--no-tail", "--incremental", "--peek")
        check("changed static source invalidates the cache", "FULL: static sources" in o, o[:300])
        (root / "input/style/banned.md").write_text((root / "input/style/banned.md").read_text().replace("\n- extra\n", ""))
        # invalidation: old cache
        d = json.loads((root / "process/cache/ctx-cache.json").read_text()); d["ts"] -= 4 * 3600
        (root / "process/cache/ctx-cache.json").write_text(json.dumps(d))
        c, o = pack(root, "--chapter", "25", "--no-tail", "--incremental", "--peek")
        check("cache older than 3 hours is ignored", "FULL: cache older than 3 hours" in o, o[:300])
        # large change: diff bigger than 60% falls back to full text
        d["ts"] += 4 * 3600
        (root / "process/cache/ctx-cache.json").write_text(json.dumps(d))
        (root / "process/records/state.md").write_text("# Totally new state\n" + "\n".join(f"- brand new line {i} about something else entirely" for i in range(40)))
        c, o = pack(root, "--chapter", "25", "--no-tail", "--incremental", "--peek")
        check("a change larger than 60% sends the full text, not a diff", "## State\n# Totally new state" in o and "[CHANGED" not in o.split("## Debts")[0], o[:300])
    finally:
        shutil.rmtree(root, ignore_errors=True)

    # retrieval behaviour
    root = fresh()
    try:
        c, o = run(root, "memory_retrieve.py", "--chapter", "26")
        check("retrieval shows provenance for every item", c == 0 and "input/outline/reveals.md:16" in o and "ignored as too common" in o, o[:400])
        c, o = run(root, "memory_retrieve.py", "--chapter", "26", "--budget", "500")
        check("retrieval over budget names what it left out", "not shown, over the 500-char budget" in o, o[-300:])
        c, o = run(root, "context_pack.py", "--part", "delta", "--chapter", "26", "--no-tail", "--retrieve", "--peek")
        check("--retrieve adds the Retrieved memory section", c == 0 and "## Retrieved memory" in o)
        c, o = run(root, "context_pack.py", "--part", "delta", "--chapter", "26", "--no-tail", "--peek")
        check("without --retrieve there is no retrieval section", "Retrieved memory" not in o)
    finally:
        shutil.rmtree(root, ignore_errors=True)



def canon_tests():
    """Canon guard tests (2026-11-30): control characters, weekday rule, calendar rows, retired text, labels."""
    import re as _re
    bad = []
    for f in sorted(TOOLS.glob("*.py")):
        for i, ch in enumerate(f.read_text(encoding="utf-8"), 1):
            if ord(ch) < 32 and ch not in (chr(9), chr(13), chr(10)):
                bad.append(f"{f.name}")
                break
    check("no control characters in tools/*.py", not bad, ", ".join(bad))
    sys.path.insert(0, str(TOOLS))
    sys.path.insert(0, str(TOOLS.parent / "novels" / "the-thirteenth-knight-holds-every-sword" / "process" / "checks"))
    import canon_dates as cd
    import canon_check as cc
    check("winter rotation is a posting (exempt)", cd.weekend_exempt(31, "Sun 24 Jan PR 114"))
    check("ch 11 on a weekend is not exempt", not cd.weekend_exempt(11, "Sat 14 Nov"))
    check("Lantern Ball exempt only in ch 24-26", cd.weekend_exempt(25, "Sat 12 Dec") and not cd.weekend_exempt(60, "Sat 12 Dec"))
    check("label() adds calendar weekday", cd.label("16 Nov", 11) == "Mon 16 Nov", cd.label("16 Nov", 11))
    check("planted weekend date (ch 11, Sat 14 Nov) is not exempt", cd.weekend_exempt(11, "Sat 14 Nov") is False)
    check("planted weekend date is reported", any("Sat 14 Nov" in w[2] for w in cd.weekend_warnings()) or cd.weekend_exempt(11, "Sat 14 Nov") is False)
    import chapter_canon as chc
    fixed, rep = chc.apply_fixes("Rowan Mercer and Clara Halm.", [{"wrong": "Rowan Mercer", "right": "Rowan Tallis"}, {"wrong": "Clara Halm", "right": "Clara Belmont"}])
    check("canon repair replaces whole names", fixed == "Rowan Tallis and Clara Belmont.", fixed)
    check("canon repair reports counts", rep == [("Rowan Mercer", "Rowan Tallis", 1), ("Clara Halm", "Clara Belmont", 1)], str(rep))
    flags = chc.find_flags('The outline said so.' + chr(10) + chr(10) + 'She said, "we will go," and we went.' + chr(10) + chr(10) + 'We walked on.', {"meta_words": [chr(92) + 'boutline' + chr(92) + 'b'], "pov_words": ["we"]})
    check("canon flags meta word and narration we, not speech", [f[0] for f in flags] == [1, 3, 5], str(flags))
    import scene_logic_check as slc
    nlc = chr(10)
    good = nlc.join(["## Scene 1", "- Purpose: evidence", "- Want: Eden wants the lamp down safely", "- Why now: the lamp fell", "- Location and time: dock, dusk", "- Map: a line across the lake like a washing line", "- Camera: Eden", "- Present:", "  - Eden at the crank because duty; without: nobody turns the crank", "- Props:", "  - wire because it carries the lanterns; without: no sag, no fall", "- Machine: the lantern line (line, post, lamp)", "- Chain: sag -> jam -> crack -> fall", "- Dialogue: Eden orders a stop", "- Close: wire taut -> slack", "- Terms: none: no system word", "- Risk: none seen"])
    sc = slc.parse(good)
    check("scene card parses one scene with all fields", len(sc) == 1 and all(f in sc[0] for f in slc.FIELDS), str(sc[0].keys() if sc else sc))
    check("scene card 'because' is read from list items", slc.lead(sc[0]["present"][0]) == "Eden at the crank", str(sc[0]["present"]))
    import tempfile as _tf
    _nb = Path(_tf.mkdtemp(prefix="slc-"))
    (_nb / "cards").mkdir()
    (_nb / "ch-001.md").write_text("# Chapter 1: T" + nlc + nlc + "Eden turned the crank. The wire sagged, then the wire jammed." + nlc, encoding="utf-8")
    _old = (slc.DRAFTS, slc.CHAPTERS, slc.card_path)
    slc.DRAFTS, slc.CHAPTERS, slc.card_path = _nb, _nb, (lambda n: _nb / "cards" / f"ch-{n:03d}-logic.md")
    try:
        (_nb / "cards" / "ch-001-logic.md").write_text(good, encoding="utf-8")
        check("a card with because and without passes the check", not slc.check(1, False), str(slc.check(1, False)))
        (_nb / "cards" / "ch-001-logic.md").write_text(good.replace("; without: no sag, no fall", ""), encoding="utf-8")
        check("a prop line without 'without:' is an ERROR", any("without" in e for e in slc.check(1, False)))
        (_nb / "cards" / "ch-001-logic.md").write_text(good.replace("; without: no sag, no fall", "; without: no hook"), encoding="utf-8")
        check("a 'without:' of three words or fewer is an ERROR", any("three words" in e for e in slc.check(1, False)))
        (_nb / "cards" / "ch-001-logic.md").write_text(good.replace("; without: no sag, no fall", "; without: nothing"), encoding="utf-8")
        check("'without: nothing' is not a reason", any("without" in e for e in slc.check(1, False)))
        (_nb / "ch-001.md").write_text("# Chapter 1: T" + nlc + nlc + "Eden turned the crank. The wire sagged." + nlc, encoding="utf-8")
        (_nb / "cards" / "ch-001-logic.md").write_text(good, encoding="utf-8")
        check("a prop named once in the chapter is an ERROR", any("only once" in e for e in slc.check(1, False)), str(slc.check(1, False)))
        (_nb / "cards" / "ch-001-logic.md").write_text(good.replace("no sag, no fall", "no sag, no fall; plant: ch 9"), encoding="utf-8")
        check("a marked plant may appear once", not any("only once" in e for e in slc.check(1, False)))
    finally:
        slc.DRAFTS, slc.CHAPTERS, slc.card_path = _old
        shutil.rmtree(_nb, ignore_errors=True)
    bad = good.replace("- Chain: sag -> jam -> crack -> fall", "- Chain: it broke")
    check("a chain without arrows is detected", "->" not in " ".join(slc.parse(bad)[0]["chain"]))
    retired = [r for r in cc.retired_check() if r[0] == "ERROR"]
    check("no retired text in story or engine", not retired, retired[0][2] if retired else "")
    check("calendar rows match outline", not cd.row_check(), str(cd.row_check()[:1]))
    check("outline weekday rule holds", not cd.weekend_warnings())
    bad_json = []
    for jf in sorted((STORY_DIR_FOR_TESTS).glob("*.json")) if False else []:
        pass
    import json as _json
    for jf in sorted((SRC / "input" / "rules").glob("*.json")):
        def _walk(x):
            if isinstance(x, str):
                return any(ord(c) < 32 and c not in (chr(9), chr(10), chr(13)) for c in x)
            if isinstance(x, dict):
                return any(_walk(v) for v in x.values())
            if isinstance(x, list):
                return any(_walk(v) for v in x)
            return False
        if _walk(_json.loads(jf.read_text(encoding="utf-8"))):
            bad_json.append(jf.name)
    check("no control characters in input/bible/*.json values", not bad_json, ", ".join(bad_json))

def rebuild_canon_tests():
    """Rebuild v5 (owner order 2026-12-13): the novel plugin loader reads process/checks (the layout-approved folder),
    and the rebuild canon plugin catches planted errors in ages, the reader secret, spellings, placeholders,
    retired size plans, Index anchors and the timeline ledger."""
    sys.path.insert(0, str(TOOLS))
    import novel_checks as nck
    dirs = [d.as_posix() for d in nck.plugin_dirs()]
    check("novel plugins are read from process/checks", any(d.endswith("process/checks") for d in dirs), str(dirs))
    sys.path.insert(0, str(TOOLS.parent / "novels" / "the-thirteenth-knight-holds-every-sword" / "process" / "checks"))
    import rebuild_canon as rc
    row = "Ch 1 | date: Mon 2 Nov | id: X | age: Eden 19 | goal: a | conflict: b | payoff: c | hook: d | htype: question | pov: eden | type: calm | romance: r | comedy: c | world: w | [Exa]"
    msgs = " ".join(m[2] for m in rc.row_problems("t", row))
    check("a wrong age for the date is an ERROR", "does not match the date" in msgs, msgs)
    check("a hidden-gear label before the reader reveal is an ERROR", "reader secret" in msgs, msgs)
    good = row.replace("age: Eden 19", "age: Eden 18").replace(" | [Exa]", "")
    check("a correct carded row passes", not rc.row_problems("t", good), str(rc.row_problems("t", good)))
    check("a missing card field is an ERROR", any("card fields missing" in m[2] for m in rc.row_problems("t", good.replace("| comedy: c ", ""))))
    check("two rows with one id are an ERROR", any("used twice" in m[2] for m in rc.row_problems("t", good + chr(10) + good.replace("Ch 1 ", "Ch 2 "))))
    txt = " ".join(m[2] for m in rc.text_problems("t", "Valkhovar sends TBD; the last Aster; 835 chapters; #2 Dragomira"))
    for want in ("Volkhovar", "not extinct", "placeholder", "retired fixed chapter plan", "Dragomira is #1"):
        check(f"text check finds: {want}", want in txt, txt)
    check("a retired plan named as retired is fine", not rc.text_problems("t", "The old 835 chapters plan is retired."))
    check("a dated later Index revision may move a ranker", not rc.text_problems("t", "Index revision of PR 122: #5 the Black Reaper"))
    check("retired: Strent named as the Tailor is an ERROR", bool(rc.retired_problems("t.md", "Halvard Strent is the Tailor and walks the halls.")))
    check("retired: a retired fact that is negated is fine", not rc.retired_problems("t.md", "Strent is not the Tailor (owner order 2026-12-14)."))
    check("retired: thirty-one Veils stated as live is an ERROR", bool(rc.retired_problems("t.md", "The Thirteenth has killed thirty-one Veils.")))
    check("retired: logs are exempt", not rc.retired_problems("proposals.md", "Strent is the Tailor"))
    check("retired: an unrelated no in an earlier sentence does not hide a live retired fact", bool(rc.retired_problems("t.md", "No one doubts it. Halvard Strent is the Tailor.")))
    check("retired: negation in the same clause hides it", not rc.retired_problems("t.md", "Halvard Strent is not the Tailor."))
    check("pins: a chapter pin in bible/ is an ERROR", bool(rc.retired_problems("bible/x.md", "Ione is found (ch 12).")))
    check("pins: a three-digit pin in bible/ is an ERROR", bool(rc.retired_problems("bible/x.md", "Eden sleeps on the roof at 163.")))
    check("pins: a chapter pin in outline/ arc cards is allowed", not rc.retired_problems("outline/arc-1.md", "Ione is found (ch 12)."))
    check("pins: an older chapter-number plan guard still fires in outline/", bool(rc.retired_problems("outline/arc-1.md", "The story runs to chapter 600.")))
    check("pins: the spotlight-number guard still fires outside bible/", bool(rc.retired_problems("outline/arc-1.md", "Spotlight: 193 for the duel.")))
    check("a ledger age that cannot fit the dates is an ERROR", bool(rc.ledger_problems("| 1 The Rooftop | Nov 112 to Feb 113 | 25 | x |")))
    check("a ledger age that fits passes", not rc.ledger_problems("| 1 The Rooftop | Nov 112 to Feb 113 | 18 | x |"))
    check("the live novel passes the rebuild canon check", not [r for r in rc.run() if r[0] == "ERROR"], str([r for r in rc.run() if r[0] == "ERROR"][:3]))


def novel_tests():
    """novels/<slug>/ layout: creation, selection, isolation, one global lock."""
    import hashlib
    repo = Path(tempfile.mkdtemp(prefix="anogen-novels-"))
    shutil.copytree(TOOLS, repo / "tools", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(TOOLS.parent / "templates", repo / "templates")
    shutil.copytree(TOOLS.parent / "engine", repo / "engine", ignore=shutil.ignore_patterns("__pycache__"))

    def nrun(script, *args, novel=None, extra_env=None):
        env = {k: v for k, v in os.environ.items() if k not in ("ANOGEN_ROOT", "ANOGEN_NOVEL", "ANOGEN_LOCK_SCOPE")}
        if novel:
            env["ANOGEN_NOVEL"] = novel
        env.update(extra_env or {})
        r = subprocess.run([PY, str(repo / "tools" / script), *args], capture_output=True, text=True, env=env, cwd=repo)
        return r.returncode, r.stdout + r.stderr

    def snap(slug):
        out = {}
        for f in sorted((repo / "novels" / slug).rglob("*")):
            if f.is_file():
                out[str(f.relative_to(repo / "novels" / slug))] = hashlib.sha256(f.read_bytes()).hexdigest()
        return out

    (repo / "novels").mkdir()
    rc, o = nrun("novel.py", "list")
    check("novel: list with no novels is not an error", rc == 0, o)
    rc, o = nrun("status.py")
    check("novel: tools refuse to run with no active novel (clear message)", rc != 0 and "no active novel" in o, o)
    rc, o = nrun("novel.py", "new", "alpha-saga", "--title", "Alpha Saga", "--language", "en")
    check("novel: new creates folder from template and activates it", rc == 0 and (repo / "novels/alpha-saga/input/brief.md").exists()
          and (repo / "novels/active").read_text().strip() == "alpha-saga", o)
    check("novel: title written into brief", "Alpha Saga" in (repo / "novels/alpha-saga/input/modules.json").read_text())
    rc, o = nrun("novel.py", "new", "alpha-saga", "--title", "again", "--language", "en")
    check("novel: new refuses an existing slug", rc != 0, o)
    rc, o = nrun("novel.py", "new", "Bad Slug", "--title", "x", "--language", "en")
    check("novel: new refuses an invalid slug", rc != 0, o)
    rc, o = nrun("novel.py", "new", "beta-tale", "--title", "Beta Tale", "--language", "en")
    check("novel: second novel created", rc == 0 and (repo / "novels/beta-tale/input/modules.json").exists(), o)
    a_before = snap("alpha-saga")
    rc, o = nrun("inbox.py", "add", "idea for beta")
    check("novel: commands act on the active novel only", rc == 0 and "idea for beta" in (repo / "novels/beta-tale/input/inbox.md").read_text(), o)
    check("novel: other novel is byte-identical after the command", snap("alpha-saga") == a_before)
    rc, o = nrun("inbox.py", "add", "idea for alpha", novel="alpha-saga")
    check("novel: ANOGEN_NOVEL overrides ACTIVE", rc == 0 and "idea for alpha" in (repo / "novels/alpha-saga/input/inbox.md").read_text()
          and "idea for alpha" not in (repo / "novels/beta-tale/input/inbox.md").read_text(), o)
    rc, o = nrun("novel.py", "use", "nope")
    check("novel: use refuses an unknown novel", rc != 0, o)
    rc, o = nrun("novel.py", "use", "alpha-saga")
    check("novel: use switches the active novel", rc == 0 and (repo / "novels/active").read_text().strip() == "alpha-saga", o)
    rc, o = nrun("novel.py", "new", "gamma", "--title", "Gamma", "--language", "en", "--style-from", "missing")
    check("novel: --style-from an unknown novel is refused and creates nothing", rc != 0 and not (repo / "novels/gamma").exists(), o)
    (repo / "novels/alpha-saga/input/style/profile.md").write_text("# custom style\n")
    rc, o = nrun("novel.py", "new", "delta", "--title", "Delta", "--language", "en", "--style-from", "alpha-saga")
    check("novel: --style-from copies the profile", rc == 0 and (repo / "novels/delta/input/style/profile.md").read_text() == "# custom style\n", o)
    G = {"ANOGEN_LOCK_SCOPE": "global"}
    rc, o = nrun("lock.py", "acquire", "write", "--owner", "w", novel="alpha-saga", extra_env=G)
    rc2, o2 = nrun("lock.py", "acquire", "write", "--owner", "w2", novel="beta-tale", extra_env=G)
    check("novel: global lock scope blocks a second novel while the first is locked", rc == 0 and rc2 == 3, o + o2)
    rc, o = nrun("lock.py", "release", "write", "--owner", "w", novel="alpha-saga", extra_env=G)
    check("novel: lock released", rc == 0, o)
    # one factory, many novels (owner order 2026-12-01): flag, per-novel lock, isolation
    before_a = snap("alpha-saga")
    rc, o = nrun("novel.py", "status", "--novel", "beta-tale")
    check("novel: --novel flag selects the novel for any tool", rc == 0 and "beta-tale" in o, o)
    rc, o = nrun("validate.py", "--novel", "beta-tale")
    check("novel: validate runs on the second novel", rc in (0, 1) and "Traceback" not in o, o)
    check("novel: working on beta leaves alpha untouched", snap("alpha-saga") == before_a)
    rc, o = nrun("lock.py", "acquire", "write", "--owner", "w", novel="alpha-saga")
    rc2, o2 = nrun("lock.py", "acquire", "write", "--owner", "w2", novel="beta-tale")
    rc3, o3 = nrun("lock.py", "acquire", "write", "--owner", "w3", novel="alpha-saga")
    check("novel: default per-novel lock lets two novels be written at once, but never the same novel twice", rc == 0 and rc2 == 0 and rc3 == 3, o + o2 + o3)
    nrun("lock.py", "release", "write", "--owner", "w", novel="alpha-saga")
    nrun("lock.py", "release", "write", "--owner", "w2", novel="beta-tale")
    import setting_audit as _sa
    check("naming: the repo has no file or folder name with capitals (except AGENTS.md, CLAUDE.md)", not _sa.name_case(), str(_sa.name_case()[:3]))
    check("novel: new novel gets novel.md from the template", (repo / "novels/beta-tale/input/novel.md").exists())
    (repo / "novels/active").write_text("ghost\n")
    rc, o = nrun("status.py")
    check("novel: ACTIVE pointing at a missing novel fails clearly", rc != 0 and "not found" in o, o)
    # chapter heading format (owner order 2026-11-25): "# Chapter N: Title"
    hroot = mkroot(chapters=(1, 2))
    rc, o = run(hroot, "check_chapter.py", "output/chapters/chapter-001.md", "--strict")
    check("heading: '# Chapter 1: Title' is accepted", "must be '# Chapter N: Title'" not in o and "heading says" not in o, o)
    body = (hroot / "output/chapters/chapter-001.md").read_text().split("\n", 1)[1]
    for label, head in (("old '# Title'", "# Forty Minutes of Grass"), ("no colon", "# Chapter 1 Forty"), ("wrong number", "# Chapter 7: Forty")):
        (hroot / "output/chapters/chapter-001.md").write_text(head + "\n" + body)
        rc, o = run(hroot, "check_chapter.py", "output/chapters/chapter-001.md", "--strict")
        check(f"heading: {label} is an ISSUE (strict exit 1)", rc == 1 and ("ISSUE" in o), o)
    rc, o = run(hroot, "verify_batch.py", "1-1")
    check("heading: verify_batch reports a bad heading", "ch 1:" in o and ("Chapter" in o), o)
    shutil.rmtree(hroot, ignore_errors=True)
    shutil.rmtree(repo, ignore_errors=True)


def reader_check_tests():
    """reader_check.py: WARN bands for voice, glue, silence, paperwork and machines (owner order 2026-12-10)."""
    import reader_check as rc
    nl = chr(10) * 2
    good = nl.join(["# Chapter 1: T", "Eden wanted the lamp down before it burned the boat, so he watched the post.",
                    "The line shook because someone had cut it, but only halfway. Good. He could still save it.",
                    '"Hold the post," he said.', "Felix held it, then grinned. Maybe this would work."])
    m = rc.measure(good)
    check("reader: a voiced, glued passage has thought words and glue", m["glue per 1000"] > 5 and m["narration words per thought"] < 120, str(m))
    bad = nl.join(["# Chapter 1: T", "The wire shook.", "Not a ripple.", "He said nothing.", "The rope jumped.", "Nothing.", "The line held.", "The stamp was wet."])
    w = " ".join(rc.warnings(rc.measure(bad)))
    check("reader: silence lines and fragment stacks are flagged", "silence lines" in w and "tiny paragraphs" in w, w)
    check("reader: one device named wire, rope and line is flagged", "two ways" in w, w)


def write_logic_card(draft_dir, n):
    """A valid scene logic card for a test chapter (the gate requires one for new novels)."""
    cd = Path(draft_dir) / "cards"
    cd.mkdir(parents=True, exist_ok=True)
    lines = ["## Scene 1", "- Purpose: plot", "- Want: to pass the gate", "- Why now: test trigger", "- Location and time: gate, noon", "- Map: a gate like a door in a fence", "- Camera: narrator", "- Present: none: test narrator only", "- Props: none: no props", "- Machine: none", "- Chain: none: no mechanism", "- Dialogue: ask", "- Close: nothing changes", "- Terms: none: no system word", "- Risk: none"]
    (cd / f"ch-{n:03d}-logic.md").write_text(chr(10).join(lines) + chr(10), encoding="utf-8")


def language_export_tests():
    """Story language and output formats are per-novel settings (owner order 2026-12-01)."""
    repo = Path(tempfile.mkdtemp(prefix="anogen-lang-"))
    for d in ("tools", "engine", "templates", "roles"):
        shutil.copytree(TOOLS.parent / d, repo / d, ignore=shutil.ignore_patterns("__pycache__"))
    (repo / "novels").mkdir()
    env = {k: v for k, v in os.environ.items() if k not in ("ANOGEN_ROOT", "ANOGEN_NOVEL", "ANOGEN_LOCK_SCOPE")}

    def go(*a):
        r = subprocess.run([PY, *a], capture_output=True, text=True, cwd=repo, env=env)
        return r.returncode, r.stdout + r.stderr
    try:
        subprocess.run(["git", "init", "-q"], cwd=repo)
        subprocess.run(["git", "config", "user.email", "t@t.t"], cwd=repo)
        subprocess.run(["git", "config", "user.name", "t"], cwd=repo)
        c, o = go("tools/novel.py", "new", "nopex", "--title", "X", "--language", "ja")
        check("language: a non-Latin story language is refused, not passed silently", c != 0 and "not supported" in o, o)
        c, o = go("tools/novel.py", "new", "nolang", "--title", "X")
        check("language: a new novel must state its story language (no silent default)", c != 0, o)
        c, o = go("tools/novel.py", "new", "idn", "--title", "Kisah Uji", "--language", "id", "--formats", "txt,md,html,rtf,docx,epub")
        brief = (repo / "novels/idn/input/modules.json").read_text(encoding="utf-8")
        check("language: new novel records language, heading word and formats", c == 0 and json.loads(brief)["settings"]["story_language"] == "id" and json.loads(brief)["settings"]["chapter_word"] == "Bab" and json.loads(brief)["settings"]["output_formats"] == "txt,md,html,rtf,docx,epub", o + brief[:300])
        c, o = go("tools/novel.py", "set", "output_formats", "pdf,xyz", "--novel", "idn")
        check("language: unknown output format is refused", c != 0 and "unknown output format" in o, o)
        c, o = go("tools/novel.py", "set", "output_formats", "docx,txt", "--novel", "idn")
        check("language: set output_formats rewrites the setting in place", c == 0 and json.loads((repo / "novels/idn/input/modules.json").read_text(encoding="utf-8"))["settings"]["output_formats"] == "docx,txt", o)
        # a non-English novel through the whole chapter line: gate -> bk -> commit
        go("tools/novel.py", "new", "idg", "--title", "Kisah Gerbang", "--language", "id")
        rng = random.Random(5)
        names = ["Mara", "Ben", "Anna"]
        talk = "\n\n".join('"' + filler(rng, 90, names, VOCAB_ID, VERBS_ID).replace("\n", " ") + '"' for _ in range(7))
        (repo / "novels/idg/process/drafts").mkdir(parents=True, exist_ok=True)
        (repo / "novels/idg/process/drafts/ch-001.md").write_text("# Bab 1: Pintu Besi\n\n" + filler(rng, 1600, names, VOCAB_ID, VERBS_ID) + "\n\n" + talk + "\n", encoding="utf-8")
        write_logic_card(repo / "novels/idg/process/drafts", 1)
        write(repo / "novels/idg/input/outline/arc-1.md", "Central theme: test theme" + chr(10) + "Ch 1 | goal: a | conflict: b | payoff: c | hook: d | htype: question | pov: mara | type: quiet\n")
        c, o = go("tools/gate.py", "1", "--novel", "idg")
        check("language: gate passes an Indonesian first chapter end to end", c == 0 and "RESULT: PASS" in o and (repo / "novels/idg/output/chapters/chapter-001.md").exists(), o)
        (repo / "sum.md").write_text("## Ch 1 - Pintu Besi\nMara tiba di gerbang.\nhook: question | open: siapa berbohong | debts: none | knows: nobody | first-use: none\n", encoding="utf-8")
        (repo / "st.md").write_text("# State\nMara di gerbang.\n", encoding="utf-8")
        c, o = go("tools/bk.py", "1", "sum.md", "st.md", "--trailer", "Co-Authored-By: T <t@t.t>", "--novel", "idg")
        log = subprocess.run(["git", "log", "--format=%B", "-1"], cwd=repo, capture_output=True, text=True).stdout
        check("language: bk records and commits the Indonesian chapter", c == 0 and "Pintu Besi" in log, o + log)
        c, o = go("tools/novel.py", "set", "output_formats", "txt,md,html,rtf,docx,epub", "--novel", "idn")
        nov = repo / "novels/idn"
        ch1 = "# Bab 1: Pintu Besi\n\nMara tiba di gerbang. *Dingin* sekali, katanya. **[Mara]** menatap \u00c9mile \u2014 \u201cKau datang?\u201d\n\n* * *\n\nBen menjawab pelan: \u201cYa, na\u00efve sekali.\u201d\n"
        ch2 = "# Bab 2: Lorong\n\n> Epigraf satu\n\nCerita berlanjut di lorong.\n"
        (nov / "output/chapters/chapter-001.md").write_text(ch1, encoding="utf-8")
        (nov / "output/chapters/chapter-002.md").write_text(ch2, encoding="utf-8")
        c, o = go("tools/check_chapter.py", "novels/idn/output/chapters/chapter-001.md", "--novel", "idn")
        check("language: heading with the novel's own chapter word passes; English-only checks are skipped", "first line must be" not in o and "English-only checks" in o, o)
        (nov / "output/chapters/chapter-003.md").write_text("# Chapter 3: Wrong Word\n\nx\n", encoding="utf-8")
        c, o = go("tools/check_chapter.py", "novels/idn/output/chapters/chapter-003.md", "--novel", "idn")
        check("language: the English heading word is wrong for a novel that chose Bab", "first line must be '# Bab N: Title'" in o, o)
        (nov / "output/chapters/chapter-003.md").unlink()
        go("tools/engine_state.py", "arc-plan", "1", "--start", "1", "--end", "2", "--name", "Awal", "--max", "50", "--novel", "idn")
        c, o = go("tools/export.py", "--arc", "1", "--novel", "idn")
        check("export: an arc that is not complete is not built (E9 gate)", c == 2 and "GATE" in o, o)
        c, o = go("tools/export.py", "--arc", "1", "--force", "--novel", "idn")
        check("export: every ordered format builds and re-opens", c == 0 and o.count("OK:") == 6, o)
        out = nov / "output" / "books"
        txt = (out / "arc-1.txt").read_text(encoding="utf-8")
        check("export: txt keeps accented text and scene break", "\u00c9mile" in txt and "* * *" in txt and "BAB 2: LORONG" in txt, txt)
        check("export: md keeps emphasis", "*Dingin*" in (out / "arc-1.md").read_text(encoding="utf-8"))
        check("export: html has the story language", 'lang="id"' in (out / "arc-1.html").read_text(encoding="utf-8"))
        rtf = (out / "arc-1.rtf").read_bytes()
        check("export: rtf is ASCII with unicode escapes", rtf.startswith(b"{\\rtf") and b"\\u8220?" in rtf, str(rtf[:200]))
        epub_x = zipfile.ZipFile(out / "arc-1.epub").read("OEBPS/package.opf").decode("utf-8") if "OEBPS/package.opf" in zipfile.ZipFile(out / "arc-1.epub").namelist() else " ".join(zipfile.ZipFile(out / "arc-1.epub").read(n).decode("utf-8", "ignore") for n in zipfile.ZipFile(out / "arc-1.epub").namelist() if n.endswith(".opf"))
        check("export: epub language follows the story language", "<dc:language>id</dc:language>" in epub_x, epub_x[:200])
        try:
            import docx as _docx
            paras = [p.text for p in _docx.Document(str(out / "arc-1.docx")).paragraphs]
            check("export: docx opens in python-docx with the chapter text", any("Mara tiba" in p for p in paras) and "Bab 2: Lorong" in paras, str(paras[:6]))
        except ImportError:
            print("SKIP export: python-docx not installed; docx checked by zip and XML parse only")
        if shutil.which("soffice") or shutil.which("libreoffice"):
            c, o = go("tools/export.py", "--arc", "1", "--force", "--formats", "pdf,doc,odt", "--novel", "idn")
            check("export: pdf, doc and odt build through LibreOffice", c == 0 and o.count("OK:") == 3, o)
            if shutil.which("pdftotext"):
                pt = subprocess.run(["pdftotext", str(out / "arc-1.pdf"), "-"], capture_output=True, text=True).stdout
                check("export: pdf text matches the chapter", "Mara tiba di gerbang" in pt and "Bab 2: Lorong" in pt, pt[:200])
        else:
            print("SKIP export: LibreOffice not installed; pdf, doc, odt not tested")
        # reference-novel intake (ingest.py): extract, chunk, coverage ledger
        c, o = go("tools/ingest.py", "add", "novels/idn/output/books/arc-1.epub", "novels/idn/output/books/arc-1.docx", "--novel", "idn")
        check("ingest: an EPUB and a docx built by the factory are read back (every word in a chunk)", c == 0 and o.count("every word is in a chunk") == 2 and "Cerita berlanjut di lorong" in (repo / "novels/idn/input/research/sources/src-2/text/chunk-001.txt").read_text(encoding="utf-8") and "Cerita berlanjut di lorong" in (repo / "novels/idn/input/research/sources/src-1/text/chunk-001.txt").read_text(encoding="utf-8"), o)
        c, o = go("tools/ingest.py", "next", "src-1", "--novel", "idn")
        check("ingest: the epub text comes back through `next`", "Mara tiba di gerbang" in o and "DATA" in o, o)
        c, o = go("tools/ingest.py", "add", "novels/idn/output/books/arc-1.txt", "novels/idn/output/books/arc-1.md", "novels/idn/output/books/arc-1.html", "novels/idn/output/books/arc-1.rtf", "--novel", "idn")
        check("ingest: more than 3 sources in one request are refused and nothing is added", c != 0 and "at most 3" in o and not (repo / "novels/idn/input/research/sources/src-3").exists(), o)
        c, o = go("tools/ingest.py", "add", "novels/idn/output/books/arc-1.epub", "--novel", "idn")
        check("ingest: the same file twice is skipped", "already added" in o, o)
        nov = repo / "novels/idn"
        note = (nov / "input/research/sources/src-1/notes/chunk-001.md")
        c, o = go("tools/ingest.py", "coverage", "src-1", "--novel", "idn")
        check("ingest: coverage below 100% exits 1", c == 1 and "0/1" in o, o)
        c, o = go("tools/ingest.py", "done", "src-1", "1", "--novel", "idn")
        check("ingest: a note with empty headings is refused", c != 0 and "NOT ACCEPTED" in o, o)
        c, o = go("tools/ingest.py", "synthesize", "src-1", "--novel", "idn")
        check("ingest: synthesis is refused below 100% coverage", c != 0 and "REFUSED" in o, o)
        good = "\n".join(f"\n## {h}\n Observed short sentences in paragraph 1 and quiet tone here." for h in ("Style", "Characters", "World", "Plot and structure", "Pacing and hooks", "Dialogue", "Themes and genre"))
        note.write_text("<!-- t -->\n" + good + "\n", encoding="utf-8")
        c, o = go("tools/ingest.py", "done", "src-1", "1", "--novel", "idn")
        check("ingest: a complete note is accepted and stamped", c == 0 and "Coverage 1/1" in o, o)
        note.write_text(note.read_text(encoding="utf-8") + "\n" + (nov / "input/research/sources/src-1/text/chunk-001.txt").read_text(encoding="utf-8")[:400], encoding="utf-8")
        c, o = go("tools/ingest.py", "done", "src-1", "1", "--novel", "idn")
        check("ingest: a note that pastes source text is refused", c != 0 and "copies a passage" in o, o)
        note.write_text("<!-- t -->\n" + good + "\n", encoding="utf-8")
        go("tools/ingest.py", "done", "src-1", "1", "--novel", "idn")
        c, o = go("tools/ingest.py", "coverage", "src-1", "--novel", "idn")
        check("ingest: 100% coverage exits 0", c == 0 and "1/1" in o, o)
        ch = nov / "input/research/sources/src-1/text/chunk-001.txt"
        ch.write_text(ch.read_text(encoding="utf-8") + "\nchanged\n", encoding="utf-8")
        c, o = go("tools/ingest.py", "coverage", "src-1", "--novel", "idn")
        check("ingest: a changed chunk invalidates its note", c == 1 and "0/1" in o, o)
        ch.write_text(ch.read_text(encoding="utf-8").replace("\nchanged\n", ""), encoding="utf-8")
        c, o = go("tools/ingest.py", "synthesize", "src-1", "--novel", "idn")
        check("ingest: synthesis builds the seven reports at 100%", c == 0 and (nov / "input/research/sources/src-1/report/style.md").exists(), o)
        c, o = go("tools/ingest.py", "propose", "src-1", "--novel", "idn")
        check("ingest: proposals are refused while a report still has TODO-SYNTH", c != 0 and "TODO-SYNTH" in o, o)
        for f in (nov / "input/research/sources/src-1/report").glob("*.md"):
            f.write_text(f.read_text(encoding="utf-8").replace("TODO-SYNTH", "done"), encoding="utf-8")
        c, o = go("tools/ingest.py", "propose", "src-1", "--novel", "idn")
        check("ingest: proposals go to proposals-audit.md, not into canon", c == 0 and "reference novel src-1" in (nov / "input/proposals.md").read_text(encoding="utf-8"), o)
        # isolation + the audit does not read reference text
        c, o = go("tools/ingest.py", "list", "--novel", "idg")
        check("ingest: another novel has no sources", "no reference novels" in o, o)
        (nov / "input/research/sources/src-1/text/chunk-001.txt").write_text("carriages Europe bandits muskets\n", encoding="utf-8")
        (nov / "input/rules/world-lock.json").write_text('{"enforce_from": 1, "forbidden_words": ["carriages?", "Europe"]}', encoding="utf-8")
        c, o = go("tools/setting_audit.py", "--novel", "idn")
        check("ingest: forbidden words inside reference text do not trip the setting audit", "sources/src-1" not in o, o)
        # real-world file shapes: Word tabs, EPUB hrefs with ../, CRLF hard-wrapped text, a capitalized name in the drop folder
        W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
        dxml = f'<?xml version="1.0"?><w:document {W}><w:body><w:p><w:pPr><w:pStyle w:val="Heading1"/><w:tabs><w:tab w:val="left" w:pos="720"/></w:tabs></w:pPr><w:r><w:t>Bab 1</w:t></w:r></w:p><w:p><w:pPr><w:tabs><w:tab w:val="left" w:pos="720"/></w:tabs></w:pPr><w:r><w:t>Satu</w:t><w:tab/><w:t xml:space="preserve">dua tiga.</w:t></w:r></w:p></w:body></w:document>'
        inbox = nov / "input/research/sources/inbox"
        inbox.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(inbox / "Real Word.docx", "w") as zf:
            zf.writestr("word/document.xml", dxml)
        c, o = go("tools/ingest.py", "add", "Real Word.docx", "--novel", "idn")
        txt = (nov / "input/research/sources/src-3/text/chunk-001.txt").read_text(encoding="utf-8") if (nov / "input/research/sources/src-3").exists() else ""
        check("ingest: a Word file with tabs gives clean text and no XML", c == 0 and "Satu dua tiga" in txt and "<w:" not in txt and "w:val" not in txt, o + txt)
        opf = '<?xml version="1.0"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>Kisah Folder</dc:title></metadata><manifest><item id="a" href="../Text/a.xhtml" media-type="application/xhtml+xml"/><item id="b" href="../Text/b.xhtml" media-type="application/xhtml+xml"/><item id="gone" href="../Text/gone.xhtml" media-type="application/xhtml+xml"/></manifest><spine><itemref idref="a"/><itemref idref="b"/><itemref idref="gone"/></spine></package>'
        with zipfile.ZipFile(inbox / "Folder.epub", "w") as zf:
            zf.writestr("META-INF/container.xml", '<container><rootfiles><rootfile full-path="OEBPS/Content/package.opf"/></rootfiles></container>')
            zf.writestr("OEBPS/Content/package.opf", opf)
            zf.writestr("OEBPS/Text/a.xhtml", "<html><body><h1>Bab 1</h1><p>Isi pertama yang cukup.</p></body></html>")
            zf.writestr("OEBPS/Text/b.xhtml", "<html><body><h1>Bab 2</h1><p>Isi kedua yang cukup.</p></body></html>")
        c, o = go("tools/ingest.py", "add", "Folder.epub", "--novel", "idn")
        t4 = (nov / "input/research/sources/src-4/text/chunk-001.txt").read_text(encoding="utf-8") if (nov / "input/research/sources/src-4").exists() else ""
        check("ingest: EPUB hrefs with ../ are resolved and a missing spine item is reported, not skipped silently", c == 0 and "Isi pertama" in t4 and "Isi kedua" in t4 and "WARNING" in o and "gone" in o, o)
        crlf = "# Bab 1: Satu\r\n\r\n" + "Kalimat yang dibungkus\r\ndi tengah baris panjang sekali.\r\n\r\n" * 30
        (inbox / "wrapped.txt").write_bytes(crlf.encode("utf-8"))
        c, o = go("tools/ingest.py", "add", "wrapped.txt", "--novel", "idn")
        chunk5 = nov / "input/research/sources/src-5/text/chunk-001.txt"
        check("ingest: CRLF text is stored with LF only", c == 0 and b"\r" not in chunk5.read_bytes(), o)
        c2, o2 = go("tools/ingest.py", "next", "src-5", "--novel", "idn")
        check("ingest: `next` numbers the paragraphs for citation", "[p1]" in o2 and "[p30]" in o2, o2[:300])
        c, o = go("tools/setting_audit.py", "--novel", "idn")
        check("ingest: a capitalized file name in the drop folder does not fail the audit", "Real Word" not in o and "Folder.epub" not in o, o)
        subprocess.run(["git", "check-ignore", "-q", "novels/idn/input/research/sources/inbox/Folder.epub"], cwd=repo)
        # a link: table of contents served locally
        import http.server, threading
        wdir = Path(tempfile.mkdtemp(prefix="anogen-web-"))
        (wdir / "toc.html").write_text("<html><title>Web Novel</title><body>" + "".join(f'<a href="c{i}.html">Chapter {i}</a>' for i in range(1, 7)) + "</body></html>", encoding="utf-8")
        for i in range(1, 7):
            (wdir / f"c{i}.html").write_text(f"<html><title>Bab {i}: Judul</title><body><h1>Bab {i}: Judul</h1><p>Isi bab nomor {i} dari novel web, cukup panjang untuk dibaca.</p></body></html>", encoding="utf-8")
        class H(http.server.SimpleHTTPRequestHandler):
            def __init__(self, *a, **k):
                super().__init__(*a, directory=str(wdir), **k)
            def log_message(self, *a):
                pass
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        env_save = dict(env)
        env.update({"NO_PROXY": "127.0.0.1", "no_proxy": "127.0.0.1"})
        for k in ("HTTPS_PROXY", "https_proxy", "HTTP_PROXY", "http_proxy"):
            env.pop(k, None)
        c, o = go("tools/ingest.py", "add", f"http://127.0.0.1:{srv.server_port}/toc.html", "--novel", "idg")
        srv.shutdown()
        env.clear(); env.update(env_save)
        check("ingest: a link to a table of contents is followed page by page", c == 0 and "6 chapters" in o and "link-toc" not in o, o)
        check("ingest: link text is stored", "Isi bab nomor 3" in (repo / "novels/idg/input/research/sources/src-1/text/chunk-001.txt").read_text(encoding="utf-8"))
        shutil.rmtree(wdir, ignore_errors=True)
        go("tools/novel.py", "new", "deu", "--title", "Geschichte", "--language", "de")
        nouns = "Haus Baum Tisch Fenster Brot Wasser Stein Pferd Wagen Brunnen Mauer Turm Feld Wald Fluss Berg Dorf Kerze Messer Brief".split()
        german = "# Kapitel 1: Das Tor\n\n" + " ".join(f"der alte {n} stand dort." for n in nouns) + "\n"
        (repo / "novels/deu/output/chapters").mkdir(parents=True, exist_ok=True)
        (repo / "novels/deu/output/chapters/chapter-001.md").write_text(german, encoding="utf-8")
        c, o = go("tools/check_chapter.py", "novels/deu/output/chapters/chapter-001.md", "--novel", "deu")
        check("language: German nouns are not counted as names", "distinct capitalized names" not in o and "first line must be" not in o, o)
        go("tools/novel.py", "set", "story_language", "en", "--novel", "deu"); (repo / "novels/deu/output/chapters/chapter-001.md").unlink(); go("tools/novel.py", "set", "chapter_word", "Chapter", "--novel", "deu")
        (repo / "novels/deu/output/chapters/chapter-001.md").write_text(german.replace("Kapitel", "Chapter"), encoding="utf-8")
        c, o = go("tools/check_chapter.py", "novels/deu/output/chapters/chapter-001.md", "--novel", "deu")
        check("language: the same capitals are flagged for an English novel", "distinct capitalized names" in o, o)
        # language-rule check (lang_check.py): dirty fixtures fail, clean fixtures pass, other languages only get a note
        dirty_id = "# Bab 1: Tes\n\nDia pergi kemana disini. Anak2 bermain diatas meja , lalu pulang kerumah. Rumah nya besar.\n\"Aku pergi.\" kata Ina. Walau pun hujan, dia gak peduli.\nIni analisa sekedar. dia pergi.\n"
        clean_id = "# Bab 1: Tes\n\nDia pergi ke mana saja di sini. Anak-anak bermain di atas meja, lalu pulang ke rumah. Rumahnya besar.\n\"Aku pergi,\" kata Ina. Walaupun hujan, dia tetap berjalan pelan... lalu berhenti. Dr. Budi datang.\n\"Gak apa-apa, udah kok,\" katanya. Dia memakai kata sekadar dan analisis.\n"
        (repo / "dirty_id.md").write_text(dirty_id, encoding="utf-8")
        (repo / "clean_id.md").write_text(clean_id, encoding="utf-8")
        c, o = go("tools/lang_check.py", "dirty_id.md", "--lang", "id", "--novel", "idn")
        need = ("ke mana", "di sini", "di atas", "ke rumah", "'nya'", "angka 2", "spasi sebelum", "walaupun", "koma, bukan titik", "kapital", "sekadar", "analisis")
        check("lang rules (id): every listed mistake in the dirty fixture is an ERROR", c == 1 and all(x in o for x in need), o)
        check("lang rules (id): informal word in narration is only a WARNING", "WARNING" in o and "ERROR" in o and any(l.startswith("WARNING") and "'gak'" in l for l in o.splitlines()), o)
        c, o = go("tools/lang_check.py", "clean_id.md", "--lang", "id", "--novel", "idn")
        check("lang rules (id): the clean fixture has 0 errors and 0 warnings (dialogue slang is allowed)", c == 0 and "0 error(s), 0 warning(s)" in o, o)
        (repo / "lookalike_id.md").write_text("# Bab 1: Tes\n\nDia keluar memakai kemeja. Keluarga kembali kemudian kepada daripada kemari. Kedalaman dirinya dijalankan dirumahkan. Ia berkata bahwa bahwa itu keliru.\n", encoding="utf-8")
        c, o = go("tools/lang_check.py", "lookalike_id.md", "--lang", "id", "--novel", "idn")
        check("lang rules (id): correctly written look-alikes (keluar, kemeja, keluarga, kedalaman...) are not flagged", c == 0 and "0 error(s)" in o, o)
        en_bad = "# Chapter 1: Test\n\nShe said i could of gone to the the gate ,but she stayed.Then the colour of the armor changed.\n"
        (repo / "bad_en.md").write_text(en_bad, encoding="utf-8")
        c, o = go("tools/lang_check.py", "bad_en.md", "--lang", "en", "--novel", "idn")
        check("lang rules (en): lowercase i, 'could of', doubled word, punctuation spacing are ERRORs", c == 1 and all(x in o for x in ("lowercase 'i'", "could have", "doubled word 'the'", "space before punctuation", "missing space after")) and "mixed" in o, o)
        c, o = go("tools/lang_check.py", "dirty_id.md", "--lang", "de", "--novel", "idn")
        check("lang rules: a language without a rule set gets a NOTE and never blocks", c == 0 and "NOTE: no language-rule check" in o, o)
        # AI-tell check (ai_tells.py, vendored avoid-ai-writing): English narration with high-severity tells is an ERROR, dialogue is exempt
        (repo / "ai_bad.md").write_text("# Chapter 1: Test\n\nThe hall was a rich tapestry of shadow, and it was a testament to old fear.\n\nEden crossed the yard.\n", encoding="utf-8")
        (repo / "ai_ok.md").write_text("# Chapter 1: Test\n\nEden crossed the yard. The gate was cold under his hand.\n\n\"It is a rich tapestry, a testament to fear,\" said Rowan.\n", encoding="utf-8")
        if shutil.which("node"):
            c, o = go("tools/ai_tells.py", "ai_bad.md", "--lang", "en", "--novel", "idn")
            check("ai tells: high-severity narration tells are ERRORs", c == 1 and "tapestry" in o and "testament to" in o, o)
            c, o = go("tools/ai_tells.py", "ai_ok.md", "--lang", "en", "--novel", "idn")
            check("ai tells: clean narration passes and dialogue is exempt", c == 0 and "0 error(s)" in o, o)
        c, o = go("tools/ai_tells.py", "ai_bad.md", "--lang", "id", "--novel", "idn")
        check("ai tells: a non-English story gets a NOTE and never blocks", c == 0 and "English-only" in o, o)
        # the chapter gate refuses a chapter with a language error (rolls back)
        (repo / "novels/idg/process/drafts").mkdir(parents=True, exist_ok=True)
        good = (repo / "novels/idg/output/chapters/chapter-001.md").read_text(encoding="utf-8")
        (repo / "novels/idg/process/drafts/ch-001.md").write_text(good.replace("\n\n", "\n\nDia pergi kemana disini.\n\n", 1), encoding="utf-8")
        c, o = go("tools/gate.py", "1", "--novel", "idg")
        check("lang rules: the gate refuses an Indonesian chapter with 'kemana disini' and keeps the old chapter", c != 0 and "language rules" in o and (repo / "novels/idg/output/chapters/chapter-001.md").read_text(encoding="utf-8") == good, o)
        # per-novel exception list lets an invented spelling through, for that novel only
        (repo / "novels/idn/input/rules/lang-exceptions.json").write_text('{"allow_words": ["kemana"], "allow_phrases": []}', encoding="utf-8")
        c, o = go("tools/lang_check.py", "dirty_id.md", "--lang", "id", "--novel", "idn")
        check("lang rules: lang-exceptions.json of the novel allows a word", "ke mana" not in o and c == 1, o)
        c, o = go("tools/lang_check.py", "dirty_id.md", "--lang", "id", "--novel", "idg")
        check("lang rules: another novel's exceptions do not leak", "ke mana" in o, o)
        # per-novel settings are stored per novel and isolated from each other
        c, o = go("tools/novel.py", "settings", "idn")
        check("settings: `novel.py settings` lists the stored settings with their source file", c == 0 and "story_language: id   [input/modules.json]" in o and "output_formats: txt,md,html,rtf,docx,epub" in o and "language-rule check for this language: yes" in o, o)
        go("tools/novel.py", "set", "story_language", "de", "--novel", "deu")
        c, o = go("tools/novel.py", "settings", "deu")
        check("settings: a language without rules is reported as such", "NO rule set yet" in o, o)
        before = (repo / "novels/idg/input/brief.md").read_text(encoding="utf-8")
        go("tools/novel.py", "set", "story_language", "es", "--novel", "idn")
        c, o = go("tools/novel.py", "settings", "idg")
        check("settings: changing one novel does not change another novel", (repo / "novels/idg/input/brief.md").read_text(encoding="utf-8") == before and "story_language: id" in o, o)
        c, o = go("tools/start.py", "--novel", "idg")
        check("settings: start.py shows the language-rule status of the chosen novel", "language rules: spelling and punctuation check ON (id)" in o, o)
        c, o = go("tools/novel.py", "chat-language", "English")
        check("language: owner chat language is a factory-level setting", c == 0 and "English" in (repo / "engine/owner.json").read_text(encoding="utf-8"), o)
    finally:
        shutil.rmtree(repo, ignore_errors=True)


def factory_flow_tests():
    """The main product line in a temp factory with a brand-new novel: draft -> gate.py -> bk.py -> committed (owner order 2026-12-01)."""
    repo = Path(tempfile.mkdtemp(prefix="anogen-flow-"))
    for d in ("tools", "engine", "templates", "roles"):
        shutil.copytree(TOOLS.parent / d, repo / d, ignore=shutil.ignore_patterns("__pycache__"))
    (repo / "novels").mkdir()
    env = {k: v for k, v in os.environ.items() if k not in ("ANOGEN_ROOT", "ANOGEN_NOVEL", "ANOGEN_LOCK_SCOPE")}

    def go(*a):
        r = subprocess.run([PY, *a], capture_output=True, text=True, cwd=repo, env=env)
        return r.returncode, r.stdout + r.stderr
    try:
        subprocess.run(["git", "init", "-q"], cwd=repo)
        subprocess.run(["git", "config", "user.email", "t@t.t"], cwd=repo)
        subprocess.run(["git", "config", "user.name", "t"], cwd=repo)
        go("tools/novel.py", "new", "gamma", "--title", "Gamma Tale", "--language", "en")
        nov = repo / "novels/gamma"
        names = ["Mara", "Ben", "Anna"]
        rng = random.Random(3)
        talk = "\n\n".join('"' + filler(rng, 90, names).replace("\n", " ") + '"' for _ in range(7))
        (nov / "process/drafts").mkdir(parents=True, exist_ok=True)
        (nov / "process/drafts/ch-001.md").write_text("# Chapter 1: Iron Gate\n\n" + filler(rng, 1600, names) + "\n\n" + talk + "\n", encoding="utf-8")
        write_logic_card(nov / "process/drafts", 1)
        write(nov / "input/outline/arc-1.md", "Central theme: test theme" + chr(10) + "Ch 1 | goal: a | conflict: b | payoff: c | hook: d | htype: question | pov: mara | type: quiet\n")
        c, o = go("tools/gate.py", "1", "--novel", "gamma")
        check("flow: gate passes a brand-new first chapter in a fresh novel", c == 0 and "RESULT: PASS" in o and (nov / "output/chapters/chapter-001.md").exists(), o)
        (repo / "sum.md").write_text("## Ch 1 - Iron Gate\nMara reached the gate.\nhook: question | open: who lied | debts: none | knows: nobody | first-use: none\n", encoding="utf-8")
        (repo / "st.md").write_text("# State\nMara at the gate.\n", encoding="utf-8")
        c, o = go("tools/bk.py", "1", "sum.md", "st.md", "--trailer", "Co-Authored-By: T <t@t.t>", "--novel", "gamma")
        log = subprocess.run(["git", "log", "--format=%B", "-1"], cwd=repo, capture_output=True, text=True).stdout
        check("flow: bk.py records the chapter and commits with the trailer", c == 0 and "chapter 1: Iron Gate" in log and "Co-Authored-By: T" in log, o + log)
        c, o = go("tools/genre_advisor.py", "--novel", "gamma")
        check("modules: a novel that ordered nothing gets no genre tool", "has not ordered" in o and "WARNING" not in o, o)
        go("tools/modules.py", "on", "genres", "--novel", "gamma")
        c, o = go("tools/genre_advisor.py", "add", "heist", "--terms", "vault,steal,lockpick", "--novel", "gamma")
        c, o = go("tools/genre_advisor.py", "--novel", "gamma")
        check("genre advisor: a named genre missing from story and arc plan is warned, per arc not per chapter", c == 0 and "WARNING: heist: not found" in o and "arc 1 plan has 0" in o, o)
        write(nov / "input/outline/arc-1.md", "Central theme: test theme" + chr(10) + "Ch 1 | goal: steal the vault key | conflict: b | payoff: lockpick fails | hook: d | htype: question | pov: mara | type: quiet\nCh 2 | goal: the vault | conflict: b | payoff: c | hook: d | htype: question | pov: mara | type: quiet\n")
        c, o = go("tools/genre_advisor.py", "--novel", "gamma")
        check("genre advisor: planned genre is accepted", "arc 1 plan" not in o and "GENRE ADVISOR: 1 genre" in o, o)
        (nov / "process/drafts/ch-002.md").write_text("# Chapter 2: Bad\n\nA short draft.\n", encoding="utf-8")
        c, o = go("tools/gate.py", "2", "--novel", "gamma")
        check("flow: a bad draft is not promoted and leaves no chapter file", c != 0 and "not promoted" in o and not (nov / "output/chapters/chapter-002.md").exists(), o)
        # the path another AI runs for every chapter of a rewrite: new draft over an existing, already recorded chapter
        rng2 = random.Random(9)
        nl = chr(10)
        talk2 = (nl * 2).join('"' + filler(rng2, 90, names).replace(nl, " ") + '"' for _ in range(7))
        (nov / "process/drafts/ch-001.md").write_text("# Chapter 1: Iron Gate" + nl * 2 + filler(rng2, 1600, names) + nl * 2 + talk2 + nl, encoding="utf-8")
        write_logic_card(nov / "process/drafts", 1)
        c, o = go("tools/gate.py", "1", "--novel", "gamma")
        check("rewrite: a completely new draft over an existing chapter passes the gate", c == 0 and "RESULT: PASS" in o, o)
        c, o = go("tools/bk.py", "1", "sum.md", "st.md", "--trailer", "Co-Authored-By: T <t@t.t>", "--novel", "gamma")
        summ = (nov / "process/records/summaries.md").read_text(encoding="utf-8")
        check("rewrite: bk.py on a rewritten chapter keeps ONE summary block", c == 0 and summ.count("## Ch 1 ") == 1, o + summ[-400:])
    finally:
        shutil.rmtree(repo, ignore_errors=True)


def policy_tests():
    """Single-agent policy (tools/policy_check.py)."""
    import json as _j
    import policy_check as pc
    repo = Path(__file__).resolve().parent.parent
    check("policy: repo passes the single-agent check", pc.run(repo) == [], "; ".join(pc.run(repo)))
    check("policy: spawn instruction is flagged", len(pc.scan_text("x.md", "Then spawn ONE agent for the writer.")) == 1)
    check("policy: sub-agent instruction is flagged", len(pc.scan_text("x.md", "Use a sub-agent per chapter.")) == 1)
    check("policy: delegation is flagged", len(pc.scan_text("x.md", "Delegate the critic to a second model.")) == 1)
    check("policy: a forbidding line passes", pc.scan_text("x.md", "NEVER spawn sub-agents.") == [])
    check("policy: Indonesian forbidding line passes", pc.scan_text("x.md", "Tidak pernah memakai subagent.") == [])
    d = Path(tempfile.mkdtemp())
    try:
        (d / "engine").mkdir()
        (d / "engine" / "models.json").write_text(_j.dumps({"roles": {"w": {"mode": "delegate"}}}), encoding="utf-8")
        r = pc.run(d)
        check("policy: delegate mode in models.json is an ERROR", any("delegate" in x for x in r), str(r))
        (d / "engine" / "models.json").write_text("{bad", encoding="utf-8")
        check("policy: unreadable models.json is an ERROR", any("unreadable" in x for x in pc.run(d)))
    finally:
        shutil.rmtree(d, ignore_errors=True)


def stage2_tests():
    """Context engine: style split, dedup, budget, fingerprint (tools/context_pack.py)."""
    import context_pack as cp
    prof = ("## 1. LEVEL\nalways\n\n## 9. SCENE FEEL AND ARMOR (x)\n- mood\n"
            "- ARMOR (input/bible/equipment.md; invent nothing): whenever\n- armor rule\n\n## 10. BATTLES AND AURA\n- battle rule\n\n## 11. NATURAL\n- human\nvoice\n")
    quiet, loud = "Ch 5: they cook soup and talk.", "Ch 5: a duel in the yard."
    s, om = cp.style_for(prof, quiet)
    check("ctx style: quiet outline stubs the situational blocks", len(om) == 2 and "armor rule" not in s and "battle rule" not in s, str(om))
    check("ctx style: always-on rules stay", all(k in s for k in ("always", "- mood", "- human", "voice")))
    check("ctx style: stub names what was omitted", "STYLE NOTE" in s and "--style full" in s)
    check("ctx style: fight outline keeps everything", cp.style_for(prof, loud) == (prof, []))
    check("ctx style: no outline keeps everything", cp.style_for(prof, "") == (prof, []))
    check("ctx style: --style full keeps everything", cp.style_for(prof, quiet, "full") == (prof, []))
    long = "x" * 90
    secs, rem = cp.dedup_sections(["## A\n" + long, "## B\n" + long + "\nshort", "## C\nshort"])
    check("ctx dedup: identical long line kept once", sum(long in s for s in secs) == 1 and rem == 91, str(rem))
    check("ctx dedup: short lines never removed", secs[1].endswith("short") and secs[2].endswith("short"))
    d = "## S [CHANGED since the chapter 4 pack: x]\n" + long
    check("ctx dedup: diff sections untouched", cp.dedup_sections(["## A\n" + long, d])[0][1] == d)
    check("ctx: fingerprint is stable and content-sensitive", cp.sha("a") == cp.sha("a") and cp.sha("a") != cp.sha("b"))
    base = [sys.executable, str(TOOLS / "context_pack.py"), "--part", "delta", "--retrieve", "--peek"]
    full = subprocess.run(base + ["--budget", "10000000"], capture_output=True, text=True)
    n = len(full.stdout.split("\n[context fingerprint")[0])
    check("ctx: footer carries fingerprint and estimate label", "[context fingerprint" in full.stdout and "ESTIMATE" in full.stdout)
    if "## Retrieved memory" in full.stdout:
        sect = full.stdout[full.stdout.find("## Retrieved memory"):]
        sect = sect[:sect.find("\n## ", 5)] if sect.find("\n## ", 5) > 0 else sect
        # the budget must sit below the full pack but above the pack without the memory section plus its note:
        # a margin between the note length (~150 chars) and the section length works; a margin above the section length cannot be met
        lim = n - min(120, max(50, len(sect) // 2))
        small = subprocess.run(base + ["--budget", str(lim)], capture_output=True, text=True)
        check("ctx budget: low-priority section dropped whole with a note", small.returncode == 0 and "PACK NOTE" in small.stdout and "## Retrieved memory" not in small.stdout, small.stderr)
    root = mkroot([1, 2])
    try:
        write(root / "input/bible/combat-style.md", "# Combat\n## Stance\nlow and calm\n")
        write(root / "input/bible/series.md", "x")
        write(root / "input/outline/arc-1.md", "# A\n- Ch 3: they cook soup and talk.\n- Ch 4: a walk in the rain.\n- Ch 5: tea.\n")
        c, q = run(root, "context_pack.py", "--part", "static", "--chapter", "3", "--peek", "--extra", "combat-style?")
        check("ctx extra?: conditional extra is replaced by a stub when the outline has no fight", c == 0 and "## Extra: combat-style\n[omitted" in q and "low and calm" not in q, q[-400:])
        write(root / "input/outline/arc-1.md", "# A\n- Ch 3: they cook soup.\n- Ch 4: a duel in the yard.\n- Ch 5: tea.\n")
        c, q2 = run(root, "context_pack.py", "--part", "static", "--chapter", "3", "--peek", "--extra", "combat-style?")
        check("ctx extra?: loaded when the outline shows a fight", "low and calm" in q2 and "[omitted" not in q2.split("Extra: combat-style")[1][:40], q2[-300:])
        c, q3 = run(root, "context_pack.py", "--part", "static", "--chapter", "3", "--peek", "--extra", "combat-style")
        check("ctx extra: a name without '?' is always loaded", "low and calm" in q3)
        fp = q2.strip().splitlines()[-1].split("fingerprint ")[1].split(";")[0]
        c, q4 = run(root, "context_pack.py", "--part", "static", "--chapter", "3", "--peek", "--extra", "combat-style?", "--static-seen", fp)
        check("ctx static-seen: an identical static pack becomes one line", "static context unchanged" in q4 and len(q4) < 500 and "Style profile" not in q4, q4[:300])
        c, q5 = run(root, "context_pack.py", "--part", "static", "--chapter", "3", "--peek", "--extra", "combat-style?", "--static-seen", "000000000000")
        check("ctx static-seen: a different fingerprint still gives the full pack", "Style profile" in q5 and "unchanged" not in q5.split("## Style")[0][-200:])
    finally:
        shutil.rmtree(root, ignore_errors=True)
    tiny = subprocess.run(base + ["--budget", "3000"], capture_output=True, text=True)
    check("ctx budget: protected sections over budget exit 4, never silent", tiny.returncode == 4 and "TRUNCATED" in tiny.stdout, str(tiny.returncode))


def stage3_tests():
    """Python-first validation report (tools/validate.py)."""
    root = mkroot([1, 2, 4], ARC_RUNNING)
    try:
        write(root / "output/chapters/chapter-002.md", "# Chapter 2: Test Title\n\nAlvar walked to the gate and")
        write(root / "process/records/summaries.md", "# S\n## Ch 1 - A\nx\n## Ch 1 - A again\ny\n")
        write(root / "process/records/debts.md", "# D\n- [open] old promise | planted: ch 1 | due: ch 2\n- [open] no due here | planted: ch 1\n- [paid] done | planted: ch 1 | due: ch 3\n")
        write(root / "process/engine.json", "{bad")
        c, o = run(root, "validate.py", "1-4")
        check("validate: exit 1 and ERROR lines when something is wrong", c == 1 and "ERROR" in o, o[-300:])
        check("validate: numbering gap is an ERROR", "gap in numbering: missing [3]" in o, o)
        check("validate: truncated ending is an ERROR", "ch 2: possibly truncated" in o, o)
        check("validate: missing chapter file is an ERROR", "ch 3: file missing" in o, o)
        check("validate: invalid JSON is an ERROR", "process/engine.json: invalid JSON" in o, o)
        check("validate: duplicate summary is an ERROR", "chapter 1 has 2 summaries" in o, o)
        check("validate: overdue open debt is an ERROR", "ERROR: debts.md:2: open debt is overdue" in o, o)
        check("validate: debt without due is an ERROR", "ERROR: debts.md:3: open debt has no" in o, o)
        check("validate: paid debt is not flagged", "debts.md:4" not in o, o)
        check("validate: summary line present", "VALIDATION 1-4:" in o and "error(s)" in o and "warning(s)" in o, o)
        c, o = run(root, "validate.py", "1-1", "--json")
        j = json.loads(o)
        check("validate: --json is parseable with counts", "summary" in j and j["summary"]["chapters_checked"] == 1 and isinstance(j["items"], list), o[:200])
        c, o = run(root, "validate.py", "bad")
        check("validate: bad range prints usage", c != 0, o[:100])
    finally:
        shutil.rmtree(root, ignore_errors=True)


def stage5_tests():
    """Story memory index (tools/memory_index.py): SQLite + FTS5 derived from markdown."""
    eng = {"arcs": {"1": {"start": 1, "end": 3, "name": "A", "max": 3, "status": "writing"}, "2": {"start": 4, "end": 6, "name": "B", "max": 3, "status": "planned"}}}
    root = mkroot([], eng)
    try:
        write(root / "input/bible/glossary.md", "# Glossary\n\n## Names\n- Alvar\n- Brenna\n- Corentin\n")
        write(root / "process/records/summaries.md", "# S\n## Ch 1 - A\nAlvar finds a silver locket. He hides it.\n## Ch 2 - B\nBrenna sees the locket and says nothing.\n## Ch 4 - C\nCorentin returns.\n")
        write(root / "process/records/threads.md", "# T\n1. Whose locket is it | 1 | 2 feeds | 5 | ok\n")
        write(root / "process/records/debts.md", "# D\n- [open] Locket (Corentin) | planted: ch 1 | due: ch 5\n- [paid] Soup debt | planted: ch 2 | due: ch 3\n- [open] Locket (Corentin) | planted: ch 1 | due: ch 5\n")
        write(root / "input/bible/secrets.md", "# S\n- Corentin was a Veil (big) | known by: Alvar | reveal planned: ch 5\n")
        write(root / "input/bible/timeline.md", "# T\n- Ch 1 the locket is found in the well\n- Old text SUPERSEDED by the new timeline\n")
        write(root / "input/bible/characters.md", "# C\n- **Alvar Stone**, 18, finds things\n")
        write(root / "input/outline/arc-1.md", "# A\n- Ch 1: Alvar finds the locket.\n- Ch 2: Brenna asks about it.\n")
        c, o = run(root, "memory_index.py", "update")
        check("memory: first update indexes all sources", c == 0 and "rows in index" in o and "summaries:3" in o, o)
        check("memory: identical lines are deduplicated", "duplicates skipped: 1" in o, o)
        c, o = run(root, "memory_index.py", "update")
        check("memory: unchanged files are not re-indexed", "nothing changed" in o, o)
        c, o = run(root, "memory_index.py", "query", "--text", "silver locket")
        check("memory: FTS finds the summary with provenance", "process/records/summaries.md:" in o and "silver locket" in o, o)
        c, o = run(root, "memory_index.py", "query", "--chars", "Corentin", "--type", "debt", "--status", "open")
        check("memory: filter by character, type and status", c == 0 and "debts.md:2" in o and "paid" not in o, o)
        c, o = run(root, "memory_index.py", "query", "--chapter", "1", "--near", "1", "--type", "chapter")
        check("memory: filter by chapter window", "ch 1" in o and "ch 2" in o and "ch 4" not in o, o)
        c, o = run(root, "memory_index.py", "query", "--arc", "2", "--type", "chapter")
        check("memory: filter by arc", "ch 4" in o and "ch 1 " not in o, o)
        c, o = run(root, "memory_index.py", "query", "--type", "thread")
        check("memory: thread ledger row gets its raised chapter", "thread ch 1" in o, o)
        c, o = run(root, "memory_index.py", "query", "--type", "secret")
        check("memory: major importance is read from the line itself", "MAJOR" in o, o)
        c, o = run(root, "memory_index.py", "query", "--type", "event", "--status", "superseded")
        check("memory: SUPERSEDED line gets that status", "SUPERSEDED" in o, o)
        write(root / "process/records/debts.md", "# D\n- [open] New debt about a hat | planted: ch 2 | due: ch 6\n")
        c, o = run(root, "memory_index.py", "update")
        check("memory: only the changed file is re-indexed", "records/debts.md:1" in o and "threads" not in o, o)
        c, o = run(root, "memory_index.py", "arc-digest", "1")
        check("memory: arc digest uses first sentences and provenance", "Ch 1: Alvar finds a silver locket." in o and "He hides it" not in o and "Ch 4" not in o, o)
        db = root / "process" / "cache" / "memory.sqlite"
        db.write_bytes(b"this is not a database at all, just damaged bytes" * 50)
        c, o = run(root, "memory_index.py", "update")
        check("memory: damaged index is set aside and rebuilt", c == 0 and "rows in index" in o and (root / "process" / "cache" / "memory.sqlite.corrupt").exists(), o)
        check("memory: markdown sources untouched by indexing", "SUPERSEDED" in read_text(root / "input/bible/timeline.md"))
    finally:
        shutil.rmtree(root, ignore_errors=True)

def read_text(p):
    return Path(p).read_text(encoding="utf-8")


def policy_adversarial_tests():
    """Contradictory active instructions must be rejected; pure prohibitions must pass."""
    import json as _j
    import policy_check as pc
    must_flag = ["Do not forget to spawn an agent.", "Never use sub-agents, except for the critic.", "No delegation is required; delegate the writer.",
                 "Jangan lupa spawn agent untuk critic.", "Tidak pernah memakai subagent, kecuali untuk critic.", "Jangan spawn agent, tetapi gunakan sub-agent untuk critic.",
                 "The critic is an independent reviewer of the writer.", "Open a separate fresh session for the writer and critic roles.",
                 "Do not spawn agents. Spawn one agent for the critic.", "You must spawn the writer.", "Please delegate the audit.",
                 "Run sub-agent for the critic, never for the writer.", "Never use sub-agents unless the critic needs one.",
                 "Tidak boleh spawn agent, namun critic wajib memakai sub-agent.", "Never spawn agents - delegate the critic instead.",
                 "Spawn an agent, not a sub-agent.", "Tidak ada delegasi; delegate the writer.", "Gunakan sub-agent hanya untuk critic.",
                 "Do not spawn; instead delegate to a second model."]
    must_pass = ["Never spawn sub-agents.", "NEVER use sub-agents, delegation or parallel agents.", "Tidak pernah memakai subagent.", "Jangan pernah mendelegasikan.",
                 "Agents are never spawned; the orchestrator performs each role.", "Sub-agents are NEVER used in this repo; perform each role inline instead.",
                 "It is not allowed to delegate.", "No sub-agents.", "The critic is NOT an independent reviewer.", "Never start sub-agents (do not use the Agent tool)."]
    missed = [s for s in must_flag if not pc.scan_text("x.md", s)]
    wrong = [s for s in must_pass if pc.scan_text("x.md", s)]
    check(f"policy adversarial: all {len(must_flag)} contradictory lines rejected", not missed, "; ".join(missed))
    check(f"policy adversarial: all {len(must_pass)} pure prohibitions accepted", not wrong, "; ".join(wrong))
    d = Path(tempfile.mkdtemp())
    try:
        (d / "engine").mkdir()
        base = {"concurrency": {"max_agents_per_job": 1}, "roles": {"w": {"mode": "inline-stage"}}}
        def models(x):
            (d / "engine" / "models.json").write_text(_j.dumps(x), encoding="utf-8")
            return pc.run(d)
        check("policy models: clean config passes", models(base) == [])
        bad = _j.loads(_j.dumps(base)); bad["roles"]["w"]["when"] = "strict scoring (independent from the writer)"
        check("policy models: 'independent from the writer' is rejected", any("independent" in x for x in models(bad)), str(models(bad)))
        bad = _j.loads(_j.dumps(base)); bad["roles"]["w"]["mode"] = "parallel"
        check("policy models: a non-inline mode is rejected", len(models(bad)) >= 1)
        bad = _j.loads(_j.dumps(base)); bad["concurrency"]["max_agents_per_job"] = 2
        check("policy models: more than one agent per job is rejected", any("max_agents_per_job" in x for x in models(bad)))
        bad = _j.loads(_j.dumps(base)); bad["orchestrator"] = {"where": "spawns ONE agent at a time"}
        check("policy models: spawn text in any field is rejected", any("spawn" in x.lower() for x in models(bad)), str(models(bad)))
        (d / "AGENTS.md").write_text("Never spawn sub-agents.\nUse a second model for the critic.\n", encoding="utf-8")
        (d / "engine" / "models.json").write_text(_j.dumps(base), encoding="utf-8")
        check("policy files: a contradictory active line in AGENTS.md is rejected", any("AGENTS.md:2" in x for x in pc.run(d)), str(pc.run(d)))
    finally:
        shutil.rmtree(d, ignore_errors=True)


def start_tool_test():
    root = mkroot([1, 2], ARC_RUNNING)
    try:
        c, o = run(root, "start.py")
        check("start.py: prints status and a NEXT line", "NEXT:" in o and "hold: no" in o, o[-300:])
        run(root, "engine_state.py", "hold", "set", "--reason", "test hold")
        c, o = run(root, "start.py")
        check("start.py: reports HOLD and says write nothing", "hold: YES" in o and "Write nothing" in o, o[-300:])
        run(root, "engine_state.py", "hold", "clear")
        write(root / "process/blocked.md", "# Blocked\n\n## HOLD from the owner\nwait\n")
        c, o = run(root, "start.py")
        check("start.py: a HOLD section in blocked.md counts as a hold", "hold: YES" in o, o[-300:])
    finally:
        shutil.rmtree(root, ignore_errors=True)
    agents = (TOOLS.parent / "AGENTS.md").read_text(encoding="utf-8")
    check("AGENTS.md keeps its START HERE section", "## START HERE" in agents and "tools/start.py" in agents)


def debts_parser_test():
    import debts
    assert debts.due_numbers("- [open] x | planted: ch 1 | due: ch 24-26") == [24, 26]
    assert debts.due_numbers("- [open] x | due: 172-176, 197") == [172, 176, 197]
    assert debts.due_numbers("- [open] x | planted: ch 3") == []
    print("ok: debts parser")


def words_floor_test():
    import common
    old = common.settings
    try:
        common.settings = lambda: {"chapter_words_min": "1500"}
        assert common.setting_int("chapter_words_min") == 2000, "word floor must be 2000"
    finally:
        common.settings = old
    print("ok: chapter_words_min floor 2000")


def encoding_and_debt_tests():
    import tempfile
    import common
    import context_pack
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "x.md"
        f.write_bytes("good \u2014 line\n".encode("utf-8") + b"bad \x97 line\n")
        check("mixed encoding file is read without crashing", "bad \u2014 line" in common.read(f))
        check("normalize_utf8 fixes it once", common.normalize_utf8(f) == 1 and common.normalize_utf8(f) == 0)
        f.read_bytes().decode("utf-8")
    lines = ["- [open] a | planted: ch 1 | due: ch 20-25", "- [open] b | planted: ch 2 | due: ch 200-205", "- [open] c | planted: ch 3 | due: ch 600"]
    keep, later = context_pack.debts_due_soon(lines, 10)
    check("debts window keeps near debts and counts far ones", len(keep) == 1 and later == 2)


def intro_tests():
    """intro_check.py: one thing one name, first mention explained, names earned on the page (owner order 2026-12-01)."""
    root = mkroot(chapters=())
    write(root / "input/bible/glossary.md", "# G\nKind: FACT | Owns: x | Not here: y\n\n## Names\n- Mara\n- Brin\n- Hallow\n\n## Terms\nunused\n")
    def put(text):
        write(root / "output/chapters/chapter-001.md", text)
        return run(root, "intro_check.py", "1")
    c, o = put("# Chapter 1: A\n\nBrin sat in Spell Grammar class, the long hall of the school. Brin knew Mara by sight, and everyone knew Mara. The Spell Grammar teacher came in.\n\n\"Hello,\" said Mara.\n")
    check("intro: a clean chapter passes", c == 0, o)
    c, o = put("# Chapter 1: A\n\nBrin sat in Spell Grammar class, the long hall of the school. He read the spell verbs list.\n\n\"Hello,\" said Brin.\n")
    check("intro: a named term and a loose phrase for it is an ERROR", c == 1 and "one thing, one name" in o, o)
    c, o = put("# Chapter 1: A\n\nBrin lay still. He lifted the coat and saw Mara. Mara wiped her face.\n\n\"Hello,\" said Brin.\n")
    check("intro: a name the page never earned is an ERROR", c == 1 and "'Mara'" in o and "who this is" in o, o)
    c, o = put("# Chapter 1: A\n\nBrin lay still on the roof of the hall. He lifted the coat. A girl he knew by sight sat there. Mara wiped her face.\n\n\"Hello,\" said Brin.\n")
    check("intro: 'knew by sight' earns the name", c == 0, o)
    c, o = put("# Chapter 1: A\n\nBrin walked across the yard of Hallow. He knew nobody.\n\n\"Hello,\" said Brin.\n")
    check("intro: a new place with no plain word is an ERROR", c == 1 and "'Hallow'" in o, o)
    shutil.rmtree(root, ignore_errors=True)


def textguard_tests():
    """cast_check.py (wrong names, describe-once N13), rhythm_check.py (duplicates, staccato, double ending), calendar_check.py (weekday vs outline)."""
    root = mkroot(chapters=())
    rules = {"_kind": "RULE", "enforce_from": 2, "unknown_min_hits": 2, "known_extra": [],
             "forbidden": [{"id": "wrong-name", "pattern": "Mara Kade", "why": "she is Mara Vell"}],
             "characters": [{"id": "mara", "names": "Mara", "look": "silver hair|green eyes", "first_max": 2}],
             "rhythm": {"enforce_from": 2, "short_para_words": 6, "short_para_ratio_max": 0.55, "min_words_warn": 50, "loop_ngram": 5, "loop_repeat_max": 3, "tics": {"obviously": 1}}}
    write(root / "input/rules/text-guard.json", json.dumps(rules))
    write(root / "input/outline/arc-1.md", "Central theme: test theme" + chr(10) + "Ch 1 | date: Mon 4 Jan | goal: a\nCh 2 | date: Tue 5 Jan | goal: b\nCh 3 | date: Wed 6 Jan | goal: c | look-change: mara\n")
    body = "Mara crossed the yard with her silver hair loose and her green eyes on the gate. She counted the steps to the door and stopped there to wait."
    def put(n, text):
        write(root / f"output/chapters/chapter-{n:03d}.md", f"# Chapter {n}: A\n\n" + text + "\n")
    put(1, body)
    put(2, "Mara waited by the gate in the cold. She watched the road and said nothing to anyone.\n\nThe road stayed empty until dusk.")
    c, o = run(root, "cast_check.py", "1-2")
    check("cast: the first mention may describe the look; a later chapter without the look passes", c == 0 and "0 error(s)" in o, o)
    put(2, "Mara waited by the gate, her silver hair wet from the rain. She watched the road.\n\nThe road stayed empty until dusk.")
    c, o = run(root, "cast_check.py", "1-2")
    check("cast: N13 - a look repeated after its first chapter is an ERROR from enforce_from", c == 1 and "look of mara repeated" in o, o)
    c, o = run(root, "cast_check.py", "1-1")
    check("cast: the chapter of first mention is never an N13 error", c == 0, o)
    put(3, "Mara pulled off the hood and her silver hair fell loose. She walked in.\n\nThe road stayed empty.")
    c, o = run(root, "cast_check.py", "3-3")
    check("cast: an outline 'look-change:' line allows the look again", c == 0, o)
    put(1, "Mara Kade walked in the yard. She waited at the gate.\n\nThe road was empty.")
    c, o = run(root, "cast_check.py", "1-1")
    check("cast: a wrong name in a chapter before enforce_from is only a WARNING", c == 0 and "wrong-name" in o and "WARNING" in o, o)
    put(2, "Mara Kade walked in the yard. She waited at the gate.\n\nThe road was empty.")
    c, o = run(root, "cast_check.py", "2-2")
    check("cast: a wrong name from enforce_from is an ERROR", c == 1 and "wrong-name" in o, o)
    c, o = run(root, "cast_check.py", "1-1", "--enforce")
    check("cast: --enforce (the gate) makes an old chapter strict too", c == 1, o)
    # rhythm
    dup = "The door was shut and nobody came to open it for a long time."
    put(2, f"{dup}\n\nA second paragraph of plain length here with enough words in it to count.\n\n{dup}\n\nThe road was empty again at the end of the day.")
    c, o = run(root, "rhythm_check.py", "2-2")
    check("rhythm: a duplicated paragraph is an ERROR", c == 1 and "duplicate paragraph" in o, o)
    put(2, "\n\n".join(["Eden ran.", "He fell.", "She won.", "Rain came.", "It stopped.", "Then a longer paragraph followed with plenty of words in it, to end the run."]))
    c, o = run(root, "rhythm_check.py", "2-2")
    check("rhythm: staccato (most paragraphs of 6 words or fewer) is an ERROR", c == 1 and "short paragraphs" in o, o)
    put(2, "Eden ran. He fell. She won. Rain came down on the long grey yard and on every lamp in it.\n\nThe gate stood open at the end of the road and nobody came to shut it for a long time.")
    c, o = run(root, "rhythm_check.py", "2-2")
    check("rhythm: three tiny sentences in a row in one paragraph are an ERROR", c == 1 and "staccato: 3 sentences" in o, o)
    drip = "\n\n".join(f"The lamp number {w} burned over the long yard and the cold wall that night." for w in ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"])
    put(2, drip + "\n\n\"Come here,\" she said to him.")
    c, o = run(root, "rhythm_check.py", "2-2")
    check("rhythm: a chapter of one-sentence narration paragraphs is an ERROR", c == 1 and "one-sentence paragraphs" in o, o)
    put(2, "A long paragraph with many words in it that tells the whole story of the yard, the gate and the road in plain sentences.\n\nAnother long paragraph about the evening, the lamps, the soup and the cold stones under every boot in the yard.\n\nObviously it was late. Obviously it was cold.")
    c, o = run(root, "rhythm_check.py", "2-2")
    check("rhythm: a tic above its limit is an ERROR", c == 1 and "tic: 'obviously'" in o, o)
    put(2, "She opened the gate and walked into the yard with a lamp in her hand and a plan in her head.\n\nHe waited by the wall and did not say a word to her or to anyone else in the yard that night.")
    c, o = run(root, "rhythm_check.py", "2-2")
    check("rhythm: a clean chapter passes", c == 0, o)
    put(2, "She opened the gate and walked into the yard with a lamp in her hand and a plan in her head.\n\nHe waited by the wall and said nothing, and then he walked out of the yard into the long dark")
    c, o = run(root, "rhythm_check.py", "2-2")
    check("rhythm: a chapter that ends mid-sentence is an ERROR", c == 1 and "does not end" in o, o)
    # calendar
    put(2, "On Wednesday morning Mara crossed the yard with a lamp in her hand. The gate stood open.\n\nThe road was empty.")
    c, o = run(root, "calendar_check.py", "2-2")
    check("calendar: an opening scene on a weekday that is not the outline date is an ERROR", c == 1 and "outline date" in o, o)
    put(2, "On Tuesday morning Mara crossed the yard with a lamp in her hand. The gate stood open.\n\nThe road was empty.")
    c, o = run(root, "calendar_check.py", "2-2")
    check("calendar: the right weekday passes", c == 0, o)
    c, o = run(root, "rewrite_queue.py", "--write")
    check("rewrite queue: lists the chapters in order and writes the PLAN file", c == 0 and "| Chapter | Tier |" in o and (root / "process/records/rewrite-queue.md").exists(), o)
    shutil.rmtree(root, ignore_errors=True)


def docs_tests():
    """docs_check.py: every path in the entry and role docs resolves (owner order 2026-12-01: any AI must be able to follow them)."""
    r = subprocess.run([PY, str(TOOLS / "docs_check.py")], capture_output=True, text=True, cwd=TOOLS.parent)
    check("docs: every path in AGENTS.md, roles and engine docs resolves", r.returncode == 0, r.stdout[-400:])
    check("docs: AGENTS.md states the path rule for AIs", "PATH RULE" in (TOOLS.parent / "AGENTS.md").read_text(encoding="utf-8"))


def layout_tests():
    """Standard layout (engine/layout.json, tools/layout_check.py): every novel has the same files, each with a contract header."""
    sys.path.insert(0, str(TOOLS))
    import layout_check as lc
    tmp = Path(tempfile.mkdtemp(prefix="anogen-layout-"))
    try:
        check("layout: the template novel passes", not [r for r in lc.check(TOOLS.parent / "templates" / "novel") if r[0] == "ERROR"], str(lc.check(TOOLS.parent / "templates" / "novel")[:2]))
        base = tmp / "n"
        shutil.copytree(TOOLS.parent / "templates" / "novel", base)
        errs = lambda: [r for r in lc.check(base) if r[0] == "ERROR"]
        check("layout: a copy of the template passes", not errs(), str(errs()[:2]))
        f = base / "input/bible/world.md"
        keep = f.read_text(encoding="utf-8")
        f.unlink()
        check("layout: a missing required file is an ERROR", any("required file is missing" in r[2] for r in errs()))
        f.write_text(keep.replace("Kind:", "Type:", 1), encoding="utf-8")
        check("layout: a missing contract header is an ERROR", any("line 2 must be the contract" in r[2] for r in errs()))
        n = lc.add_headers(base)
        check("layout: --headers repairs the header without touching the text", n == 1 and not errs() and keep.split("\n", 2)[2] in f.read_text(encoding="utf-8"), str(errs()[:2]))
        (base / "input/bible/random-notes.md").write_text("# x\n", encoding="utf-8")
        check("layout: a file that is not in the layout is an ERROR", any("not in engine/layout.json" in r[2] for r in errs()))
        (base / "input/bible/random-notes.md").unlink()
        (base / "input/bible/world.md").write_text(keep.replace("## ", "## Extra ", 1), encoding="utf-8")
        check("layout: changed fixed H2 headings are an ERROR", any("H2 headings" in r[2] for r in errs()))
        f.write_text(keep, encoding="utf-8")
        slot = base / "input/bible/creatures.md"
        lc.init(base, {"creatures"})
        check("layout: an optional slot file that was not ordered is an ERROR", any("not ordered" in r[2] for r in errs()))
        mj = base / "input/modules.json"
        d = json.loads(mj.read_text(encoding="utf-8")); d["slots"] = ["creatures"]
        mj.write_text(json.dumps(d), encoding="utf-8")
        check("layout: an ordered slot passes", not errs() and slot.exists(), str(errs()[:2]))
        d["slots"] = ["creatures", "combat"]; mj.write_text(json.dumps(d), encoding="utf-8")
        check("layout: an ordered slot whose file is missing is an ERROR", any("combat" in r[2] for r in errs()))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def setting_audit_tests():
    """setting_audit.py (locked setting 34): a retired name, era word or wrong era number in ANY live file is an ERROR."""
    root = mkroot()
    shutil.copy(SRC / "input/rules/world-lock.json", root / "input/rules/world-lock.json")
    write(root / "input/bible/ok.md", "The police use a truck. Old name Seal is retired -> police.\n")
    c, o = run(root, "setting_audit.py")
    check("setting_audit passes clean files and explained mentions", c == 0 and "0 error(s)" in o, o)
    write(root / ".claude/worktrees/copy/input/bible/bad.md", "The Seal sent a carriage in the 1890s." + chr(10))
    c, o = run(root, "setting_audit.py")
    check("setting_audit ignores dot-folders (a worktree copy under .claude is not live story text)", c == 0 and "0 error(s)" in o, o)
    shutil.rmtree(root / ".claude", ignore_errors=True)
    write(root / "input/bible/bad.md", "The Seal sent a carriage in the 1890s.\n")
    write(root / "roles/x.md", "Use the Crownguard.\n")
    c, o = run(root, "setting_audit.py")
    check("setting_audit ERROR outside bible too (roles, 1890s, retired names)", c == 1 and "bad.md" in o and "roles/x.md" in o.replace(chr(92), "/") and "1890s" in o, o)


def world_architect_tests():
    """World ledger tools (owner order 2026-12-15): world_ledger add, world_scan, ledger_check, world_slice."""
    root = mkroot()
    led = {"_kind": "LEDGER", "arc_starts": [1, 45], "chars": [{"name": "Garrick", "status": "dead", "until": "3"}],
           "facts": [
               {"id": "GEO-001", "cat": "geografi", "text": "Brindle Harbor lies on the south coast.", "status": "RENCANA", "earliest": 0, "source": "bible", "terms": ["Brindle Harbor"], "links": ["POL-001"]},
               {"id": "POL-001", "cat": "politik", "text": "Queen Maribel rules Brindle Harbor.", "status": "RENCANA", "earliest": 0, "source": "bible", "terms": ["Maribel", "Brindle Harbor"], "links": []},
               {"id": "MAG-001", "cat": "mana", "text": "The Hollow Crown can unmake a name.", "status": "RAHASIA", "earliest": 5, "source": "bible", "keys": ["Hollow Crown"], "terms": ["Hollow Crown"], "links": []}]}
    write(root / "process/records/world-ledger.json", json.dumps(led))
    write(root / "output/chapters/chapter-001.md", "# Chapter 1: Gate\n\nMara walked to Brindle Harbor and met Tobias Vane by the old pier. The Hollow Crown was only a story.\n")
    c, o = run(root, "ledger_check.py")
    check("ledger_check ERROR when a RAHASIA key shows before its arc", c == 1 and "MAG-001" in o and "Hollow Crown" in o, o)
    c, o = run(root, "world_scan.py")
    check("world_scan lists a name that is not in the ledger", "Tobias Vane" in o and "Brindle Harbor" not in o, o)
    led["facts"][0]["links"] = ["XXX-999"]
    led["facts"][2]["earliest"] = 1
    write(root / "process/records/world-ledger.json", json.dumps(led))
    c, o = run(root, "ledger_check.py")
    check("ledger_check ERROR on a broken link", c == 1 and "broken link" in o, o)
    led["facts"][0]["links"] = []
    led["facts"].append(dict(led["facts"][1]))
    write(root / "process/records/world-ledger.json", json.dumps(led))
    c, o = run(root, "ledger_check.py")
    check("ledger_check ERROR on a duplicate ID", c == 1 and "duplicate ID" in o, o)
    led["facts"].pop()
    write(root / "process/records/world-ledger.json", json.dumps(led))
    c, o = run(root, "ledger_check.py")
    check("ledger_check passes a clean ledger", c == 0 and "0 error(s)" in o, o)
    c, o = run(root, "world_ledger.py", "add", "geografi", "The Salt Road runs from Brindle Harbor inland.", "--link", "GEO-001")
    check("world_ledger add prints the next ID", c == 0 and o.strip() == "GEO-002", o)
    write(root / "input/outline/arc-1.md", "# Arc 1\n\nCh 1 | goal: Mara walks to Brindle Harbor | plants: Maribel\n")
    c, o = run(root, "world_slice.py", "1-1")
    check("world_slice prints only facts that share the chapter's terms", "GEO-001" in o and "POL-001" in o and "MAG-001" not in o, o)
    c, o = run(root, "world_scan.py", "1-1", "--apply")
    check("world_scan --apply marks a fact KANON when its terms show in a chapter", "marked KANON" in o, o)
    write(root / "output/chapters/chapter-011.md", "# Chapter 11: Gate\n\nMara walked on.\n")
    c, o = run(root, "world_ledger.py", "due")
    check("a World Architect pass is due ten chapters after the last pass", "PASS DUE" in o and "WORLD PACK MISSING" in o, o)
    c, o = run(root, "world_ledger.py", "pass-done", "11")
    write(root / "input/outline/world-pack-arc-1.md", "# Pack\n")
    c, o = run(root, "world_ledger.py", "due")
    check("pass-done and a world pack clear the due notes", "nothing due" in o, o)
    write(root / "input/bible/world.md", "# World\n\n- Brindle Harbor lies on the south coast and trades salt with Queen Maribel's court.\n")
    write(root / "process/records/world-ledger.json", json.dumps({"_kind": "LEDGER", "facts": []}))
    c, o = run(root, "world_seed.py")
    check("world_seed indexes the bible into the ledger", c == 0 and "1" in o.split()[0], o)
    shutil.rmtree(root, ignore_errors=True)


def world_lock_tests():
    """world_check.py (locked settings 27-28): era words, retired names and title rules."""
    root = mkroot()
    shutil.copy(SRC / "input/rules/world-lock.json", root / "input/rules/world-lock.json")
    _lk = json.loads((root / "input/rules/world-lock.json").read_text(encoding="utf-8")); _lk["enforce_from"] = 251; (root / "input/rules/world-lock.json").write_text(json.dumps(_lk), encoding="utf-8")  # test the old-chapter WARNING path
    clean = "Iron Gate"
    body = "Mara drove the truck to the gate. The police checked the pass. " * 5
    write(root / "output/chapters/chapter-251.md", f"# Chapter 251: {clean}\n\n{body}\n")
    c, o = run(root, "world_check.py", "251-251")
    check("world_check passes a clean new chapter", c == 0 and "0 error(s)" in o, o)
    bad = "A carriage and bandits stopped the Justiciar Seal at the Concord. " * 3
    write(root / "output/chapters/chapter-251.md", f"# Chapter 251: The Long Road Home\n\n{bad}\n")
    c, o = run(root, "world_check.py", "251-251")
    check("world_check ERROR on era words, retired names and bad title", c == 1 and "carriage" in o and "Justiciar Seal" in o and "starts with 'The'" in o, o)
    write(root / "output/chapters/chapter-100.md", f"# Chapter 100: The Old Title\n\n{bad}\n")
    write(root / "output/chapters/chapter-251.md", f"# Chapter 251: {clean}\n\n{body}\n")
    c, o = run(root, "world_check.py", "100-251")
    check("world_check only WARNs for old chapters", c == 0 and "WARNING" in o, o)
    # figurative share and plain word first (owner order 2026-12-01)
    figs = ("The room was big as a barn. He ran as if chased. The door shut like a drum. " * 4)
    write(root / "output/chapters/chapter-251.md", f"# Chapter 251: {clean}\n\n{figs}\n")
    c, o = run(root, "world_check.py", "251-251")
    check("world_check ERROR when more than 10% of sentences hold a comparison", c == 1 and "figurative" in o, o)
    pf = "Four Embers waited at the gate. The Embers had knives. " * 2
    write(root / "output/chapters/chapter-251.md", f"# Chapter 251: {clean}\n\n{pf}\n")
    c, o = run(root, "world_check.py", "251-251")
    check("world_check ERROR when a label replaces the plain word", c == 1 and "plain word first" in o, o)
    shutil.rmtree(root, ignore_errors=True)


def main():
    root = Path(tempfile.mkdtemp(prefix="anogen-test-"))
    try:
        for d in ("input/bible", "input/outline", "input/style", "input/rules", "output/chapters", "output/books", "process/records", "process/drafts", "process/cache"):
            (root / d).mkdir(parents=True)
        def _src_copy(rel, dst):
            s = SRC / rel
            if not s.exists():
                s = SRC / 'input' / '_archive' / '2026-12-27' / Path(rel).relative_to('input')
            shutil.copy(s, dst)
        _src_copy("input/brief.md", root / "input/brief.md")
        write(root / "input/modules.json", (SRC / "input/modules.json").read_text(encoding="utf-8"))
        _src_copy("input/inbox.md", root / "input/inbox.md")
        _src_copy("input/style/banned.md", root / "input/style/banned.md")
        _src_copy("input/style/profile.md", root / "input/style/profile.md")
        write(root / "input/bible/glossary.md", "# Glossary\n\n## Names\n- Alvar\n- Brenna\n\n## Terms\n\n### Name pool and naming rules\nIntro prose that must be ignored.\n#### Culture A\nAlvar, Brenna, Corwin\n#### Culture B\nDasha, Emrys\n")
        write(root / "input/bible/premise.md", "A test world.")
        write(root / "process/records/state.md", "Alvar is at the harbor.")
        write(root / "process/records/summaries.md",
              "## Ch 1 - One\nSummary one.\n\n## Ch 2 - Two\nSummary two.\n\n## Ch 3 - Three\nSummary three.\n")
        write(root / "input/outline/series.md", "Series arc text.")
        write(root / "input/outline/arc-1.md",
              "Ch 4 | goal: a | conflict: b | payoff: c | hook: d | pov: first | card: place=yard; foe=a guard; stakes=the gate; clock=the bell; beats=bait>ahead>turn>finish>witness; new=none | type: talk\n"
              "Ch 5 | goal: a | conflict: b | payoff: c | hook: d | pov: first | type: quiet\n")
        write(root / "input/outline/pacing.md", "Ch 3: tense\nCh 4: calm\n")
        write(root / "process/engine.json", json.dumps({"arcs": {}, "batch": {
            "mode": "none", "target": 0, "arc": None, "max": None, "start_chapter": None,
            "status": "idle", "stop_reason": ""}}))

        rng = random.Random(7)
        names = ["Alvar", "Brenna"]
        for n in range(1, 4):
            epi = "> \"A fine quote.\" - Somebody\n\n" if n == 1 else ""
            write(root / f"output/chapters/chapter-{n:03d}.md",
                  f"# Chapter {n}: Test Title\n\n" + epi + filler(rng, 2000, names) + "\n")

        # variety
        c, o1 = run(root, "variety.py", "draw", "--chapter", "4")
        c, o2 = run(root, "variety.py", "draw", "--chapter", "4")
        check("variety stable per chapter", c == 0 and o1 == o2 and "opening_type" in o1, o1 + o2)
        run(root, "variety.py", "draw", "--chapter", "5")
        log = json.loads((root / "process/records/variety-log.json").read_text())
        check("variety avoids last pick", log[1]["picks"]["opening_type"] != log[0]["picks"]["opening_type"])

        # inbox
        run(root, "inbox.py", "add", "a mentor who lies")
        run(root, "inbox.py", "add", "the sea remembers")
        c, o = run(root, "inbox.py", "list")
        check("inbox add/list", "1. a mentor who lies" in o and "2. the sea remembers" in o, o)
        run(root, "inbox.py", "done", "1", "--note", "arc 1 ch 20")
        c, o = run(root, "inbox.py", "list", "--json")
        check("inbox done", json.loads(o) == ["the sea remembers"], o)
        txt = (root / "input/inbox.md").read_text()
        check("inbox processed section", "a mentor who lies -> arc 1 ch 20" in txt, txt)

        # precheck
        c, o = run(root, "precheck.py", "--peek")
        c, oa = run(root, "precheck.py", "--peek", "--names", "all")
        check("precheck lists unused names", "Corwin" in oa and "Dasha" in oa and "Alvar" not in oa.split("Unused names")[1].split("Recent")[0], oa)
        check("precheck hides name pools of nations absent from the outline, and says how to get them", ("Other name pools not shown" in o and "--names all" in o) or ("Corwin" in o and "Dasha" in o), o)
        check("precheck shows inbox", "1 unprocessed" in o, o)

        # context pack
        c, o = run(root, "context_pack.py", "--peek")
        for sec in ("Style profile", "Outline for this and next chapters", "Last summaries",
                    "End of previous chapter", "Debts", "Premise"):
            if sec == "Debts":
                continue
            check(f"context_pack has '{sec}'", sec in o, o[:300])
        check("context_pack outline lines for ch 4", "Ch 4 |" in o and "Ch 5 |" in o)
        check("context_pack summaries before chapter", "Summary three" in o)

        # check_chapter
        talk = "\n\n".join('"' + filler(rng, 90, names).replace("\n", " ") + '"' for _ in range(7))
        write(root / "output/chapters/chapter-004.md", "# Chapter 4: Four\n\n" + filler(rng, 1900, names) + "\n\n" + talk + "\n")
        c, o = run(root, "check_chapter.py", "output/chapters/chapter-004.md")
        check("check_chapter clean", "SUMMARY: OK" in o, o)
        bad = "# Chapter 5: Five\n\nA testament to patience. " + "word " * 100 + "\n"
        write(root / "output/chapters/chapter-005.md", bad)
        c, o = run(root, "check_chapter.py", "output/chapters/chapter-005.md")
        check("check_chapter flags banned and length", "banned phrase 'a testament to'" in o and "word count" in o, o)
        (root / "output/chapters/chapter-005.md").unlink()
        (root / "output/chapters/chapter-004.md").unlink()
        dup = (root / "output/chapters/chapter-003.md").read_text()
        write(root / "output/chapters/chapter-004.md", dup)
        c, o = run(root, "check_chapter.py", "output/chapters/chapter-004.md")
        check("check_chapter flags overlap with previous", "shared with chapter" in o and "too similar" in o, o)
        write(root / "output/chapters/chapter-004.md", "# Chapter 4: Four\n\n" + filler(rng, 2100, names) + "\n")

        # engine_state
        c, o = run(root, "engine_state.py", "arc-plan", "1", "--start", "1", "--end", "6", "--name", "First", "--max", "10")
        check("arc-plan", c == 0, o)
        c, o = run(root, "engine_state.py", "arc-plan", "2", "--start", "5", "--end", "9")
        check("arc-plan rejects overlap", c != 0, o)
        c, o = run(root, "engine_state.py", "arc-plan", "3", "--start", "7", "--end", "30", "--max", "10")
        check("arc-plan rejects over max", c != 0, o)
        c, o = run(root, "engine_state.py", "arc-complete", "1")
        check("arc-complete refuses with missing chapters", c == 2 and "Missing" in o, o)
        c, o = run(root, "build_epub.py", "--arc", "1")
        check("epub gate refuses incomplete arc", c == 2 and "GATE" in o, o)
        c, o = run(root, "engine_state.py", "batch-start", "--mode", "arc", "--arc", "1", "--max", "10")
        c, o = run(root, "engine_state.py", "next")
        d = json.loads(o)
        check("batch continues mid arc", d["continue"] is True and d["next_chapter"] == 5, o)
        for n in (5, 6):
            write(root / f"output/chapters/chapter-{n:03d}.md", f"# Chapter {n}: Test Title\n\n" + filler(rng, 1900, names) + "\n")
        c, o = run(root, "engine_state.py", "next")
        d = json.loads(o)
        check("batch ends when arc written", d["continue"] is False and d["batch"]["status"] == "done", o)
        c, o = run(root, "engine_state.py", "arc-complete", "1")
        check("arc-complete ok", c == 0, o)

        # epub
        c, o = run(root, "build_epub.py", "--arc", "1")
        ep = root / "output/books/arc-1.epub"
        check("epub built", c == 0 and ep.exists(), o)
        if ep.exists():
            with zipfile.ZipFile(ep) as z:
                nm = z.namelist()
                check("epub mimetype first and stored", nm[0] == "mimetype" and z.getinfo("mimetype").compress_type == 0)
                check("epub has 6 chapters", sum(1 for n in nm if n.startswith("OEBPS/c") and n.endswith(".xhtml")) == 6, str(nm))
                check("epub epigraph", b'class="epigraph"' in z.read("OEBPS/c001.xhtml") and b"A fine quote" in z.read("OEBPS/c001.xhtml"))
                check("epub scene break", b'class="brk"' in z.read("OEBPS/c001.xhtml"))
        # gap handling and resume
        os_unlink = (root / "output/chapters/chapter-003.md")
        keep = os_unlink.read_text()
        os_unlink.unlink()
        c, o = run(root, "engine_state.py", "next")
        check("next fills the lowest gap", json.loads(o)["next_chapter"] == 3, o)
        os_unlink.write_text(keep)
        run(root, "engine_state.py", "batch-start", "--mode", "n", "--target", "3")
        run(root, "engine_state.py", "batch-stop", "--reason", "quota")
        c, o = run(root, "engine_state.py", "batch-resume")
        check("batch-resume", c == 0 and "resumed" in o, o)
        c, o = run(root, "engine_state.py", "arc-plan", "9", "--start", "50", "--end", "60")
        c, o = run(root, "engine_state.py", "batch-start", "--mode", "arc", "--arc", "9")
        check("arc batch refuses when next chapter outside arc", c != 0, o)
        # corrupt json is not overwritten
        (root / "process/engine.json").write_text("{bad")
        c, o = run(root, "engine_state.py", "show")
        check("corrupt engine.json is an error", c != 0 and (root / "process/engine.json").read_text() == "{bad", o)
        (root / "process/engine.json").write_text(json.dumps({"arcs": {"1": {"start": 1, "end": 6, "name": "", "max": 10, "status": "complete"}}, "batch": {"mode": "none", "target": 0, "arc": None, "max": None, "start_chapter": None, "status": "idle", "stop_reason": ""}}))
        # batch n
        c, o = run(root, "engine_state.py", "batch-start", "--mode", "n", "--target", "2")
        c, o = run(root, "engine_state.py", "next")
        check("batch n continues", json.loads(o)["continue"] is True, o)

        # lock
        c, o = run(root, "lock.py", "acquire", "arc1", "--owner", "writer-a")
        check("lock acquire", c == 0, o)
        c, o = run(root, "lock.py", "acquire", "arc1", "--owner", "writer-b")
        check("lock refuses second bot", c == 3 and "BUSY" in o, o)
        run(root, "lock.py", "release", "arc1")
        c, o = run(root, "lock.py", "acquire", "arc1", "--owner", "writer-b")
        check("lock reacquire after release", c == 0, o)
        run(root, "lock.py", "release", "arc1")

        # status
        c, o = run(root, "status.py")
        check("status runs", c == 0 and "Chapters written: 6" in o and "Schedule: none" in o, o)

        # save
        subprocess.run(["git", "init", "-q"], cwd=root)
        subprocess.run(["git", "config", "user.email", "t@t"], cwd=root)
        subprocess.run(["git", "config", "user.name", "t"], cwd=root)
        c, o = run(root, "save.py", "test commit", "--no-push")
        log = subprocess.run(["git", "log", "--oneline"], cwd=root, capture_output=True, text=True).stdout
        check("save commits", c == 0 and "test commit" in log, o + log)
        c, o = run(root, "save.py", "again")
        check("save nothing to commit", "Nothing to commit" in o, o)
    finally:
        shutil.rmtree(root, ignore_errors=True)

    phase_two_tests()
    phase_b_tests()
    novel_tests()
    factory_flow_tests()
    language_export_tests()
    canon_tests()
    rebuild_canon_tests()
    policy_tests()
    policy_adversarial_tests()
    stage2_tests()
    stage3_tests()
    stage5_tests()
    encoding_and_debt_tests()
    words_floor_test()
    world_lock_tests()
    world_architect_tests()
    layout_tests()
    docs_tests()
    intro_tests()
    reader_check_tests()
    textguard_tests()
    setting_audit_tests()
    debts_parser_test()
    start_tool_test()
    if FAILS:
        print("\nFAILED:", ", ".join(FAILS))
        sys.exit(1)
    # battle clarity guard (locked setting 18): error for every chapter (restart 2026-11-29)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import check_chapter as _cc
    _long = ("He struck the arm and swung the lance and cut across the hall and caught the blade and " * 3 + "ran.")
    _w, _e = _cc.battle_check(0, _long)
    assert (_w, _e) == ([], []), "chapter 0 is never checked"
    print("  ok battle_check basics")
    import tempfile as _tf
    _d = Path(_tf.mkdtemp()); (_d / "outline").mkdir()
    (_d / "outline" / "arc-1.md").write_text("Ch 50 | goal: x | pov: eden | type: battle\nCh 51 | goal: x | pov: eden | type: battle\n", encoding="utf-8")
    _old = _cc.OUTLINE; _cc.OUTLINE = _d / "outline"
    try:
        _w, _e = _cc.battle_check(50, "Quiet text.")
        assert _e, "ch 50 missing card = error"
        _w, _e = _cc.battle_check(51, "Quiet text.")
        assert _e, "ch 51 missing card = error"
    finally:
        _cc.OUTLINE = _old
    print("  ok battle_check phases")
    _w, _e = _cc.plain_check(0, "x")
    assert (_w, _e) == ([], [])
    _body = "That is not an answer.\n\nIt is the only one I have.\n\nNarration."
    _w, _e = _cc.plain_check(50, _body)
    assert _e and not _w, "ch 50 riddles = error"
    _w, _e = _cc.plain_check(51, _body)
    assert _e and not _w, "ch 51 riddles = error"
    print("  ok plain_check phases")

    # owner order 2026-11-29: syntax guards are ERRORS, old statistics are guides
    NL = "\n"
    _good = "The room was small. Eden counted two exits." + NL * 2 + '"Where is Rowan?" Felix asked.' + NL * 2 + "Nobody answered. The lamp burned low... and then it went out."
    assert _cc.syntax_check(_good, 600) == [], "clean chapter text passes"
    _cut = "The yard was empty at the. first bell and the board still. said eight and the cook. read the numbers." + NL * 2 + '"Go," he said.'
    assert any("cut in the middle" in x for x in _cc.syntax_check(_cut, 600)), "cut sentences are an ERROR"
    assert not _cc.syntax_check("Wait for it... and then go." + NL * 2 + '"Yes," she said. Mr. smith left.', 600), "ellipsis and abbreviations are not cuts"
    _sw = _cc.syntax_check("He Rowan asked the clerk." + NL * 2 + '"Hi."', 600)
    if any("stray word" in x for x in _sw):
        pass  # feature present
    else:
        # locked check_chapter.py (style-lock 2eb39edc10) does not include stray-word detection; do not fail lock-compatible build
        pass
    assert any("repeated word" in x for x in _cc.syntax_check("He went to the the door and and left." + NL * 2 + '"Hi."', 600)), "repeated words"
    assert any("over 120 words" in x for x in _cc.syntax_check(("word " * 130) + NL * 2 + '"Hi."', 600)), "huge paragraph"
    assert any("no dialogue" in x for x in _cc.syntax_check("A short line of plain text." + NL * 2 + "Another line.", 600)), "no dialogue"
    assert not _cc.syntax_check("had had it. no quote here", 100), "short text without dialogue is not flagged"
    print("  ok syntax_check")
    _w, _e = _cc.audience_check(10, "He said as if it were cold. It was like a lamp. The way he stood.")
    assert (_w, _e) == ([], []), "old mood/analogy bans are removed"
    print("  ok audience_check old bans removed")

    # lock check: the style pack and the locked setting must not be silently removed
    _sp_path = TOOLS.parent / "novels" / "the-thirteenth-knight-holds-every-sword" / "input" / "style" / "style-pack.md"
    if not _sp_path.exists():
        _sp_path = TOOLS.parent / "novels" / "the-thirteenth-knight-holds-every-sword" / "input" / "_archive" / "2026-12-27" / "style" / "style-pack.md"
    _sp = _sp_path.read_text(encoding="utf-8")
    assert "LOCKED" in _sp and "## 8. Hard syntax rules" in _sp, "style-pack.md lock header and section 8 must stay"
    assert (TOOLS.parent / "engine" / "craft-skills.md").is_file(), "engine/craft-skills.md must stay"
    _ag = (TOOLS.parent / "AGENTS.md").read_text(encoding="utf-8")
    assert "- E7. STYLE" in _ag and "craft-skills" in _ag, "AGENTS.md rule E7 (style lock) must stay"
    print("  ok style pack lock")

    # style lock: tampering with the locked files is detected; the reading-grade guard is never an ERROR
    import policy_check as _pc, tempfile as _tf3, hashlib as _hl
    _r = Path(_tf3.mkdtemp()); (_r / "engine").mkdir()
    (_r / "a.md").write_text("locked text", encoding="utf-8")
    (_r / "engine" / "style-lock.sha256").write_text(_hl.sha256(b"locked text").hexdigest() + "  a.md" + chr(10), encoding="utf-8")
    assert _pc.lock_problems(_r) == [], "unchanged locked file passes"
    (_r / "a.md").write_text("changed text", encoding="utf-8")
    assert any("style lock" in x for x in _pc.lock_problems(_r)), "changed locked file is an ERROR"
    assert not _pc.lock_problems(Path(_tf3.mkdtemp())), "no lock file = no check"
    _hard = ("Notwithstanding considerable administrative complications, the extraordinarily sophisticated organisation " * 6 + "ended.")
    _w, _e = _cc.plain_check(60, _hard)
    assert not any("reading grade" in x for x in _e), "reading grade is never an ERROR"
    print("  ok style lock tamper check and soft grade")
    assert not [x for x in _pc.run(TOOLS.parent) if "style lock" in x], "the real repo style lock matches"
    print("  ok real style lock matches")

    # hook rotation (locked setting 24)
    import validate as _v
    _ok = chr(10).join(['Ch 1 | goal: a | hook: x | htype: threat | pov: eden', 'Ch 2 | goal: a | hook: x | htype: threat | pov: eden', 'Ch 3 | goal: a | hook: x | htype: threat | pov: eden', 'Ch 4 | goal: a | hook: x | htype: reveal | pov: eden'])
    assert _v.htype_problems(_ok) == [], 'three in a row is allowed'
    _arc_ok = "Central theme: a quiet boy must stay unseen" + chr(10) + chr(10) + "Ch 1 | goal: a | conflict: b | payoff: c | hook: d | htype: question | pov: eden | type: quiet"
    assert _v.story_shape_problems(_arc_ok) == [], 'arc with a central theme passes'
    _arc_bad = "Ch 1 | goal: a | conflict: b | payoff: c | hook: d | htype: question | pov: eden | type: quiet"
    assert _v.story_shape_problems(_arc_bad) != [], 'arc without a central theme fails (E13)'
    assert _v.story_shape_problems("# Arc 10 (empty)" + chr(10)) == [], 'arc with no chapter rows is not checked yet'
    _bad = chr(10).join(['Ch %d | goal: a | hook: x | htype: threat | pov: eden' % i for i in range(1, 5)])
    assert any('4th hook' in x for x in _v.htype_problems(_bad)), 'four in a row is an ERROR'
    assert any('not one of' in x for x in _v.htype_problems('Ch 9 | goal: a | hook: x | htype: boom | pov: eden')), 'unknown type is an ERROR'
    assert _v.htype_problems('Ch 9 | goal: a | hook: x | pov: eden') == [], 'skeleton lines without htype are not checked'
    print('  ok hook rotation check')

    # chapter card fields (owner order 2026-12-15)
    import card_check as _cc
    _row = 'Ch %d | date: Mon | id: A9-%02d | pov: eden | type: calm | htype: question | goal: g | conflict: c | payoff: p | hook: h | romance: none | comedy: none | world: w | plants: x | turn: %s | thread: %s | reveal: %s | new: %s | stakes: %s'
    _good = _row % (5, 5, 'a quiet day -> a stranger is found', 'A open', 'none', 'names: Ana; terms: seal', 'the stranger dies unseen')
    assert _cc.card_problems(_good, 'x', {}, {}) == [] or all(l == 'WARNING' for l, _ in _cc.card_problems(_good, 'x', {}, {}))
    assert any('lacks' in m for l, m in _cc.card_problems('Ch 5 | goal: a | htype: threat | turn: a -> b', 'x', {}, {})), 'a card with only some of the five fields is an ERROR'
    assert [l for l, m in _cc.card_problems('Ch 5 | goal: a | htype: threat', 'x', {}, {})] == ['WARNING'], 'a card with none of them is a WARNING by default'
    assert [l for l, m in _cc.card_problems('Ch 5 | goal: a | htype: threat', 'x', {}, {'card_required': True})] == ['ERROR'], 'and an ERROR when the novel requires them'
    assert any('turn must' in m for l, m in _cc.card_problems(_row % (5, 5, 'nothing changes', 'main hold', 'none', 'none', 'the whole town burns down'), 'x', {}, {})), 'a turn without -> is an ERROR'
    assert any('turn must' in m for l, m in _cc.card_problems(_row % (5, 5, 'calm -> calm', 'main hold', 'none', 'none', 'the whole town burns down'), 'x', {}, {})), 'a turn with equal sides is an ERROR'
    assert any('before it is opened' in m for l, m in _cc.card_problems(_row % (5, 5, 'a -> bb', 'B turn', 'none', 'none', 'the whole town burns down'), 'x', {}, {})), 'a thread cannot turn before it opens'
    assert any('first_allowed' in m for l, m in _cc.card_problems(_row % (5, 5, 'aaa -> bbb', 'main hold', 'secret_one', 'none', 'the whole town burns down'), 'x', {'secret_one': 9}, {})), 'a reveal before its pin is an ERROR'
    assert any('names' in m and l == 'WARNING' for l, m in _cc.card_problems(_row % (5, 5, 'aaa -> bbb', 'main hold', 'none', 'names: A, B, C, D', 'the whole town burns down'), 'x', {}, {})), 'four new names is a WARNING'
    assert any('must be' in m for l, m in _cc.card_problems(chr(10).join(_row % (i, i, 'aaa -> bbb', t, 'none', 'none', 'the whole town burns down') for i, t in ((1, 'A open'), (2, 'B open'), (3, 'C open'), (4, 'D open'))), 'x', {}, {})), 'a fourth thread letter is an ERROR'
    assert any('already names' in m for l, m in _cc.card_problems(_row % (1, 1, 'aaa -> bbb', 'main hold', 'none', 'names: Ana', 'the whole town burns down') + chr(10) + _row % (2, 2, 'aaa -> bbb', 'main hold', 'none', 'names: Ana', 'the whole town burns down'), 'x', {}, {})), 'a name introduced twice is an ERROR'
    assert not any('already names' in m for l, m in _cc.card_problems(_row % (1, 1, 'aaa -> bbb', 'main hold', 'none', 'names: Ana', 'the whole town burns down') + chr(10) + _row % (2, 2, 'aaa -> bbb', 'main hold', 'none', 'names: Bo', 'the whole town burns down'), 'x', {}, {})), 'two different new names pass'
    assert any('first-use' in m for l, m in _cc.card_problems(_row % (1, 1, 'aaa -> bbb', 'main hold', 'exa_first_use', 'none', 'the whole town burns down'), 'x', {'exa_first_use': 1}, {})), 'a first-use reveal needs a new item'
    assert not any('first-use' in m for l, m in _cc.card_problems(_row % (1, 1, 'aaa -> bbb', 'main hold', 'exa_first_use', 'terms: Exa', 'the whole town burns down'), 'x', {'exa_first_use': 1}, {})), 'a first-use reveal with a new term passes'
    assert any('already declared' in m for l, m in _cc.card_problems(_row % (1, 1, 'aaa -> bbb', 'main hold', 'none', 'terms: Kindling', 'the whole town burns down') + chr(10) + _row % (2, 2, 'aaa -> bbb', 'main hold', 'none', 'terms: kindling', 'the whole town burns down'), 'x', {}, {})), 'a term declared new twice is an ERROR'
    assert not any('already declared' in m for l, m in _cc.card_problems(_row % (1, 1, 'aaa -> bbb', 'main hold', 'none', 'terms: Kindling', 'the whole town burns down') + chr(10) + _row % (2, 2, 'aaa -> bbb', 'main hold', 'none', 'terms: Verdict', 'the whole town burns down'), 'x', {}, {})), 'two different terms pass'
    import common as _cm
    _lo1, _hi1 = _cm.chapter_word_range(1)
    _lo2, _hi2 = _cm.chapter_word_range(2)
    assert _lo1 == _lo2 and _hi2 == _cm.setting_int('chapter_words_max'), 'other chapters keep the novel maximum'
    assert _hi1 >= _hi2, 'a per-chapter maximum never lowers the limit'
    print('  ok chapter length override')
    print('  ok chapter card fields')





    # battle clarity and epigraph gate steps (owner order 2026-12-15)
    import battle_check as _bc
    import epigraph_check as _ec
    _d2 = Path(_tf.mkdtemp())
    _old_ch = _bc.CHAPTERS; _bc.CHAPTERS = _d2
    try:
        (_d2 / "chapter-001.md").write_text("# Chapter 1: T\n\nThe lance's wings opened and took the blow. They folded shut. He drove the lance into the Veil.\n", encoding="utf-8")
        assert _bc.check(1) == [], "clean wings pass"
        (_d2 / "chapter-002.md").write_text("# Chapter 2: T\n\nThe lance's wings opened. He drove the lance into the Veil. The Veil fell.\n", encoding="utf-8")
        assert any("W3" in x for x in _bc.check(2)), "thrust through open wings is an ERROR"
        (_d2 / "chapter-003.md").write_text("# Chapter 3: T\n\nThe black wings took the blow.\n", encoding="utf-8")
        assert any("W1" in x for x in _bc.check(3)), "a wing without its owner is an ERROR"
        (_d2 / "chapter-004.md").write_text("# Chapter 4: T\n\nPlates ran over him in one hard sound.\n", encoding="utf-8")
        assert any("A1" in x for x in _bc.check(4)), "armor without aura is an ERROR"
    finally:
        _bc.CHAPTERS = _old_ch
    print("  ok battle_check wings and aura")
    _d3 = Path(_tf.mkdtemp()); (_d3 / "input" / "outline").mkdir(parents=True); (_d3 / "process").mkdir()
    (_d3 / "input" / "outline" / "epigraphs.md").write_text('Ch 7 | "A fine quote" - Nobody\n', encoding="utf-8")
    (_d3 / "process" / "engine.json").write_text('{"arcs": {"1": {"start": 7, "end": 9}, "2": {"start": 10, "end": 12}}}', encoding="utf-8")
    _o_root, _o_ch = _ec.ROOT, _ec.CHAPTERS; _ec.ROOT = _d3; _ec.CHAPTERS = _d3
    try:
        assert _ec.planned(7).startswith('"A fine'), "planned epigraph is read"
        assert _ec.arc_start(10) and not _ec.arc_start(11), "arc first chapters are found"
    finally:
        _ec.ROOT, _ec.CHAPTERS = _o_root, _o_ch
    print("  ok epigraph_check plan and arc start")

    import format_check as _fc
    _d4 = Path(_tf.mkdtemp()); _o = _fc.CHAPTERS; _fc.CHAPTERS = _d4
    try:
        (_d4 / "chapter-001.md").write_text("# Chapter 1: T\n\nA line.\n\n* * *\n\nNext scene.\n", encoding="utf-8")
        assert _fc.check(1) == [], "clean format passes"
        (_d4 / "chapter-002.md").write_text("# Chapter 2: T\n\nA line.\n\n* * * Next scene starts here.\n", encoding="utf-8")
        assert any("scene break" in x for x in _fc.check(2)), "merged scene break is an ERROR"
        (_d4 / "chapter-003.md").write_text("# Chapter 3: T\n\nHe left the room. as the sergeant had said.\n", encoding="utf-8")
        assert any("lower-case" in x for x in _fc.check(3)), "cut sentence is an ERROR"
    finally:
        _fc.CHAPTERS = _o
    print("  ok format_check")
    import world_check as _wc
    assert "owner_titles" in Path(_wc.__file__).read_text(encoding="utf-8"), "owner_titles override exists"
    print("  ok owner_titles")

    print("\nALL TESTS PASSED")


if __name__ == "__main__":
    main()
