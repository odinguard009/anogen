#!/usr/bin/env python3
"""Index the bible into the world ledger (World Architect, owner order 2026-12-15). 0 tokens, standard library only.
Turns every bullet, numbered line and table row of the bible files into one ledger fact (category by file and keywords;
the categories are heuristic). Refuses to run when the ledger already holds facts (use --force to start over; hand-added
facts, chars and keys are then lost). The bible wins over the ledger text."""
import re, sys, json
import world_ledger as W
from common import BIBLE
if W.load()["facts"] and "--force" not in sys.argv:
    print("world_seed: the ledger already has facts; use --force to rebuild it"); sys.exit(0)
FILES={'world.md':'geografi','groups.md':'faksi','systems.md':'mana','creatures.md':'monster','characters.md':'tokoh','equipment.md':'ekonomi','timeline.md':'sejarah','relationships.md':'tokoh','secrets.md':'tokoh','combat.md':'mana','premise.md':'sejarah','kits.md':'mana','appearance.md':'tokoh'}
KW=[('dewa',r'\b(sovereign|gods?|creator|seal)\b'),('politik',r'\b(king|duchy|duke|kingdom|crown|council|treaty|law|court|assembly|ministry|minister|war|throne|empire)\b'),
('akademi',r'\b(academy|school|squad|committee|teacher|exam|students?)\b'),('monster',r'\b(creature|monster|invader|beast|nest|horde)\b'),
('ekonomi',r'\b(trade|price|coin|market|factory|smith|forge|ore|engine|aircraft|train|lamp|radio|telephone|rifle|gear|armor)\b'),('culture',r'\b(language|names?|religion|festival|custom|song|food|dress|rite)\b'),
('faksi',r'\b(order of|guild|league|cell|guard|police|army|navy)\b'),('geografi',r'\b(city|river|lake|mountain|coast|island|road|palace|village|border|wall|sea|north|south)\b'),
('mana',r'\b(mana|aura|tenet|job|class|spell|card|relic|power)\b')]
def cat(file,head,text):
    base=FILES[file]
    if file in('creatures.md','secrets.md','characters.md','relationships.md','timeline.md','groups.md','appearance.md'): 
        if file=='creatures.md' and re.search(r'sovereign|gods?\b',head+text,re.I): return 'dewa'
        return base
    blob=head+' '+text
    for c,rx in KW:
        if re.search(rx,blob,re.I):
            return 'budaya' if c=='culture' else c
    return base
facts=[];seen=set()
for fn in FILES:
    head=''
    if not (BIBLE/fn).exists(): continue
    for line in open(BIBLE/fn,encoding='utf-8').read().split('\n'):
        if line.startswith('#'): head=line.lstrip('# ').strip(); continue
        s=line.strip()
        m=re.match(r'^(?:[-*]|\d+\.)\s+(.*)',s)
        if m: txt=m.group(1)
        elif s.startswith('|') and not re.match(r'^\|[-| :]+\|?$',s):
            cells=[c.strip() for c in s.strip('|').split('|')]
            if cells and cells[0].lower() in ('step','name','item','piece'): continue
            txt='; '.join(c for c in cells if c)
        else: continue
        txt=re.sub(r'\*\*','',txt).strip()
        if len(txt)<45 or txt.lower().startswith(('unused','see ')): continue
        if len(txt)>420:
            cut=txt[:420]; k=max(cut.rfind('. '),cut.rfind('; '))
            txt=(cut[:k+1] if k>200 else cut.rsplit(' ',1)[0]+'...')
        key=re.sub(r'\W+','',txt.lower())[:90]
        if key in seen: continue
        seen.add(key)
        c=cat(fn,head,txt)
        st='RENCANA'; earliest=0
        if fn=='secrets.md' or re.search(r'\bSECRET\b|\breveal(?:s|ed)?\b.{0,40}\barc\s*\d+',head+' '+txt,re.I):
            st='RAHASIA'
            m2=re.search(r'arcs?\s*(\d+)',txt+' '+head,re.I)
            earliest=int(m2.group(1)) if m2 else 3
        facts.append({'cat':c,'text':txt,'status':st,'earliest':earliest,'source':f'bible/{fn}'+(f' > {head[:50]}' if head else '')})
d={'_kind':'LEDGER','_about':'World ledger (World Architect). One fact per entry. status: KANON = on the page; RENCANA = planned, not yet on the page; RAHASIA = not before arc `earliest`. Edit only through tools/world_ledger.py or the World Architect pass.','facts':[]}
cnt={}
for f in facts:
    pre=W.CATS[f['cat']]; cnt[pre]=cnt.get(pre,0)+1
    f['id']=f'{pre}-{cnt[pre]:03d}'; f['terms']=W.terms_of(f['text']); f['links']=[]
# links
idx={}
for f in facts:
    for t in f['terms']: idx.setdefault(t,[]).append(f['id'])
for f in facts:
    ls=[]
    for t in f['terms']:
        g=idx[t]
        if 2<=len(g)<=7:
            for o in g:
                if o!=f['id'] and o not in ls: ls.append(o)
    f['links']=ls[:3]
d['facts']=[{k:f[k] for k in('id','cat','text','status','earliest','source','terms','links')} for f in facts]
W.save(d)
import collections
print(len(d['facts']),collections.Counter(f['cat'] for f in facts),collections.Counter(f['status'] for f in facts))
