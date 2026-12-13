

```python
# Compute paired results for pass 2 (both, 440 rows) and sweep passes 5/6 to reconstruct edit history
import json, os
from collections import Counter, defaultdict
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"

def loadl(p):
    return [json.loads(l) for l in open(p) if l.strip()]

def paired(orig_rows, edit_rows):
    o={r['id']: r['correct'] for r in orig_rows}
    e={r['id']: r['correct'] for r in edit_rows}
    ids=[i for i in o if i in e]
    wr=sum(1 for i in ids if o[i] and not e[i]); rr=sum(1 for i in ids if e[i] and not o[i])
    ao=sum(o[i] for i in ids); ae=sum(e[i] for i in ids); n=len(ids)
    se=(0.5/(n**0.5))*100
    return dict(n=n, acc_o=100*ao/n, acc_e=100*ae/n, delta=100*(ae-ao)/n, se=round(se,2),
                wrong2right=rr, right2wrong=wr)

r2 = paired(loadl(f"{WORK}/gen_2_original.jsonl"), loadl(f"{WORK}/gen_2_edited.jsonl"))
print("PASS2 (both, 440):", r2)
fails=Counter()
for f in ["gen_2_original.jsonl","gen_2_edited.jsonl"]:
    rows=loadl(f"{WORK}/{f}")
    for r in rows: fails[(f[:7], r['failure'])]+=1
print("pass2 failure counts orig:", {k[1]:v for k,v in fails.items() if k[0]=='gen_2_o'})
print("pass2 failure counts edit:", {k[1]:v for k,v in fails.items() if k[0]=='gen_2_e'})

for p in ["gen_5","gen_6"]:
    o=loadl(f"{WORK}/{p}_original.jsonl")
    print("\nSWEEP", p, "n_o=",len(o))
    for s in ["1","2","3","4"]:
        e=loadl(f"{WORK}/{p}_s{s}.jsonl")
        print("  s="+s, paired(o,e))
        fc=Counter(r['failure'] for r in e)
        print("     failures:", dict(fc))
```