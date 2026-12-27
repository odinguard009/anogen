#!/usr/bin/env python3
"""Release gate orchestrator (Fase 3.6). No new checker logic; runs existing checks.

Usage:
  python tools/release_gate.py A-B [--novel SLUG] [--skip-build]
Checks: sync_master_canon --check, canon_check, calendar_check, validate A-B, format_check A-B,
        build dry check (python tools/build.py --help availability), asset/tag policy note.
Exit 0 = all required checks green. Exit 1 = failure.
"""
import subprocess, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PY = sys.executable

def run(args):
    r = subprocess.run([PY, *args], capture_output=True, text=True, cwd=REPO)
    out = (r.stdout or '') + (r.stderr or '')
    return r.returncode, out

def main():
    argv = sys.argv[1:]
    only = argv[argv.index('--novel') + 1] if '--novel' in argv else None
    skip_build = '--skip-build' in argv
    # range
    rng = None
    for a in argv:
        if a.startswith('--'): continue
        if a == only: continue
        rng = a; break
    if not rng:
        print('Usage: python tools/release_gate.py A-B [--novel SLUG] [--skip-build]')
        return 2
    a, _, b = rng.partition('-')
    lo, hi = a, b or a
    steps = [
        ('sync master canon', ['tools/sync_master_canon.py','--check']),
        ('canon check', ['tools/canon_check.py'] + (['--novel', only] if only else [])),
        ('calendar check', ['tools/calendar_check.py'] + (['--novel', only] if only else [])),
        ('validate range', ['tools/validate.py', f'{lo}-{hi}'] + (['--novel', only] if only else [])),
        ('format check range', ['tools/format_check.py', f'{lo}-{hi}'] + (['--novel', only] if only else [])),
    ]
    if not skip_build:
        steps.append(('build help (dry)', ['tools/build.py', '--help']))
    failed = []
    for name, args in steps:
        code, out = run(args)
        bad = code != 0
        # format_check prints WARNs but exits 0 unless errors; keep exit code as truth
        print(('FAIL' if bad else 'ok  ') + ' ' + name)
        if bad:
            failed.append(name)
            for line in out.splitlines():
                if 'ERROR' in line or 'FAIL' in line or line.strip().startswith('Traceback'):
                    print('     ' + line[:220])
            if not any(('ERROR' in line or 'FAIL' in line) for line in out.splitlines()):
                for line in out.strip().splitlines()[-5:]:
                    print('     ' + line[:220])
    print('NOTE: asset/tag overwrite policy is PENDING owner decision (DPN-001). release_upto.py currently refuses overwrite existing tag.')
    print('RELEASE_GATE:', 'GREEN' if not failed else f'RED ({len(failed)} failing: {", ".join(failed)})')
    return 1 if failed else 0

if __name__ == '__main__':
    sys.exit(main())
