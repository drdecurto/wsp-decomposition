

The bug is indexing numpy arrays `co[i]`/`ce[i]` by string id. Let me fix with position maps.

```python
# Fix by-group breakdown: build id->position maps for co/ce arrays.
import os, json, numpy as np
from collections import defaultdict
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
def load(n): return [json.loads(l) for l in open(os.path.join(WORK,n))]
O = {r['id']: r for r in load('gen_2_original.jsonl')}
E = {r['id']: r for r in load('gen_2_edited.jsonl')}
ids = [i for i in O if i in E]
pos = {i:k for k,i in enumerate(ids)}
co = np.array([O[i]['correct'] for i in ids], dtype=int)
ce = np.array([E[i]['correct'] for i in ids], dtype=int)
print("n paired:", len(ids), " delta %+.4f SE %.4f" % ((ce-co).mean(), (ce-co).std()/np.sqrt(len(ids))))
def by(key):
    d=defaultdict(lambda:[0,0,0])
    for i in ids:
        k=O[i][key]; d[k][0]+=1; d[k][1]+=co[pos[i]]; d[k][2]+=ce[pos[i]]
    for k,(n,a,b) in sorted(d.items(), key=lambda x:-x[1][0]):
        print("  %-16s n=%3d orig=%.3f ed=%.3f d=%+.3f" % (str(k),n,a/n,b/n,(b-a)/n))
print("BY FAMILY:"); by('family')
print("BY VIEW:"); by('view')
fb=defaultdict(int); fbO=defaultdict(int)
for i in ids: fb[E[i]['failure']]+=1; fbO[O[i]['failure']]+=1
print("fail orig:",dict(fbO)); print("fail ed  :",dict(fb))
```