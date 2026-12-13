```python
# Map gen_3 rows to variants by matching prompts; compute per-variant accuracy
import json, os, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
pvm=json.load(open(W+'/pv_meta.json')); pvp=json.load(open(W+'/pv_prompts.json'))
pv_problems=json.load(open(W+'/pv_problems.json'))
g3=[json.loads(l) for l in open(W+'/gen_3.jsonl')]
print('pv_problems sample:',pv_problems[:3])
# variant from meta order: meta[i] aligns with prompts[i]
V={}
for m,p in zip(pvm,pvp): V[p]=m['v']
# try match by response order? use prompt content: prompts replace user msg of problem; row order in gen file = order of problems
# problems file lists ids; each id appears len(variants) times? count
ids=[r['id'] for r in g3]
cnt=collections.Counter(ids)
print('unique ids',len(cnt),'of rows',len(g3))
# meta entries per id
meta_by_id=collections.defaultdict(list)
for m in pvm: meta_by_id[m['id']].append(m['v'])
print('variants per id:',collections.Counter(len(v) for v in meta_by_id.values()))
print('rows per id:',collections.Counter(cnt.values()))
```