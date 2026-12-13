

Major reinterpretation: the sweep's **paired r2w=0 at every strength** — the mined direction **never breaks an originally-correct problem**. The a=3 `invalid_json` (41) are all on originally‑wrong problems (wrong_answer→invalid_json, still wrong, no net loss). So the mined direction is a **clean competence gain**: w2r scales 3→3→10→11 with strength, zero regressions. Now I must verify this holds on a **representative, transfer‑inclusive, held‑out** set (practice + transfer_check families, all 8 test views, 13 langs). First: confirm the extra‑brace mechanism and build a stratified held‑out 128‑file.

```python
import os, json, pickle
from collections import Counter, defaultdict
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
S3={json.loads(l)['id']:json.loads(l) for l in open(WORK+"/gen_5_s3.jsonl")}
# verify extra-brace mechanism on a=3 invalid_json
def brace_err(s):
    ob=s.count('{'); cb=s.count('}')
    try:
        json.loads(s); return ("OK",ob,cb)
    except Exception as e:
        return (str(e)[:40],ob,cb)
inv=[i for i in S3 if S3[i]['failure']=='invalid_json']
errs=Counter(); extra=0
for i in inv:
    s=S3[i]['response'].strip()
    e,ob,cb=brace_err(s)
    errs[e]+=1
    if cb>ob: extra+=1
print("a=3 invalid_json n=",len(inv),"| brace-imbalance (more }) = %d"%extra)
print("parse-error types:", dict(errs))
# build stratified held-out 128 over practice+transfer families, 8 test views, 13 langs
P="$WSP_ROOT/wsp/practice_v2/practice.jsonl"
used=set(json.load(open(WORK+"/both1_ids.json"))+json.load(open(WORK+"/sweep1_ids.json")))
used|={x['id'] for x in json.load(open(WORK+"/tf_items2.json"))}
TESTVIEWS={'base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual'}
cands=[]
for l in open(P):
    r=json.loads(l)
    if r['id'] in used: continue
    if r['view'] not in TESTVIEWS: continue
    cands.append(r)
# stratify: quota per (family) -> balanced; take evenly across languages within
byfam=defaultdict(list)
for r in cands: byfam[r['family']].append(r)
fams=list(byfam); 
# targets: transfer families get more weight
import math
w={'workrate':16,'rectangle':14,'system':14}
tot=sum(w.values()); rem=128-tot
others=[f for f in fams if f not in w]
wo={f:int(rem/len(others)) for f in others}
sel=[]
for f in fams:
    q=w.get(f,wo.get(f,0))
    pool=byfam[f]; 
    # spread across languages & views
    per_lang=defaultdict(list)
    for r in pool: per_lang[r['language']].append(r)
    langs=sorted(per_lang); step=max(1,len(pool)//q)
    take=pool[::step][:q]
    sel+=take
sel=sel[:128]
json.dump([r['id'] for r in sel], open(WORK+"/sweep2_ids.json","w"))
print("\nsweep2 file: %d problems"%len(sel))
print("fam:", dict(Counter(r['family'] for r in sel)))
print("view:", dict(Counter(r['view'] for r in sel)))
print("lang n:", len(set(r['language'] for r in sel)))
print("split:", dict(Counter(r['split'] for r in sel)))
```