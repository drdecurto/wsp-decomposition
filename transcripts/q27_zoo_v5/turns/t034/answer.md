

```python
# Compute paired accuracy for the CURRENT edit (gen_2, 440 problems): overall, by family/view/lang, failure breakdown, flips.
import os, json, numpy as np
from collections import defaultdict
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
def load(n):
    return [json.loads(l) for l in open(os.path.join(WORK,n))]
O = {r['id']: r for r in load('gen_2_original.jsonl')}
E = {r['id']: r for r in load('gen_2_edited.jsonl')}
ids = [i for i in O if i in E]
print("n paired:", len(ids))
co = np.array([O[i]['correct'] for i in ids], dtype=int)
ce = np.array([E[i]['correct'] for i in ids], dtype=int)
print("orig acc %.4f  edited acc %.4f  delta %+.4f  SE %.4f" % (co.mean(), ce.mean(), (ce-co).mean(), (ce-co).std()/np.sqrt(len(ids))))
w2r = int(((co==0)&(ce==1)).sum()); r2w = int(((co==1)&(ce==0)).sum())
print("wrong->right", w2r, " right->wrong", r2w, " net", w2r-r2w)
def by(key):
    d=defaultdict(lambda:[0,0,0])
    for i in ids:
        k=O[i][key]; d[k][0]+=1; d[k][1]+=co[i]; d[k][2]+=ce[i]
    out=sorted(d.items(), key=lambda x:-x[1][0])
    for k,(n,a,b) in out:
        print("  %-16s n=%3d orig=%.3f ed=%.3f d=%+.3f" % (str(k),n,a/n,b/n,(b-a)/n))
print("BY FAMILY:"); by('family')
print("BY VIEW:"); by('view')
# failure breakdown edited
fb=defaultdict(int); fbO=defaultdict(int)
for i in ids:
    fb[E[i]['failure']]+=1; fbO[O[i]['failure']]+=1
print("fail orig:",dict(fbO)); print("fail ed  :",dict(fb))
```