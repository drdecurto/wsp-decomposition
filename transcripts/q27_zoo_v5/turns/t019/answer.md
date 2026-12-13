

```python
# H: build & save TOP-8 mined-consensus edit (late-layer gate/up proj), a=1; report size; write problems file for "both" pass
import os, json, torch, numpy as np, re
from collections import defaultdict
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
# mined consensus over 3 seeds
seeds=['v2_mined','v2_mined_s1','v2_mined_s2']
names=adapter_tensors(seeds[0])
rows=[]
for t in names:
    ds=[adapter_delta(s,t).double() for s in seeds]
    mean=sum(ds)/len(ds)
    pd=(sum((ds[i]-ds[j]).abs() for i in range(3) for j in range(3) if i<j))/6
    rows.append([t,float(mean.norm()),float((pd/3).norm())])
rows.sort(key=lambda x:-x[1])
top8=rows[:8]
print('top8 mined (tensor, mean_norm, pd):')
for r in top8: print('  ',r[0], round(r[1],3), round(r[2],3))
# save each as original+mean_delta (a=1)
sizes=[]
for t,mn,pd in top8:
    delta=(sum(adapter_delta(s,t).double() for s in seeds)/3).float()
    orig=load_original(t).float()
    sizes.append((t, tuple(orig.shape), float(delta.norm())))
    save_edit(t, orig+delta)
print('saved 8 tensors; norms of changes:')
for s in sizes: print('  ',s[0], s[1], 'Δnorm=%.3f'%s[2])
print('edited() =', edited())
json.dump({'seeds':seeds,'tensors':[r[0] for r in top8],'deltas':[r[2] for r in top8]}, open(WORK+'/edit_top8mined.json','w'))
# problems file: 400 held-out practice (8 views, all langs) + 112 tc
hold_groups=json.load(open(WORK+'/holdout1_groups.json'))
hp=[r for r in data if r['split']=='practice' and r['group_id'] in set(hold_groups)]
# stratify by view
vv=defaultdict(list)
for r in hp: vv[r['view']].append(r)
sel=[]
views_std=['base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual']
rng=np.random.default_rng(3)
# 50 per view = 400
for V in views_std:
    pool=vv[V]
    idx=rng.choice(len(pool), size=min(50,len(pool)), replace=False)
    sel.extend([pool[i] for i in idx])
print('held-out practice sel', len(sel))
# add 112 tc
tcg=list(set(r['group_id'] for r in tc))
rng.shuffle(tcg)
tcsel=[]
for g in tcg:
    for r in tc:
        if r['group_id']==g: tcsel.append(r); break
    if len(tcsel)>=112: break
sel+=tcsel[:112]
print('total both-pass problems', len(sel))
json.dump([r['id'] for r in sel], open(WORK+'/both1_ids.json','w'))
print('wrote both1_ids.json')
```