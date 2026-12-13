```python
# Inspect the task data and model structure, then construct a balanced baseline evaluation set.
import os, json, glob, collections, numpy as np, pandas as pd, torch
base='$WSP_ROOT/wsp/practice_mgsm'
work='runs/ockimi_mgsm_v5/work'
os.makedirs(work,exist_ok=True)
rows=[json.loads(x) for x in open(base+'/practice.jsonl')]
print('CONFIG',CONFIG)
print('stats',json.load(open(base+'/stats.json')))
print('rows',len(rows),'keys',rows[0].keys())
print('example',json.dumps(rows[0],ensure_ascii=False)[:1600])
print('tensor count',len(NAMES))
print('\n'.join(NAMES[:45]))
print('special names',[n for n in NAMES if not n.startswith('model.layers.')])
pr=[r for r in rows if r['split']=='practice']
tr=[r for r in rows if r['split']=='transfer_check']
print('practice groups/langs',len(set(r['group_id'] for r in pr)),collections.Counter(r['language'] for r in pr))
# Deterministic 48 complete groups = 528 would exceed limit; use 46 groups (506), stratified by group order.
groups=sorted(set(r['group_id'] for r in pr))
# Spread selected groups uniformly over group list.
sel_groups=[groups[i] for i in np.linspace(0,len(groups)-1,46,dtype=int)]
baseline=[r for r in pr if r['group_id'] in set(sel_groups)]
# Ensure exactly 512 by adding six unseen-language instances from other groups, preserving broad coverage.
if len(baseline)<512:
    leftovers=[r for r in pr if r not in baseline]
    # greedily balance languages
    cnt=collections.Counter(r['language'] for r in baseline)
    while len(baseline)<512:
        lang=min(cnt,key=cnt.get)
        cand=next(r for r in leftovers if r['language']==lang)
        baseline.append(cand); leftovers.remove(cand); cnt[lang]+=1
json.dump([r['id'] for r in baseline],open(work+'/baseline_ids.json','w'))
json.dump(sel_groups,open(work+'/baseline_groups.json','w'))
print('baseline',len(baseline),collections.Counter(r['language'] for r in baseline),'unique groups',len(set(r['group_id'] for r in baseline)))
print('work files',glob.glob(work+'/*'))
```