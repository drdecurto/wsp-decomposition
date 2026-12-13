

```python
# H: per-tensor consensus+consistency for mined, v4c, v3_mined, random; pick robust top-8 for mined & v4c; save candidates
import os, json, torch, numpy as np, time, re
from collections import defaultdict
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
def consensus(a):
    names=adapter_tensors(a)
    seeds=[a]
    for s in ['_s1','_s2','_s3']:
        if a+s in ADAPTERS: seeds.append(a+s)
    out=[]
    for t in names:
        d0=adapter_delta(seeds[0],t).double()
        o=load_original(t).double()
        if len(seeds)==1:
            mean=d0; pd=torch.zeros_like(d0)
        else:
            ds=[d0]+[adapter_delta(s,t).double() for s in seeds[1:]]
            mean=sum(ds)/len(ds)
            pd=(sum((ds[i]-ds[j]).abs() for i in range(len(ds)) for j in range(len(ds)) if i<j))/(len(ds)*(len(ds)-1))
        out.append((t, len(seeds), float(mean.norm()), float((pd/3).norm()) if len(ds)>1 else 0.0))
    return seeds, out
cand={}
for fam in ['v2_mined','v4c_8b_s1','v3_mined','v2_random']:
    seeds,rows=consensus(fam)
    for r in rows:
        t,ns,mn,pd=r
        cons=mn/(pd+1e-9)
        r[4]=cons
    rows.sort(key=lambda x:-x[2]*max(0.5,x[4]))
    cand[fam]=(seeds,rows)
    print('\n==',fam,'seeds',seeds)
    for r in rows[:10]:
        print('  ',r[0], 'cons %.2f'%r[4], 'mean %.3f'%r[2])
json.dump({f:[r for r in rows] for f,(seeds,rows) in cand.items()}, open(WORK+'/consensus_all.json','w'))
# pick top-8 for mined & v4c by mean_norm (signal strength), require reasonable consistency
for fam in ['v2_mined','v4c_8b_s1']:
    seeds,rows=cand[fam]
    top=[r for r in rows[:12] if r[4]>=0.5][:8]
    print('\nTOP8',fam,[ (r[0],round(r[4],2),round(r[2],3)) for r in top])
    json.dump({'fam':fam,'seeds':seeds,'tensors':[r[0] for r in top]}, open(WORK+'/cand_%s.json'%fam,'w'))
print('done')
```