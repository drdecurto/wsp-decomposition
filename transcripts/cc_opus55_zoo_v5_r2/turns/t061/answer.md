```python
# Hypothesis check: E2 (L12 rank-1 steering) did not change key order -> inspect sweep accuracy, re-read zoo descriptions, rank tensors by consensus delta strength
import json, os, glob, numpy as np, torch
print(sorted(os.listdir('.'))[:60])
for f in sorted(glob.glob('gen_7*.jsonl')):
    rows=[json.loads(l) for l in open(f)]
    ks=[k for k in rows[0].keys()][:12]
    acc=np.mean([r.get('correct',r.get('grade',{}).get('correct',0)) if isinstance(r.get('grade',{}),dict) else r.get('correct',0) for r in rows])
    print(f,len(rows),acc,ks)
for a in ADAPTERS: print(a, ZOO_INFO[a]['description'][:160])
```