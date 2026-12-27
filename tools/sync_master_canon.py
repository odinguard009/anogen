#!/usr/bin/env python3
"""Sync/check derived machine files against master-canon (Fase 3.5 scaffold).
Usage:
  python tools/sync_master_canon.py --check
  python tools/sync_master_canon.py --write  (metadata-only scaffold)
MASTER_CANON (process/records/master-canon.md) wins.
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
NOVEL = ROOT / 'novels' / 'the-thirteenth-knight-holds-every-sword'
MASTER = NOVEL / 'process' / 'records' / 'master-canon.md'
WORLD = NOVEL / 'input' / 'rules' / 'world-lock.json'
REVEAL = NOVEL / 'input' / 'rules' / 'reveal-guard.json'
CANON_FACTS = NOVEL / 'input' / 'rules' / 'canon-facts.json'

def load_json(p): return json.loads(p.read_text(encoding='utf-8'))

LOCKED_WORLD_NOTES = {
  "vault_card": "Vault Card = universal Aiwa-spark access; hard Zerphinia-only for storage/summon. Eden exception: living body in Vault Card (human/spirit beast) sparingly.",
  "aevaseed_rule": "Aevaseed 1 word. Unbind 2 words contains Aevaseed name. Overbloom 3 words contains Aevaseed name. No Tenet term.",
  "dragon_armor": "Dragon armor Arc 17+ only, max 300s, requires pact/agreement + recovered Sovereign relic. Eden combined [Asterion Xulvyr Nocthrone].",
}
LOCKED_RETIRED = {
  "Vacuss Door": "Noctyrr Gate",
  "Tollis": "Tesk",
  "Eclipse Sovereign": "Asterion Xulvyr Nocthrone (Eden combined dragon armor)",
}


def check():
    errs = []
    if not MASTER.exists(): return [f'MISSING {MASTER}']
    master = MASTER.read_text(encoding='utf-8')
    for label, p in [('world-lock.json', WORLD), ('reveal-guard.json', REVEAL), ('canon-facts.json', CANON_FACTS)]:
        if not p.exists(): errs.append(f'MISSING {p}'); continue
        d = load_json(p)
        if 'master' not in str(d.get('_derived_from','')).lower() or 'canon' not in str(d.get('_derived_from','')).lower():
            errs.append(f'{label}: missing _derived_from master-canon marker')
    world = load_json(WORLD)
    notes = world.get('canon_sync_notes', {})
    for k, needle in {'vault_card':'Zerphinia-only','aevaseed_rule':'Aevaseed 1 word','dragon_armor':'Arc 17+'}.items():
        if needle.lower() not in str(notes.get(k,'')).lower(): errs.append(f'world-lock.json: canon_sync_notes.{k} missing "{needle}"')
    # cast sanity: detect stale legacy name in detailed cast entries (generic)
    cast = world.get('cast', {})
    cast_text = json.dumps(cast, ensure_ascii=False) if not isinstance(cast, str) else cast
    if 'Tollis' in cast_text:
        errs.append('world-lock.json: cast still has stale Tollis')
    rn = world.get('retired_names', {})
    for k,v in LOCKED_RETIRED.items():
        if rn.get(k) != v:
            errs.append(f'world-lock.json: retired_names missing {k} -> {v}')
    # stale checks (allow retired_names mapping entries)
    wt = WORLD.read_text(encoding='utf-8')
    # allow only the retired_names mapping line
    for i,line in enumerate(wt.splitlines(),1):
        if 'Tollis' in line and 'retired_names' not in line and '"Tollis": "Tesk"' not in line:
            errs.append(f'world-lock.json: stale Tollis outside retired_names (line {i})')
            break
    cft = CANON_FACTS.read_text(encoding='utf-8')
    if 'legacy-name Rill+Tollis' in cft: errs.append('canon-facts.json: stale legacy-name Rill+Tollis')
    for needle in ['Asterion Xulvyr Nocthrone','Noctyrr Veythrun','Zerphinia-only']:
        if needle not in master: errs.append(f'master-canon.md missing locked marker: {needle}')
    # canon-facts sanity
    cf = load_json(CANON_FACTS)
    facts = cf.get('facts', []) if isinstance(cf, dict) else []
    if isinstance(facts, list):
        blob = json.dumps(facts, ensure_ascii=False)
        if 'Tollis' in blob: errs.append('canon-facts.json: stale Tollis in facts')
        if 'Tesk' not in blob: errs.append('canon-facts.json: expected Tesk fact missing')
        # referenced files should exist (deterministic drift guard)
        for fct in facts:
            fp = fct.get('file','')
            if fp and not (NOVEL / fp).exists():
                errs.append(f'canon-facts.json: referenced file missing: {fp}')
    # world-lock deterministic canon markers
    wt2 = WORLD.read_text(encoding='utf-8')
    for needle in ['Noctyrr', 'Arkheva', 'Corvalis', 'Tesk', 'Zerphinia-only']:
        if needle not in wt2:
            errs.append(f'world-lock.json: missing locked marker: {needle}')
    if 'Tollis' in wt2 and '"Tollis": "Tesk"' not in wt2:
        # handled above but keep explicit
        pass
    for i,line in enumerate(wt2.splitlines(),1):
        if 'Eclipse Sovereign' in line and 'retired_names' not in line and '"Eclipse Sovereign": "Asterion Xulvyr Nocthrone' not in line:
            errs.append(f'world-lock.json: stale Eclipse Sovereign outside retired_names (line {i})')
            break
    # master-canon must contain key anchors
    for needle in ['Asterion Xulvyr Nocthrone','Noctyrr Veythrun','Zerphinia-only','Sepiroth Gate','Noctyrr Gate','Hollowbrand']:
        if needle not in master: errs.append(f'master-canon.md missing locked marker: {needle}')
    # world-lock.md derived note
    wlmd = NOVEL / 'input' / 'rules' / 'world-lock.md'
    if wlmd.exists():
        txt = wlmd.read_text(encoding='utf-8')
        if 'DERIVED/REFERENCE NOTE' not in txt:
            errs.append('world-lock.md: missing derived/reference note')
    return errs

def write_mode():
    # world-lock.json
    w = load_json(WORLD)
    w['_derived_from'] = 'master-canon.md v1.1. Do not hand-edit canon facts; sync from master-canon.'
    w['_derived_updated'] = '2026-12-27'
    notes = w.setdefault('canon_sync_notes', {})
    notes.update(LOCKED_WORLD_NOTES)
    rn = w.setdefault('retired_names', {})
    rn.update(LOCKED_RETIRED)
    WORLD.write_text(json.dumps(w, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
    print('UPDATED world-lock.json (metadata + locked notes/retired_names)')

    for p in [REVEAL, CANON_FACTS]:
        d = load_json(p)
        d['_derived_from'] = 'master-canon.md v1.1. Do not hand-edit canon facts; sync from master-canon.'
        d['_derived_updated'] = '2026-12-27'
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
        print('UPDATED metadata only:', p.name)
    print('NOTE: full prose/field generation still limited to deterministic locked mappings; master-canon remains source.')

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else '--check'
    if mode == '--write': write_mode()
    errs = check()
    if errs:
        print(f'SYNC_MASTER_CANON: {len(errs)} issue(s)')
        for e in errs: print('ERROR:', e)
        sys.exit(1)
    print('SYNC_MASTER_CANON: OK')

if __name__ == '__main__': main()
