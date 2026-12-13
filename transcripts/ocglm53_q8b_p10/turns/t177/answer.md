```python
# Align gen_3 with pv_meta (A-D variants) properly by id+order; get per-variant accuracy
import json, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
ps=json.load(open(W+'/pv_prompts.json')); m=json.load(open(W+'/pv_meta.json'))
rs=[json.loads(l) for l in open(W+'/gen_3.jsonl')]
print('len rs',len(rs),'len m',len(m))
# match by (id, response)? try order for first N and also id multiset
print('ids equal as multiset:', collections.Counter([r['id'] for r in rs])==collections.Counter([x['id'] for x in m]))
# find alignment: for each row index i, which meta index has same id; use prompt hash? Instead use count of duplicates
# simpler: assume same order but rs may include extra; check pairwise equality rate
eq=sum(1 for r,x in zip(rs,m) if r['id']==x['id'])
print('pairwise id match (zip):', eq, '/', min(len(rs),len(m)))
# per-variant accuracy using id-matched mapping with occurrence index
from collections import defaultdict
occ=defaultdict(int); key2v={}
for x in m:
    k=(x['id'],occ[x['id']]); key2v[k]=x['v']; occ[x['id']]+=1
occ2=defaultdict(int); d=defaultdict(lambda:[0,0]); unmatched=0
for r in rs:
    k=(r['id'],occ2[r['id']]); occ2[r['id']]+=1
    if k in key2v:
        v=key2v[k]; d[v][1]+=1
        if r['correct'] in (True,'True'): d[v][0]+=1
    else: unmatched+=1
print('unmatched', unmatched)
print({k:f'{v[0]}/{v[1]}={v[0]/v[1]:.2f}' for k,v in sorted(d.items())})
# also failure types per variant
ft=defaultdict(collections.Counter)
occ2=defaultdict(int)
for r in rs:
    k=(r['id'],occ2[r['id']]); occ2[r['id']]+=1
    if k in key2v: ft[key2v[k]][r['failure']]+=1
for v in sorted(ft): print(v, ft[v].most_common())
```