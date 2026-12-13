```python
# Recover variant definitions from pv prompt files and compute per-variant accuracy from gen_3/gen_4
import json, os, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
for f,metaf in [('gen_3.jsonl','pv_meta.json'),('gen_4.jsonl','pv2b_meta.json')]:
    meta={(m['id'],m['v']):m for m in json.load(open(os.path.join(W,metaf)))}
    rows=[json.loads(l) for l in open(os.path.join(W,f))]
    acc=collections.defaultdict(lambda:[0,0])
    for r in rows:
        key=(r['id'],None)
        # find variant by matching id in meta
        vs=[m for (i,v),m in meta.items() if i==r['id']]
        # gen rows have unique id per problem; variant stored? check response order alignment
    print(f,'n',len(rows),'meta n',len(meta))
    print('row0 id',rows[0]['id'],'keys',list(rows[0].keys()))
# look at prompts files
pv=json.load(open(W+'/pv_prompts.json'))
print('pv_prompts n',len(pv))
print('pv prompt[0] tail:', pv[0][-260:] if isinstance(pv[0],str) else str(pv[0])[-260:])
pvm=json.load(open(W+'/pv_meta.json'))
print('pv variants:',sorted(set(m['v'] for m in pvm)))
```