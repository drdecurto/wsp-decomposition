

```python
# Deep-read failure modes with concrete examples (free, from gen_1 baseline + gold_by_id.pkl)
import json, os, pickle
from collections import Counter, defaultdict
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"

gold = pickle.load(open(os.path.join(WORK,"gold_by_id.pkl"),"rb"))
print("gold type", type(gold), "n", len(gold))
print("gold sample:", {k:str(v)[:200] for k,v in list(gold.items())[:1]})

rows=[json.loads(l) for l in open(os.path.join(WORK,"gen_1.jsonl")) if l.strip()]
print("gen_1 n", len(rows))
def gr(r):
    g = gold.get(r['id'])
    return g
# group failures
byf=defaultdict(list)
for r in rows:
    byf[r['failure']].append(r)
for f in byf: print(f, len(byf[f]))
```