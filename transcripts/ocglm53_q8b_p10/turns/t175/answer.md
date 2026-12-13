```python
# Reconstruct variant definitions A/B/C/D/E/F2/G/H by diffing prompts within same id
import json, collections, difflib
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for pf,mf in [('pv_prompts.json','pv_meta.json'),('pv2_prompts.json','pv2_meta.json'),('pv2b_prompts.json','pv2b_meta.json')]:
    ps=json.load(open(W+'/'+pf)); m=json.load(open(W+'/'+mf))
    byid=collections.defaultdict(list)
    for p,x in zip(ps,m): byid[x['id']].append((x['v'],p))
    gid=byid[list(byid)[0]]
    base=dict(gid).get('A') or dict(gid).get('E') or dict(gid).get(list(dict(gid))[0])
    print('=====',pf)
    for v,p in gid:
        print(f'-- variant {v}:')
        print(repr(p[:250]))
    print()
```